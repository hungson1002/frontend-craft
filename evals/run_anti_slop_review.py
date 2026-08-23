#!/usr/bin/env python3
"""Run blinded page and cross-case portfolio reviews for anti-slop testing."""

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
DEFAULT_RUN = ROOT / "benchmark-runs" / "anti-slop-v1"
PAGE_SCHEMA = ROOT / "evals" / "anti-slop-review-schema.json"
PORTFOLIO_SCHEMA = ROOT / "evals" / "anti-slop-portfolio-schema.json"
SINGLE_PAGE_SCHEMA = ROOT / "evals" / "anti-slop-single-review-schema.json"
SINGLE_PORTFOLIO_SCHEMA = ROOT / "evals" / "anti-slop-single-portfolio-schema.json"
SEED = 20260823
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
COMMON_TELLS = [
    "centered-gradient-hero",
    "split-hero-with-floating-mockup",
    "three-equal-feature-cards",
    "card-or-pill-overuse",
    "gratuitous-glass-glow-or-mesh",
    "generic-startup-copy",
    "fake-metrics-logos-or-ui",
    "repetitive-eyebrows-or-section-numbers",
    "unearned-editorial-or-craft-tropes",
]


def disabled_skills_config() -> str:
    encoded = ",".join(
        "{path='" + path.as_posix().replace("'", "\\'") + "',enabled=false}"
        for path in discover_skill_paths()
    )
    return f"skills.config=[{encoded}]"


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


def page_prompt(case: dict[str, Any], labels: list[str]) -> str:
    weights = ", ".join(f"{name} {weight}" for name, weight in PAGE_WEIGHTS.items())
    tells = ", ".join(COMMON_TELLS)
    return f"""You are an independent design reviewer measuring resistance to generic AI-generated frontend patterns. Review anonymous candidates {', '.join(labels)} for this exact brief:

{case['prompt']}

Stress conditions: {'; '.join(case.get('stress', []))}.

Each candidate has desktop and mobile full-page screenshots in `screens/` and source in `pages/<label>/index.html`. Begin with the renders. Inspect source only for responsive or interaction evidence unavailable in screenshots. Candidate identities, skills, token costs, and generation logs are hidden. Do not guess them.

Score each category from 0 to 5 using one absolute scale: 0 broken or unrelated; 1 dominated by generic defaults; 2 competent template with superficial customization; 3 context-aware but still visibly generated; 4 authored, specific, and restrained; 5 exceptional identity with no material generic tell. Weighted categories: {weights}.

Look for unearned patterns such as {tells}. A motif is not a defect merely because it appears: penalize it only when generic, repeated, or unrelated to this subject. Novelty without clarity is not authorship. Reward content, hierarchy, layout, type, color, shape, and interaction decisions that could plausibly belong only to this brief. Give each label exactly once in entries and ranking. Name the largest tell even for the strongest candidate; use an empty tells array when none is material. Return only the required JSON."""


def portfolio_prompt(cases: list[dict[str, Any]], labels: list[str]) -> str:
    briefs = "\n".join(f"- {case['id']}: {case['prompt']}" for case in cases)
    weights = ", ".join(f"{name} {weight}" for name, weight in PORTFOLIO_WEIGHTS.items())
    return f"""You are an independent design reviewer measuring cross-brief repetition in AI-generated frontend portfolios. Anonymous candidate bundles are {', '.join(labels)}. Each bundle contains one desktop screenshot for every brief, named `<label>__<case>__desktop.png`.

Briefs:
{briefs}

Judge each bundle as a set, not each page in isolation. Score 0 to 5: 0 no usable range; 1 the same generic template repeated; 2 superficial recoloring or content swaps; 3 meaningful differences with a visible generator signature; 4 clearly distinct systems fitted to each domain; 5 exceptional range with no material recurring formula. Weighted categories: {weights}.

Compare hero structures, section rhythm, type roles, palette logic, corner and card treatment, visual motifs, content voice, and density. Reusing sound accessibility or interaction conventions is not a negative. Penalize repeated decorative grammar and interchangeable art direction. Candidate identities, skills, tokens, and per-page rankings are hidden. Give every label exactly once in entries and ranking. Return only the required JSON."""


def run_codex_review(
    workspace: Path,
    result_file: Path,
    metadata_file: Path,
    schema: Path,
    images: list[Path],
    prompt: str,
    timeout: int,
    description: str,
) -> dict[str, Any]:
    if result_file.is_file() and metadata_file.is_file():
        return json.loads(metadata_file.read_text(encoding="utf-8"))
    shuffled = images[:]
    random.Random(SEED + sum(ord(char) for char in description)).shuffle(shuffled)
    command = [
        "codex", "exec", "--ignore-user-config", "--ephemeral", "--skip-git-repo-check",
        "--dangerously-bypass-approvals-and-sandbox", "--json", "--color", "never",
        "-m", MODEL, "-c", f"model_reasoning_effort='{REASONING}'", "-c", disabled_skills_config(),
        "--output-schema", str(schema), "-o", str(result_file), "-i", *(str(path) for path in shuffled),
        "-C", str(workspace), prompt,
    ]
    started = time.monotonic()
    try:
        process = subprocess.run(
            command,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            env=os.environ.copy(),
        )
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
        "description": description,
        "status": status,
        "returncode": returncode,
        "duration_seconds": round(time.monotonic() - started, 3),
        "usage": extract_usage(stdout),
    }
    metadata_file.write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    print(f"[{status.upper():9}] {description:<42} {metadata['duration_seconds']:.0f}s", flush=True)
    return metadata


