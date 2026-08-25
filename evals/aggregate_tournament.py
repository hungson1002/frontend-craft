#!/usr/bin/env python3
"""Aggregate execution, blind-quality, efficiency, pairwise, and Elo results."""

from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
from collections import defaultdict
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_RUN = ROOT / "benchmark-runs" / "comprehensive-v1"
WEIGHTS = {"direction": 18, "task": 18, "visual_system": 15, "responsive": 14, "accessibility": 12, "interaction": 8, "implementation": 10}


def quality_score(scores: dict[str, float]) -> float:
    return 100 * sum(float(scores[name]) / 5 * weight for name, weight in WEIGHTS.items()) / 95


def scaled_inverse(values: dict[str, float]) -> dict[str, float]:
    low, high = min(values.values()), max(values.values())
    if math.isclose(low, high):
        return {key: 100 for key in values}
    return {key: 100 * (high - value) / (high - low) for key, value in values.items()}


def mean(values: list[float]) -> float:
    return statistics.fmean(values) if values else 0


def validate_review_result(result: dict[str, Any], labels: dict[str, str]) -> tuple[list[str], dict[str, dict[str, Any]]]:
    expected = set(labels)
    ranking = result.get("ranking", [])
    if len(ranking) != len(expected) or set(ranking) != expected:
        raise ValueError(f"review ranking must contain each label exactly once; expected {sorted(expected)}, got {ranking}")

    entries: dict[str, dict[str, Any]] = {}
    for entry in result.get("entries", []):
        label = entry.get("label")
        if label not in expected:
            raise ValueError(f"review contains unknown label {label!r}")
        if label in entries:
            raise ValueError(f"review contains duplicate entry for label {label!r}")
        entries[label] = entry
    if set(entries) != expected:
        raise ValueError(f"review entries must contain each label exactly once; expected {sorted(expected)}, got {sorted(entries)}")
    return ranking, entries


