#!/usr/bin/env python3
"""Freeze a showdown run: hash artifacts, audit each, copy to blind labels.

Produces in <rundir>/:
    FREEZE.json   - hashes, sizes, per-file audit findings (public)
    blind/A.html.. - anonymized copies for review (public)
    MAPPING.json  - label -> condition (SEALED: reviewer must not open)

Usage:
    python scripts/freeze_showdown.py benchmark-runs/showdown-ca-phe-v1 [--seed N]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import shutil
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from audit_frontend import audit_file  # noqa: E402


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description="Freeze showdown run.")
    parser.add_argument("rundir")
    parser.add_argument("--seed", type=int, default=20260825)
    args = parser.parse_args()

    rundir = Path(args.rundir).expanduser().resolve()
    conditions = sorted(p for p in rundir.iterdir() if p.is_dir() and (p / "index.html").exists())
    if not conditions:
        print("No completed conditions (missing index.html).", file=sys.stderr)
        return 2

    rng = random.Random(args.seed)
    labels = [chr(ord("A") + i) for i in range(len(conditions))]
    rng.shuffle(labels)

    blinddir = rundir / "blind"
    blinddir.mkdir(exist_ok=True)
    freeze: dict = {"seed": args.seed, "conditions": {}, "mapping": {}}
    for cond, label in zip(conditions, labels):
        src = cond / "index.html"
        digest = sha256(src)
        size = src.stat().st_size
        findings = [
            {"severity": f.severity, "code": f.code, "message": f.message, "line": f.line}
            for f in audit_file(src)
        ]
        counts = {sev: sum(1 for f in findings if f["severity"] == sev) for sev in ("error", "warning", "info")}
        freeze["conditions"][cond.name] = {
            "sha256": digest,
            "bytes": size,
            "audit": counts,
            "findings": findings,
        }
        freeze["mapping"][label] = cond.name
        shutil.copyfile(src, blinddir / f"{label}.html")

    (rundir / "FREEZE.json").write_text(
        json.dumps(
            {"seed": args.seed, "conditions": freeze["conditions"]},
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    (rundir / "MAPPING.json").write_text(
        json.dumps({"sealed": "reviewer must not open before scoring", "mapping": freeze["mapping"]}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"Froze {len(conditions)} conditions -> blind/{', '.join(sorted(freeze['mapping']))}")
    for cond, data in sorted(freeze["conditions"].items()):
        print(f"  {cond}: {data['bytes']} bytes, sha {data['sha256'][:12]}, audit {data['audit']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
