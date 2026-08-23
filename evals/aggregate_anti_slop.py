#!/usr/bin/env python3
"""Aggregate blinded anti-slop page reviews and cross-case portfolio reviews."""

from __future__ import annotations

import argparse
import csv
import json
import statistics
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import yaml


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_RUN = ROOT / "benchmark-runs" / "anti-slop-v1"
PAGE_WEIGHTS = {
    "brief_identity": 24,
    "layout_authorship": 20,
    "hierarchy_rhythm": 16,
    "cliche_resistance": 18,
    "content_specificity": 12,
    "responsive_finish": 10,
}
PORTFOLIO_WEIGHTS = {
    "structural_range": 30,
    "visual_range": 25,
    "domain_differentiation": 30,
    "repetition_control": 15,
}


def weighted_score(scores: dict[str, float], weights: dict[str, int]) -> float:
    return sum(float(scores[name]) / 5 * weight for name, weight in weights.items())


def mean(values: list[float]) -> float:
    return statistics.fmean(values) if values else 0.0


def pairwise_rates(rankings: list[list[str]], conditions: list[str]) -> dict[str, float]:
    wins = Counter()
    games = Counter()
    for ranking in rankings:
        for winner_index, winner in enumerate(ranking):
            for loser in ranking[winner_index + 1 :]:
                wins[winner] += 1
                games[winner] += 1
                games[loser] += 1
    return {
        condition: round(100 * wins[condition] / games[condition], 2) if games[condition] else 0.0
        for condition in conditions
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", type=Path, default=DEFAULT_RUN)
    args = parser.parse_args()
    run_root = args.run_dir.resolve()
    reports = run_root / "reports"
    manifest = json.loads((run_root / "manifest.json").read_text(encoding="utf-8"))
    answer_key = json.loads((reports / "answer-key.json").read_text(encoding="utf-8"))
    portfolio_key = json.loads((reports / "portfolio-answer-key.json").read_text(encoding="utf-8"))
    automated = json.loads((reports / "automated.json").read_text(encoding="utf-8"))["entries"]
    conditions = manifest["conditions"]

    page_scores: dict[str, list[float]] = defaultdict(list)
    page_categories: dict[str, dict[str, list[float]]] = {
        condition: defaultdict(list) for condition in conditions
    }
    page_tells: dict[str, Counter[str]] = {condition: Counter() for condition in conditions}
    page_rankings: list[list[str]] = []
    review_confidence: list[float] = []
    for case_id in manifest["case_ids"]:
        labels = answer_key[f"{case_id}/r1"]
        review_root = run_root / "anti-slop-reviews" / case_id / "r1"
        results = sorted(review_root.glob("judge-*/result.json"))
        if len(results) < 3:
            raise SystemExit(f"Expected 3 page reviews for {case_id}; found {len(results)}")
        for result_path in results:
            result = json.loads(result_path.read_text(encoding="utf-8"))
            review_confidence.append(float(result["confidence"]))
            page_rankings.append([labels[label] for label in result["ranking"]])
            for entry in result["entries"]:
                condition = labels[entry["label"]]
                page_scores[condition].append(weighted_score(entry["scores"], PAGE_WEIGHTS))
                for category, value in entry["scores"].items():
                    page_categories[condition][category].append(20 * float(value))
                page_tells[condition].update(entry.get("tells", []))

    portfolio_scores: dict[str, list[float]] = defaultdict(list)
    portfolio_categories: dict[str, dict[str, list[float]]] = {
        condition: defaultdict(list) for condition in conditions
    }
    portfolio_patterns: dict[str, Counter[str]] = {condition: Counter() for condition in conditions}
    portfolio_rankings: list[list[str]] = []
    portfolio_results = sorted((run_root / "anti-slop-portfolio-reviews").glob("judge-*/result.json"))
    if len(portfolio_results) < 3:
        raise SystemExit(f"Expected 3 portfolio reviews; found {len(portfolio_results)}")
    for result_path in portfolio_results:
        result = json.loads(result_path.read_text(encoding="utf-8"))
        review_confidence.append(float(result["confidence"]))
        portfolio_rankings.append([portfolio_key[label] for label in result["ranking"]])
        for entry in result["entries"]:
            condition = portfolio_key[entry["label"]]
            portfolio_scores[condition].append(weighted_score(entry["scores"], PORTFOLIO_WEIGHTS))
            for category, value in entry["scores"].items():
                portfolio_categories[condition][category].append(20 * float(value))
            portfolio_patterns[condition].update(entry.get("repeated_patterns", []))

    page_pairwise = pairwise_rates(page_rankings, conditions)
    portfolio_pairwise = pairwise_rates(portfolio_rankings, conditions)
    samples: list[dict[str, Any]] = []
    leaderboard: list[dict[str, Any]] = []
    for condition in conditions:
        execution_values: list[float] = []
        total_tokens: list[int] = []
        effective_tokens: list[int] = []
        durations: list[float] = []
        failures = 0
        for case_id in manifest["case_ids"]:
            label = next(item for item, value in answer_key[f"{case_id}/r1"].items() if value == condition)
            execution_values.append(float(automated[f"{case_id}/r1/{label}"]["score"]))
            generation = json.loads(
                (run_root / "workspaces" / case_id / condition / "r1" / "generation.json").read_text(encoding="utf-8")
            )
            usage = generation.get("usage", {})
            total = int(usage.get("total_tokens", 0))
            effective = int(usage.get("input_tokens", 0)) - int(usage.get("cached_input_tokens", 0)) + int(usage.get("output_tokens", 0))
            total_tokens.append(total)
            effective_tokens.append(effective)
            durations.append(float(generation.get("duration_seconds", 0)))
            failures += generation.get("status") != "completed"
            samples.append({
                "case": case_id,
                "condition": condition,
                "execution": automated[f"{case_id}/r1/{label}"]["score"],
                "total_tokens": total,
                "effective_tokens": effective,
                "duration_seconds": generation.get("duration_seconds", 0),
                "status": generation.get("status"),
            })
        page = mean(page_scores[condition])
        portfolio = mean(portfolio_scores[condition])
        leaderboard.append({
            "condition": condition,
            "anti_slop_score": round(0.8 * page + 0.2 * portfolio, 2),
            "page_score": round(page, 2),
            "portfolio_score": round(portfolio, 2),
            "execution": round(mean(execution_values), 2),
            "page_pairwise_win_rate": page_pairwise[condition],
            "portfolio_pairwise_win_rate": portfolio_pairwise[condition],
            "median_total_tokens": round(statistics.median(total_tokens)),
            "median_effective_tokens": round(statistics.median(effective_tokens)),
            "median_seconds": round(statistics.median(durations), 1),
            "failures": int(failures),
            "page_categories": {
                category: round(mean(values), 2)
                for category, values in page_categories[condition].items()
            },
            "portfolio_categories": {
                category: round(mean(values), 2)
                for category, values in portfolio_categories[condition].items()
            },
            "common_tells": page_tells[condition].most_common(5),
            "repeated_patterns": portfolio_patterns[condition].most_common(5),
        })
    leaderboard.sort(key=lambda item: item["anti_slop_score"], reverse=True)

    case_config = yaml.safe_load(Path(manifest["cases_file"]).read_text(encoding="utf-8"))
    acceptance: dict[str, Any] | None = None
    if len(conditions) == 1 and case_config.get("acceptance"):
        target = case_config["acceptance"]
        item = leaderboard[0]
        checks = {
            "anti_slop_score": item["anti_slop_score"] >= float(target["anti_slop_score_minimum"]),
            "page_score": item["page_score"] >= float(target["page_score_minimum"]),
            "portfolio_score": item["portfolio_score"] >= float(target["portfolio_score_minimum"]),
            "cliche_resistance": item["page_categories"]["cliche_resistance"] >= float(target["cliche_resistance_minimum"]),
            "repetition_control": item["portfolio_categories"]["repetition_control"] >= float(target["repetition_control_minimum"]),
            "execution": item["execution"] >= float(target["execution_minimum"]),
            "generation_failures": item["failures"] <= int(target["generation_failures_maximum"]),
        }
        acceptance = {"passed": all(checks.values()), "checks": checks, "thresholds": target}

    output = {
        "formula": "80% mean blinded page score + 20% blinded cross-case portfolio score",
        "model": manifest["model"],
        "reasoning": manifest["reasoning"],
        "case_count": len(manifest["case_ids"]),
        "page_review_count": len(page_rankings),
        "portfolio_review_count": len(portfolio_rankings),
        "mean_reviewer_confidence": round(mean(review_confidence), 3),
        "acceptance": acceptance,
        "leaderboard": leaderboard,
        "samples": samples,
        "page_rankings": page_rankings,
        "portfolio_rankings": portfolio_rankings,
    }
    (reports / "anti-slop-leaderboard.json").write_text(
        json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    with (reports / "anti-slop-samples.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(samples[0]))
        writer.writeheader()
        writer.writerows(samples)

    headings = [
        "Rank", "Condition", "Anti-slop", "Page", "Portfolio", "Execution",
        "Page pairwise", "Portfolio pairwise", "Median tokens", "Effective tokens", "Seconds", "Failures",
    ]
    lines = [
        "# Anti-slop leaderboard",
        "",
        "| " + " | ".join(headings) + " |",
        "|" + "|".join(["---"] * len(headings)) + "|",
    ]
    for index, item in enumerate(leaderboard, 1):
        values = [
            index, item["condition"], item["anti_slop_score"], item["page_score"], item["portfolio_score"],
            item["execution"], f"{item['page_pairwise_win_rate']}%", f"{item['portfolio_pairwise_win_rate']}%",
            item["median_total_tokens"], item["median_effective_tokens"], item["median_seconds"], item["failures"],
        ]
        lines.append("| " + " | ".join(map(str, values)) + " |")
    lines += [
        "",
        "Primary score = 80% anonymous per-page anti-slop review + 20% anonymous cross-case portfolio diversity. Execution and token use are reported but do not alter this specialized score.",
        "",
    ]
    if acceptance:
        lines += [f"Forward acceptance: **{'PASS' if acceptance['passed'] else 'FAIL'}**", ""]
        for name, passed in acceptance["checks"].items():
            lines.append(f"- [{'x' if passed else ' '}] {name}")
        lines.append("")
    (reports / "anti-slop-leaderboard.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
