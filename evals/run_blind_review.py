#!/usr/bin/env python3
"""Run independent blinded model reviews over rendered tournament artifacts."""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import random
import shutil
import subprocess
import time
from pathlib import Path
from typing import Any

import yaml

from run_tournament import MODEL, REASONING, discover_skill_paths


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_RUN = ROOT / "benchmark-runs" / "comprehensive-v1"
SCHEMA = ROOT / "evals" / "review-schema.json"
WEIGHTS = {
    "direction": 18,
    "task": 18,
    "visual_system": 15,
    "responsive": 14,
    "accessibility": 12,
    "interaction": 8,
    "implementation": 10,
}


def disabled_skills_config() -> str:
    encoded = ",".join(
        "{path='" + path.as_posix().replace("'", "\\'") + "',enabled=false}"
        for path in discover_skill_paths()
    )
    return f"skills.config=[{encoded}]"


def prompt_for(case: dict[str, Any], labels: list[str]) -> str:
    weights = ", ".join(f"{name} {weight}" for name, weight in WEIGHTS.items())
    return f"""You are an independent frontend benchmark judge. Score the anonymous candidates {', '.join(labels)} for this exact brief:

{case['prompt']}

Stress conditions: {'; '.join(case.get('stress', []))}.

Each candidate has a desktop and mobile full-page screenshot in `screens/` and source in `pages/<label>/index.html`. Begin with the renders, then inspect source only for semantics, state behavior, and implementation evidence that screenshots cannot show. Candidate identity, token cost, and generation process are intentionally hidden. Do not guess them.

Score each category from 0 to 5 using the same absolute bar: 0 broken/incompatible, 1 major defects, 2 usable but weak or generic, 3 competent with visible gaps, 4 strong and specific, 5 exceptional with no material defect. Weighted categories are: {weights}; the subtotal is 95 and is normalized later. For stateful data controls, verify that dependent values, records, sample windows, chart domains/axes, and status copy change coherently rather than trusting selection styling or toast feedback. Give every supplied label exactly once in `entries` and exactly once in `ranking`; when there is only one candidate, both arrays contain one item. Ranking must be best to worst with no omissions or duplicates. Do not force score separation when quality is close, but still provide a complete tie-broken ranking. Judge prompt fit and usable frontend quality, not your favorite aesthetic. Base claims on visible or source evidence and name the largest defect for every candidate. Return only the required JSON."""


def extract_usage(stdout: str) -> dict[str, int]:
    last: dict[str, int] = {}
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        usage = event.get("usage")
        if isinstance(usage, dict):
            last = {key: value for key, value in usage.items() if isinstance(value, int)}
    if last and "total_tokens" not in last:
        last["total_tokens"] = last.get("input_tokens", 0) + last.get("output_tokens", 0)
    return last


def cases_file_from_manifest(manifest: dict[str, Any]) -> Path:
    configured = Path(manifest.get("cases_file", ROOT / "evals" / "cases.yaml"))
    return configured if configured.is_absolute() else (ROOT / configured).resolve()


def prepare_review(run_root: Path, case_id: str, repetition: int, reviewer: int, labels: list[str]) -> Path:
    workspace = run_root / "reviews" / case_id / f"r{repetition}" / f"judge-{reviewer}"
    workspace.mkdir(parents=True, exist_ok=True)
    (workspace / "AGENTS.md").write_text(
        "Review only the anonymous pages and screenshots in this workspace. Do not inspect parent directories, answer keys, generation workspaces, logs, skills, or token data. Do not edit candidate files.\n",
        encoding="utf-8",
    )
    for label in labels:
        source_page = run_root / "blind" / case_id / f"r{repetition}" / label / "index.html"
        page_target = workspace / "pages" / label / "index.html"
        page_target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source_page, page_target)
        for size in ("desktop", "mobile"):
            source_image = run_root / "reports" / "screens" / case_id / f"r{repetition}" / f"{label}-{size}.png"
            image_target = workspace / "screens" / f"{label}-{size}.png"
            image_target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source_image, image_target)
    return workspace