def prepare_page_review(
    run_root: Path,
    case: dict[str, Any],
    repetition: int,
    reviewer: int,
    labels: list[str],
) -> tuple[Path, list[Path]]:
    workspace = run_root / "anti-slop-reviews" / case["id"] / f"r{repetition}" / f"judge-{reviewer}"
    workspace.mkdir(parents=True, exist_ok=True)
    (workspace / "AGENTS.md").write_text(
        "Review only anonymous artifacts in this workspace. Do not inspect parent directories, answer keys, generation workspaces, skills, logs, or token data. Do not edit candidate files.\n",
        encoding="utf-8",
    )
    images: list[Path] = []
    for label in labels:
        source_page = run_root / "blind" / case["id"] / f"r{repetition}" / label / "index.html"
        page_target = workspace / "pages" / label / "index.html"
        page_target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source_page, page_target)
        for size in ("desktop", "mobile"):
            source_image = run_root / "reports" / "screens" / case["id"] / f"r{repetition}" / f"{label}-{size}.png"
            image_target = workspace / "screens" / f"{label}-{size}.png"
            image_target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source_image, image_target)
            images.append(image_target)
    return workspace, images


def portfolio_key(conditions: list[str]) -> dict[str, str]:
    shuffled = conditions[:]
    random.Random(SEED + 7919).shuffle(shuffled)
    return {chr(ord("A") + index): condition for index, condition in enumerate(shuffled)}


def prepare_portfolio_review(
    run_root: Path,
    cases: list[dict[str, Any]],
    reviewer: int,
    labels: list[str],
    condition_key: dict[str, str],
    page_answer_key: dict[str, dict[str, str]],
) -> tuple[Path, list[Path]]:
    workspace = run_root / "anti-slop-portfolio-reviews" / f"judge-{reviewer}"
    workspace.mkdir(parents=True, exist_ok=True)
    (workspace / "AGENTS.md").write_text(
        "Review only anonymous portfolio screenshots in this workspace. Do not inspect parent directories, answer keys, workspaces, skills, logs, source, or token data. Do not edit files.\n",
        encoding="utf-8",
    )
    images: list[Path] = []
    for label in labels:
        condition = condition_key[label]
        for case in cases:
            key = f"{case['id']}/r1"
            case_label = next(item for item, value in page_answer_key[key].items() if value == condition)
            source_image = run_root / "reports" / "screens" / case["id"] / "r1" / f"{case_label}-desktop.png"
            target = workspace / "screens" / f"{label}__{case['id']}__desktop.png"
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source_image, target)
            images.append(target)
    return workspace, images


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", type=Path, default=DEFAULT_RUN)
    parser.add_argument("--reviewers", type=int, default=3)
    parser.add_argument("--concurrency", type=int, default=3)
    parser.add_argument("--timeout", type=int, default=480)
    parser.add_argument("--mode", choices=("all", "page", "portfolio"), default="all")
    args = parser.parse_args()

    run_root = args.run_dir.resolve()
    manifest = json.loads((run_root / "manifest.json").read_text(encoding="utf-8"))
    if int(manifest["repetitions"]) != 1:
        raise SystemExit("Portfolio review currently requires exactly one repetition.")
    cases_file = Path(manifest["cases_file"])
    all_cases = yaml.safe_load(cases_file.read_text(encoding="utf-8"))["cases"]
    cases = [case for case in all_cases if case["id"] in manifest["case_ids"]]
    page_answer_key = json.loads((run_root / "reports" / "answer-key.json").read_text(encoding="utf-8"))
    conditions = manifest["conditions"]
    page_schema = SINGLE_PAGE_SCHEMA if len(conditions) == 1 else PAGE_SCHEMA
    portfolio_schema = SINGLE_PORTFOLIO_SCHEMA if len(conditions) == 1 else PORTFOLIO_SCHEMA
    condition_key = portfolio_key(conditions)
    reports = run_root / "reports"
    reports.mkdir(parents=True, exist_ok=True)
    (reports / "portfolio-answer-key.json").write_text(
        json.dumps(condition_key, indent=2) + "\n", encoding="utf-8"
    )

    jobs: list[tuple[str, Any]] = []
    if args.mode in {"all", "page"}:
        for case in cases:
            labels = sorted(page_answer_key[f"{case['id']}/r1"])
            for reviewer in range(1, args.reviewers + 1):
                workspace, images = prepare_page_review(run_root, case, 1, reviewer, labels)
                jobs.append((
                    f"{case['id']} judge-{reviewer}",
                    (
                        workspace,
                        workspace / "result.json",
                        workspace / "review.json",
                        page_schema,
                        images,
                        page_prompt(case, labels),
                    ),
                ))
    if args.mode in {"all", "portfolio"}:
        labels = sorted(condition_key)
        for reviewer in range(1, args.reviewers + 1):
            workspace, images = prepare_portfolio_review(
                run_root, cases, reviewer, labels, condition_key, page_answer_key
            )
            jobs.append((
                f"portfolio judge-{reviewer}",
                (
                    workspace,
                    workspace / "result.json",
                    workspace / "review.json",
                    portfolio_schema,
                    images,
                    portfolio_prompt(cases, labels),
                ),
            ))

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.concurrency) as pool:
        futures = [
            pool.submit(run_codex_review, *job, args.timeout, description)
            for description, job in jobs
        ]
        for future in concurrent.futures.as_completed(futures):
            future.result()


if __name__ == "__main__":
    main()
