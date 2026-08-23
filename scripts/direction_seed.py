#!/usr/bin/env python3
"""Return a compact, deterministic anti-convergence direction seed."""

from __future__ import annotations

import argparse
import hashlib
import json


AXES = {
    "foundation": (
        "cool high-key",
        "deep low-key",
        "chromatic field",
        "neutral mid-tone",
        "white utility",
        "material-derived",
    ),
    "type_voice": (
        "humanist sans",
        "geometric sans",
        "slab serif",
        "monospace-led",
        "transitional serif",
        "rounded sans",
    ),
    "edge_language": (
        "mostly borderless",
        "soft-radius layers",
        "hairline frames",
        "strong rules",
        "cut-corner geometry",
        "overlapping planes",
    ),
    "section_rhythm": (
        "continuous surface",
        "compact ledger",
        "staggered sequence",
        "clustered islands",
        "mixed density",
        "spacious chapters",
    ),
    "opening_bias": (
        "live state",
        "primary artifact",
        "guided action",
        "index or browse",
        "comparison or evidence",
        "editorial proposition",
    ),
    "dominant_device": (
        "scale and spacing",
        "shape",
        "line and path",
        "image or crop",
        "typographic contrast",
        "color proportion",
    ),
}


def seed_direction(text: str) -> dict[str, str]:
    normalized = " ".join(text.casefold().split())
    digest = hashlib.sha256(normalized.encode("utf-8")).digest()
    return {
        name: choices[digest[index] % len(choices)]
        for index, (name, choices) in enumerate(AXES.items())
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Create a deterministic tie-breaker for greenfield frontend art direction."
    )
    parser.add_argument("text", nargs="+", help="Brand name and primary task")
    args = parser.parse_args()
    print(json.dumps(seed_direction(" ".join(args.text)), indent=2))


if __name__ == "__main__":
    main()
