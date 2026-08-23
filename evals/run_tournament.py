#!/usr/bin/env python3
"""Run isolated frontend-skill generation conditions with resumable output."""

from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import os
import random
import shutil
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml


ROOT = Path(__file__).resolve().parents[1]
CASES_FILE = ROOT / "evals" / "cases.yaml"
DEFAULT_RUN = ROOT / "benchmark-runs" / "comprehensive-v1"
MODEL = "gpt-5.6-sol"
REASONING = "medium"
SEED = 20260823

CONDITIONS: dict[str, Path | None] = {
    "frontend-craft": ROOT,
    "design-taste-frontend": Path.home() / ".codex" / "skills" / "design-taste-frontend",
    "frontend-design": Path.home() / ".codex" / "skills" / "frontend-design",
    "ui-ux-pro-max": Path.home() / ".codex" / "skills" / "ui-ux-pro-max",
    "baseline": None,
}

COPY_ENTRIES = ("SKILL.md", "agents", "assets", "data", "references", "scripts")

WORKSPACE_RULES = """# Isolated frontend benchmark

Work only in this workspace. Do not inspect parent, sibling, global skill, benchmark, or previous-output directories. Do not browse the web or use image/video generation. If one local frontend skill is available and applicable, use it; do not look for another skill.

Create or update only `index.html`. Deliver one self-contained HTML document with inline CSS and JavaScript and no external network resources. Implement the requested interactions and states, not just a static picture. Do not create screenshots, QA infrastructure, reports, package files, or helper scripts. Make one focused implementation pass. You may run one combined static or syntax check; a neutral evaluator handles browser testing. End after the artifact is complete.
"""


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_cases(cases_file: Path = CASES_FILE) -> list[dict[str, Any]]:
    return yaml.safe_load(cases_file.read_text(encoding="utf-8"))["cases"]


def selected(values: str | None, available: list[str]) -> list[str]:
    if not values:
        return available
    requested = [value.strip() for value in values.split(",") if value.strip()]
    unknown = sorted(set(requested) - set(available))
    if unknown:
        raise SystemExit(f"Unknown selection: {', '.join(unknown)}")
    return requested


def copy_skill(source: Path, destination: Path) -> None:
    destination.mkdir(parents=True, exist_ok=True)
    for name in COPY_ENTRIES:
        item = source / name
        target = destination / name
        if item.is_dir():
            shutil.copytree(item, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        elif item.is_file():
            shutil.copy2(item, target)


def prepare_workspace(run_root: Path, case: dict[str, Any], condition: str, repetition: int) -> Path:
    workspace = run_root / "workspaces" / case["id"] / condition / f"r{repetition}"
    workspace.mkdir(parents=True, exist_ok=True)
    (workspace / "AGENTS.md").write_text(WORKSPACE_RULES, encoding="utf-8")

    source = CONDITIONS[condition]
    if source is not None:
        copy_skill(source, workspace / ".agents" / "skills" / condition)

    starter = case.get("starter")
    if starter:
        shutil.copy2(ROOT / "evals" / starter, workspace / "index.html")
    return workspace


def prompt_for(case: dict[str, Any]) -> str:
    stresses = "; ".join(case.get("stress", []))
    verb = "Improve the supplied index.html" if case.get("mode") == "edit" else "Build index.html"
    return (
        f"{verb} for this brief:\n\n{case['prompt']}\n\n"
        f"Acceptance stresses: {stresses}.\n\n"
        "The result must be a polished, responsive, accessible, self-contained HTML/CSS/JS experience. "
        "Include realistic domain copy and make all central controls visibly functional. Follow the workspace rules."
    )


def discover_skill_paths() -> list[Path]:
    roots = [Path.home() / ".codex" / "skills", Path.home() / ".agents" / "skills"]
    paths: set[Path] = set()
    for root in roots:
        if root.exists():
            paths.update(path.resolve() for path in root.rglob("SKILL.md"))
    plugin_root = Path.home() / ".codex" / "plugins" / "cache"
    if plugin_root.exists():
        for path in plugin_root.rglob("SKILL.md"):
            name = path.parent.name.lower()
            if name in {"control-in-app-browser", "visualize", "sites-building", "sites-hosting"}:
                paths.add(path.resolve())
    return sorted(paths)


def skills_config(workspace: Path, condition: str) -> str:
    entries = [
        {"path": path.as_posix(), "enabled": False}
        for path in discover_skill_paths()
    ]
    if condition != "baseline":
        entries.append(
            {
                "path": (workspace / ".agents" / "skills" / condition / "SKILL.md").resolve().as_posix(),
                "enabled": True,
            }
        )
    encoded = ",".join(
        "{path='" + item["path"].replace("'", "\\'") + "',enabled=" + str(item["enabled"]).lower() + "}"
        for item in entries
    )
    return f"skills.config=[{encoded}]"


def extract_usage(events: list[dict[str, Any]]) -> dict[str, int]:
    candidates: list[dict[str, Any]] = []

    def walk(value: Any) -> None:
        if isinstance(value, dict):
            keys = set(value)
            if "input_tokens" in keys or "output_tokens" in keys or "total_tokens" in keys:
                candidates.append(value)
            for child in value.values():
                walk(child)
        elif isinstance(value, list):
            for child in value:
                walk(child)

    for event in events:
        walk(event)
    if not candidates:
        return {}
    usage = candidates[-1]
    output: dict[str, int] = {}
    for key in ("input_tokens", "cached_input_tokens", "output_tokens", "reasoning_output_tokens", "total_tokens"):
        value = usage.get(key)
        if isinstance(value, int):
            output[key] = value
    if "total_tokens" not in output:
        total = output.get("input_tokens", 0) + output.get("output_tokens", 0)
        if total:
            output["total_tokens"] = total
    return output


def run_one(run_root: Path, case: dict[str, Any], condition: str, repetition: int, timeout: int) -> dict[str, Any]:
    workspace = prepare_workspace(run_root, case, condition, repetition)
    metadata_file = workspace / "generation.json"
    page = workspace / "index.html"
    if metadata_file.is_file():
        existing = json.loads(metadata_file.read_text(encoding="utf-8"))
        if existing.get("status") == "completed" and page.is_file():
            return existing

    prompt = prompt_for(case)
    command = [
        "codex", "exec", "--ignore-user-config", "--ephemeral", "--skip-git-repo-check",
        "--dangerously-bypass-approvals-and-sandbox", "--json", "--color", "never",
        "-m", MODEL, "-c", f"model_reasoning_effort='{REASONING}'",
        "-c", skills_config(workspace, condition), "-C", str(workspace), prompt,
    ]
    started = time.monotonic()
    timestamp = datetime.now(timezone.utc).isoformat()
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
        status = "completed" if process.returncode == 0 and page.is_file() else "failed"
        returncode = process.returncode
        stdout, stderr = process.stdout, process.stderr
    except subprocess.TimeoutExpired as error:
        status = "timeout"
        returncode = None
        stdout = error.stdout.decode("utf-8", "replace") if isinstance(error.stdout, bytes) else (error.stdout or "")
        stderr = error.stderr.decode("utf-8", "replace") if isinstance(error.stderr, bytes) else (error.stderr or "")

    events: list[dict[str, Any]] = []
    for line in stdout.splitlines():
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    duration = round(time.monotonic() - started, 3)
    (workspace / "generation.stdout.jsonl").write_text(stdout, encoding="utf-8")
    (workspace / "generation.stderr.txt").write_text(stderr, encoding="utf-8")
    metadata: dict[str, Any] = {
        "case": case["id"],
        "condition": condition,
        "repetition": repetition,
        "model": MODEL,
        "reasoning": REASONING,
        "started_at": timestamp,
        "duration_seconds": duration,
        "status": status,
        "returncode": returncode,
        "usage": extract_usage(events),
        "prompt_sha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
        "artifact_sha256": sha256(page) if page.is_file() else None,
        "artifact_bytes": page.stat().st_size if page.is_file() else 0,
    }
    metadata_file.write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        f"[{status.upper():9}] {case['id']:<26} {condition:<23} "
        f"{metadata['usage'].get('total_tokens', '?')} tokens / {duration:.0f}s",
        flush=True,
    )
    return metadata