def run_review(run_root: Path, case: dict[str, Any], repetition: int, reviewer: int, labels: list[str], timeout: int) -> dict[str, Any]:
    workspace = prepare_review(run_root, case["id"], repetition, reviewer, labels)
    result_file = workspace / "result.json"
    metadata_file = workspace / "review.json"
    if result_file.is_file() and metadata_file.is_file():
        return json.loads(metadata_file.read_text(encoding="utf-8"))
    images = [workspace / "screens" / f"{label}-{size}.png" for label in labels for size in ("desktop", "mobile")]
    shuffled = images[:]
    random.Random(20260823 + reviewer * 1009 + sum(ord(char) for char in case["id"])).shuffle(shuffled)
    command = [
        "codex", "exec", "--ignore-user-config", "--ephemeral", "--skip-git-repo-check",
        "--dangerously-bypass-approvals-and-sandbox", "--json", "--color", "never",
        "-m", MODEL, "-c", f"model_reasoning_effort='{REASONING}'", "-c", disabled_skills_config(),
        "--output-schema", str(SCHEMA), "-o", str(result_file), "-i", *(str(path) for path in shuffled),
        "-C", str(workspace), prompt_for(case, labels),
    ]
    started = time.monotonic()
    try:
        process = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout, env=os.environ.copy())
        status = "completed" if process.returncode == 0 and result_file.is_file() else "failed"
        returncode = process.returncode
        stdout, stderr = process.stdout, process.stderr
    except subprocess.TimeoutExpired as error:
        status, returncode = "timeout", None
        stdout = error.stdout.decode("utf-8", "replace") if isinstance(error.stdout, bytes) else (error.stdout or "")
        stderr = error.stderr.decode("utf-8", "replace") if isinstance(error.stderr, bytes) else (error.stderr or "")
    (workspace / "review.stdout.jsonl").write_text(stdout, encoding="utf-8")
    (workspace / "review.stderr.txt").write_text(stderr, encoding="utf-8")
    metadata = {
        "case": case["id"], "repetition": repetition, "reviewer": reviewer,
        "status": status, "returncode": returncode,
        "duration_seconds": round(time.monotonic() - started, 3), "usage": extract_usage(stdout),
    }
    metadata_file.write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    print(f"[{status.upper():9}] {case['id']:<26} judge-{reviewer} {metadata['duration_seconds']:.0f}s", flush=True)
    return metadata


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", type=Path, default=DEFAULT_RUN)
    parser.add_argument("--cases", help="Comma-separated case ids; default manifest cases")
    parser.add_argument("--reviewers", type=int, default=3)
    parser.add_argument("--concurrency", type=int, default=3)
    parser.add_argument("--timeout", type=int, default=420)
    args = parser.parse_args()
    run_root = args.run_dir.resolve()
    manifest = json.loads((run_root / "manifest.json").read_text(encoding="utf-8"))
    answer_key = json.loads((run_root / "reports" / "answer-key.json").read_text(encoding="utf-8"))
    cases_file = cases_file_from_manifest(manifest)
    case_data = yaml.safe_load(cases_file.read_text(encoding="utf-8"))["cases"]
    requested = args.cases.split(",") if args.cases else manifest["case_ids"]
    cases = [case for case in case_data if case["id"] in requested]
    jobs: list[tuple[dict[str, Any], int, int, list[str]]] = []
    for case in cases:
        for repetition in range(1, int(manifest["repetitions"]) + 1):
            labels = sorted(answer_key[f"{case['id']}/r{repetition}"])
            for reviewer in range(1, args.reviewers + 1):
                jobs.append((case, repetition, reviewer, labels))
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.concurrency) as pool:
        futures = [pool.submit(run_review, run_root, *job, args.timeout) for job in jobs]
        for future in concurrent.futures.as_completed(futures):
            future.result()


if __name__ == "__main__":
    main()