def headline_score(execution: float, blind_quality: float, efficiency: float | None) -> float:
    quality_subtotal = 0.25 * execution + 0.65 * blind_quality
    return quality_subtotal / 0.90 if efficiency is None else quality_subtotal + 0.10 * efficiency


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", type=Path, default=DEFAULT_RUN)
    parser.add_argument("--token-metric", choices=("total", "effective"), default="total", help="Use total context tokens by default; effective applies runtime cache discounts")
    args = parser.parse_args()
    run_root = args.run_dir.resolve()
    reports = run_root / "reports"
    manifest = json.loads((run_root / "manifest.json").read_text(encoding="utf-8"))
    answer_key = json.loads((reports / "answer-key.json").read_text(encoding="utf-8"))
    automated = json.loads((reports / "automated.json").read_text(encoding="utf-8"))["entries"]
    conditions = manifest["conditions"]
    rows: dict[tuple[str, int, str], dict[str, Any]] = {}
    ranks: list[list[str]] = []

    for case_id in manifest["case_ids"]:
        for repetition in range(1, int(manifest["repetitions"]) + 1):
            labels = answer_key[f"{case_id}/r{repetition}"]
            for label, condition in labels.items():
                generation_path = run_root / "workspaces" / case_id / condition / f"r{repetition}" / "generation.json"
                generation = json.loads(generation_path.read_text(encoding="utf-8"))
                usage = generation.get("usage", {})
                effective_tokens = usage.get("input_tokens", 0) - usage.get("cached_input_tokens", 0) + usage.get("output_tokens", 0)
                rows[(case_id, repetition, condition)] = {
                    "case": case_id, "repetition": repetition, "condition": condition, "label": label,
                    "execution": automated[f"{case_id}/r{repetition}/{label}"]["score"],
                    "total_tokens": usage.get("total_tokens", 0), "effective_tokens": effective_tokens,
                    "duration_seconds": generation.get("duration_seconds", 0), "generation_status": generation.get("status"),
                    "quality_scores": [],
                }
            review_root = run_root / "reviews" / case_id / f"r{repetition}"
            for result_path in sorted(review_root.glob("judge-*/result.json")):
                result = json.loads(result_path.read_text(encoding="utf-8"))
                label_rank, entries = validate_review_result(result, labels)
                ranks.append([labels[label] for label in label_rank])
                for label, entry in entries.items():
                    condition = labels[label]
                    rows[(case_id, repetition, condition)]["quality_scores"].append(quality_score(entry["scores"]))

            token_field = "total_tokens" if args.token_metric == "total" else "effective_tokens"
            completed_tokens = [
                rows[(case_id, repetition, condition)][token_field]
                for condition in conditions
                if rows[(case_id, repetition, condition)]["generation_status"] == "completed"
            ]
            token_penalty = max(completed_tokens, default=1) * 1.25
            token_values = {
                condition: (
                    rows[(case_id, repetition, condition)][token_field]
                    if rows[(case_id, repetition, condition)]["generation_status"] == "completed"
                    else token_penalty
                )
                for condition in conditions
            }
            time_values = {condition: rows[(case_id, repetition, condition)]["duration_seconds"] for condition in conditions}
            token_scores, time_scores = scaled_inverse(token_values), scaled_inverse(time_values)
            for condition in conditions:
                row = rows[(case_id, repetition, condition)]
                discipline = 100 if row["generation_status"] == "completed" else 0
                row["efficiency"] = None if len(conditions) == 1 else 0.7 * token_scores[condition] + 0.2 * time_scores[condition] + 0.1 * discipline
                row["blind_quality"] = mean(row.pop("quality_scores"))
                row["headline"] = headline_score(row["execution"], row["blind_quality"], row["efficiency"])

    elo = {condition: 1500.0 for condition in conditions}
    wins = {condition: 0 for condition in conditions}
    games = {condition: 0 for condition in conditions}
    for ranking in ranks:
        for left_index, winner in enumerate(ranking):
            for loser in ranking[left_index + 1:]:
                expected = 1 / (1 + 10 ** ((elo[loser] - elo[winner]) / 400))
                delta = 16 * (1 - expected)
                elo[winner] += delta
                elo[loser] -= delta
                wins[winner] += 1
                games[winner] += 1
                games[loser] += 1

    leaderboard: list[dict[str, Any]] = []
    for condition in conditions:
        items = [row for row in rows.values() if row["condition"] == condition]
        efficiency_values = [row["efficiency"] for row in items if row["efficiency"] is not None]
        leaderboard.append({
            "condition": condition,
            "headline": round(mean([row["headline"] for row in items]), 2),
            "blind_quality": round(mean([row["blind_quality"] for row in items]), 2),
            "execution": round(mean([row["execution"] for row in items]), 2),
            "efficiency": round(mean(efficiency_values), 2) if efficiency_values else None,
            "median_total_tokens": round(statistics.median(row["total_tokens"] for row in items)),
            "median_effective_tokens": round(statistics.median(row["effective_tokens"] for row in items)),
            "median_seconds": round(statistics.median(row["duration_seconds"] for row in items), 1),
            "pairwise_win_rate": round(100 * wins[condition] / games[condition], 2) if games[condition] else 0,
            "elo": round(elo[condition]),
            "failures": sum(row["generation_status"] != "completed" for row in items),
        })
    leaderboard.sort(key=lambda item: item["headline"], reverse=True)
    output = {"token_metric": args.token_metric, "leaderboard": leaderboard, "samples": list(rows.values()), "review_rankings": ranks}
    suffix = "" if args.token_metric == "total" else "-effective"
    (reports / f"leaderboard{suffix}.json").write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with (reports / f"samples{suffix}.csv").open("w", newline="", encoding="utf-8") as handle:
        columns = ["case", "repetition", "condition", "execution", "blind_quality", "efficiency", "headline", "total_tokens", "effective_tokens", "duration_seconds", "generation_status"]
        writer = csv.DictWriter(handle, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows.values())

    headings = ["Rank", "Condition", "Headline", "Blind", "Execution", "Efficiency", "Pairwise", "Elo", "Median tokens", "Effective tokens", "Seconds", "Failures"]
    lines = ["# Tournament leaderboard", "", "| " + " | ".join(headings) + " |", "|" + "|".join(["---"] * len(headings)) + "|"]
    for index, item in enumerate(leaderboard, 1):
        efficiency_display = "N/A" if item["efficiency"] is None else item["efficiency"]
        lines.append("| " + " | ".join(map(str, [index, item["condition"], item["headline"], item["blind_quality"], item["execution"], efficiency_display, f"{item['pairwise_win_rate']}%", item["elo"], item["median_total_tokens"], item["median_effective_tokens"], item["median_seconds"], item["failures"]])) + " |")
    formula = "Headline = the 25% execution + 65% blind-quality subtotal normalized to 100; efficiency is N/A for a single condition." if len(conditions) == 1 else f"Headline = 25% execution + 65% blind quality + 10% within-case efficiency. Token rank uses `{args.token_metric}` tokens."
    lines += ["", formula, ""]
    (reports / f"leaderboard{suffix}.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