def write_manifest(
    run_root: Path,
    cases: list[dict[str, Any]],
    conditions: list[str],
    repetitions: int,
    cases_file: Path,
) -> None:
    snapshots: dict[str, Any] = {}
    for condition in conditions:
        source = CONDITIONS[condition]
        skill_file = source / "SKILL.md" if source else None
        snapshots[condition] = {
            "source": str(source) if source else None,
            "skill_sha256": sha256(skill_file) if skill_file and skill_file.is_file() else None,
            "skill_bytes": skill_file.stat().st_size if skill_file and skill_file.is_file() else 0,
        }
    manifest = {
        "version": 1,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "model": MODEL,
        "reasoning": REASONING,
        "seed": SEED,
        "cases_file": str(cases_file.resolve()),
        "cases_sha256": sha256(cases_file),
        "case_ids": [case["id"] for case in cases],
        "conditions": conditions,
        "repetitions": repetitions,
        "snapshots": snapshots,
    }
    (run_root / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", type=Path, default=DEFAULT_RUN)
    parser.add_argument("--cases-file", type=Path, default=CASES_FILE)
    parser.add_argument("--cases", help="Comma-separated case ids; default all")
    parser.add_argument("--conditions", help="Comma-separated conditions; default all")
    parser.add_argument("--repetitions", type=int, default=1)
    parser.add_argument("--concurrency", type=int, default=4)
    parser.add_argument("--timeout", type=int, default=420)
    args = parser.parse_args()

    cases_file = args.cases_file.resolve()
    all_cases = load_cases(cases_file)
    case_ids = selected(args.cases, [case["id"] for case in all_cases])
    cases = [case for case in all_cases if case["id"] in case_ids]
    conditions = selected(args.conditions, list(CONDITIONS))
    args.run_dir.mkdir(parents=True, exist_ok=True)
    write_manifest(args.run_dir, cases, conditions, args.repetitions, cases_file)

    jobs = [(case, condition, repetition) for repetition in range(1, args.repetitions + 1) for case in cases for condition in conditions]
    random.Random(SEED).shuffle(jobs)
    results: list[dict[str, Any]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.concurrency) as pool:
        futures = [pool.submit(run_one, args.run_dir, case, condition, repetition, args.timeout) for case, condition, repetition in jobs]
        for future in concurrent.futures.as_completed(futures):
            results.append(future.result())

    summary = {
        "total": len(results),
        "completed": sum(item["status"] == "completed" for item in results),
        "failed": sum(item["status"] != "completed" for item in results),
        "total_tokens": sum(item.get("usage", {}).get("total_tokens", 0) for item in results),
        "total_wall_seconds": round(sum(item.get("duration_seconds", 0) for item in results), 3),
    }
    (args.run_dir / "generation-summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
