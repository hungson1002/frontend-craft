#!/usr/bin/env python3
"""Dependency-free static audit for HTML frontend artifacts.

This catches deterministic structural risks. It intentionally does not claim
visual correctness; pair it with rendered viewport and interaction testing.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from dataclasses import asdict, dataclass
from html.parser import HTMLParser
from pathlib import Path
from typing import Iterable


EXCLUDED_DIRS = {
    ".git",
    ".next",
    ".nuxt",
    ".output",
    "build",
    "coverage",
    "dist",
    "node_modules",
    "vendor",
}


@dataclass
class Finding:
    file: str
    severity: str
    code: str
    message: str
    line: int | None = None


class FrontendParser(HTMLParser):
    def __init__(self, file: Path) -> None:
        super().__init__(convert_charrefs=True)
        self.file = file
        self.findings: list[Finding] = []
        self.html_seen = False
        self.html_lang = ""
        self.viewport_seen = False
        self.ids: list[tuple[str, int]] = []
        self.label_fors: set[str] = set()
        self.label_depth = 0
        self.controls: list[tuple[str, dict[str, str], bool, int]] = []
        self.images: list[tuple[dict[str, str], int]] = []
        self.buttons: list[dict[str, object]] = []
        self.open_text: list[dict[str, object]] = []
        self.headings: list[tuple[int, str, int]] = []
        self.main_count = 0
        self.style_depth = 0
        self.style_parts: list[str] = []
        self.inline_styles: list[str] = []
        self.script_depth = 0
        self.script_parts: list[str] = []
        self.script_type = ""
        self.script_line = 0
        self.inline_scripts: list[tuple[str, str, int]] = []

    def add(self, severity: str, code: str, message: str, line: int | None = None) -> None:
        self.findings.append(Finding(str(self.file), severity, code, message, line))

    @staticmethod
    def attrs_dict(attrs: list[tuple[str, str | None]]) -> dict[str, str]:
        return {key.lower(): value or "" for key, value in attrs}

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        values = self.attrs_dict(attrs)
        line = self.getpos()[0]

        if tag == "html":
            self.html_seen = True
            self.html_lang = values.get("lang", "").strip()
        elif tag == "meta" and values.get("name", "").lower() == "viewport":
            self.viewport_seen = "width=device-width" in values.get("content", "").lower().replace(" ", "")
        elif tag == "label":
            self.label_depth += 1
            target = values.get("for", "").strip()
            if target:
                self.label_fors.add(target)
        elif tag in {"input", "select", "textarea"}:
            self.controls.append((tag, values, self.label_depth > 0, line))
        elif tag == "img":
            self.images.append((values, line))
        elif tag == "main":
            self.main_count += 1

        element_id = values.get("id", "").strip()
        if element_id:
            self.ids.append((element_id, line))

        if "style" in values:
            self.inline_styles.append(values["style"])

        if tag in {"button", "a"}:
            node: dict[str, object] = {"tag": tag, "attrs": values, "text": [], "line": line}
            self.open_text.append(node)
            if tag == "button":
                self.buttons.append(node)

        heading_match = re.fullmatch(r"h([1-6])", tag)
        if heading_match:
            self.headings.append((int(heading_match.group(1)), tag, line))

        if "onclick" in values and tag not in {"a", "button", "input", "summary"}:
            role = values.get("role", "").lower()
            tabindex = values.get("tabindex", "")
            if role != "button" or tabindex not in {"0", "-1"}:
                self.add(
                    "warning",
                    "nonsemantic-click-target",
                    f"<{tag}> has onclick without a complete native interactive role.",
                    line,
                )

        if tag == "a" and values.get("target", "").lower() == "_blank":
            rel = set(values.get("rel", "").lower().split())
            if "noopener" not in rel:
                self.add("warning", "unsafe-blank-target", "target=_blank is missing rel=noopener.", line)

        if tag == "video" and "autoplay" in values and "muted" not in values:
            self.add("warning", "unmuted-autoplay", "Autoplay video is not muted.", line)

        if tag == "style":
            self.style_depth += 1
        elif tag == "script" and not values.get("src"):
            script_type = values.get("type", "").strip().lower()
            if script_type in {"", "module", "text/javascript", "application/javascript"}:
                self.script_depth += 1
                if self.script_depth == 1:
                    self.script_parts = []
                    self.script_type = script_type
                    self.script_line = line

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)

    def handle_data(self, data: str) -> None:
        if self.style_depth:
            self.style_parts.append(data)
        if self.script_depth:
            self.script_parts.append(data)
        for node in self.open_text:
            text_parts = node["text"]
            assert isinstance(text_parts, list)
            text_parts.append(data)

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag == "label" and self.label_depth:
            self.label_depth -= 1
        if tag == "style" and self.style_depth:
            self.style_depth -= 1
        if tag == "script" and self.script_depth:
            self.script_depth -= 1
            if self.script_depth == 0:
                self.inline_scripts.append(("".join(self.script_parts), self.script_type, self.script_line))
        if tag in {"button", "a"}:
            for index in range(len(self.open_text) - 1, -1, -1):
                if self.open_text[index]["tag"] == tag:
                    self.open_text.pop(index)
                    break

    def finalize(self) -> list[Finding]:
        if self.html_seen and not self.html_lang:
            self.add("warning", "missing-lang", "The <html> element has no lang value.")
        if self.html_seen and not self.viewport_seen:
            self.add("error", "missing-viewport", "Missing viewport meta with width=device-width.")

        id_lines: dict[str, list[int]] = {}
        for value, line in self.ids:
            id_lines.setdefault(value, []).append(line)
        for value, lines in id_lines.items():
            if len(lines) > 1:
                self.add("error", "duplicate-id", f"ID '{value}' occurs {len(lines)} times.", lines[1])

        known_ids = set(id_lines)
        for target in sorted(self.label_fors - known_ids):
            self.add("warning", "broken-label-target", f"Label for='{target}' points to no element.")

        excluded_input_types = {"button", "hidden", "image", "reset", "submit"}
        for tag, attrs, wrapped, line in self.controls:
            input_type = attrs.get("type", "text").lower() if tag == "input" else tag
            if input_type in excluded_input_types:
                continue
            control_id = attrs.get("id", "").strip()
            labelled = bool(
                wrapped
                or (control_id and control_id in self.label_fors)
                or attrs.get("aria-label", "").strip()
                or attrs.get("aria-labelledby", "").strip()
            )
            if not labelled:
                self.add("error", "unlabelled-control", f"<{tag}> ({input_type}) has no accessible label.", line)

            autocomplete = attrs.get("autocomplete", "").strip().lower()
            if input_type == "email" and not autocomplete:
                self.add("info", "missing-email-autocomplete", "Email input has no autocomplete value.", line)
            if input_type == "password" and autocomplete not in {"current-password", "new-password"}:
                self.add(
                    "info",
                    "missing-password-autocomplete",
                    "Password input should declare current-password or new-password autocomplete.",
                    line,
                )

        for attrs, line in self.images:
            if "alt" not in attrs:
                self.add("error", "missing-image-alt", "Image is missing an alt attribute.", line)
            if not attrs.get("width") or not attrs.get("height"):
                self.add("info", "image-size-unspecified", "Image has no explicit width and height attributes.", line)

        for button in self.buttons:
            attrs = button["attrs"]
            text_parts = button["text"]
            assert isinstance(attrs, dict) and isinstance(text_parts, list)
            text = " ".join("".join(text_parts).split())
            named = bool(
                text
                or str(attrs.get("aria-label", "")).strip()
                or str(attrs.get("aria-labelledby", "")).strip()
                or str(attrs.get("title", "")).strip()
            )
            if not named:
                self.add("error", "unnamed-button", "Button has no accessible name.", int(button["line"]))

        if self.html_seen and self.main_count == 0:
            self.add("info", "missing-main", "Document has no <main> landmark.")
        if self.main_count > 1:
            self.add("error", "multiple-main", f"Document has {self.main_count} <main> landmarks.")

        previous_level = 0
        for level, _, line in self.headings:
            if previous_level and level > previous_level + 1:
                self.add(
                    "warning",
                    "heading-level-jump",
                    f"Heading level jumps from h{previous_level} to h{level}.",
                    line,
                )
            previous_level = level

        css = "\n".join(self.style_parts + self.inline_styles)
        css_lower = css.lower()
        has_motion = bool(re.search(r"\b(animation|transition)\s*:", css_lower))
        if has_motion and "prefers-reduced-motion" not in css_lower:
            self.add("warning", "missing-reduced-motion", "CSS motion exists without a reduced-motion query.")
        if re.search(r"\btransition\s*:\s*all\b", css_lower):
            self.add("warning", "transition-all", "transition: all can animate unintended properties.")
        if re.search(r"\bwidth\s*:\s*100vw\b", css_lower):
            self.add("warning", "viewport-width-overflow", "width: 100vw can create horizontal overflow.")
        if "100vh" in css_lower and not ("100dvh" in css_lower or "100svh" in css_lower):
            self.add("warning", "static-viewport-height", "100vh is used without a dynamic viewport fallback.")
        if re.search(r"\boverflow-x\s*:\s*hidden\b", css_lower):
            self.add("info", "overflow-hidden-mask", "overflow-x: hidden may mask a layout defect; verify rendered overflow.")
        if re.search(r"\boutline\s*:\s*(?:0|none)\b", css_lower) and ":focus-visible" not in css_lower:
            self.add("warning", "focus-outline-removed", "Outline is removed without a visible focus replacement.")

        for index, line_text in enumerate(css.splitlines(), start=1):
            if "@media" in line_text.lower():
                continue
            match = re.search(r"\bmin-width\s*:\s*(\d{3,})px\b", line_text.lower())
            if match and int(match.group(1)) > 390:
                self.add(
                    "warning",
                    "large-min-width",
                    f"A {match.group(1)}px min-width may overflow narrow viewports; verify the rendered component.",
                )

        return self.findings


def iter_html_files(paths: Iterable[str]) -> list[Path]:
    files: set[Path] = set()
    for raw in paths:
        path = Path(raw).expanduser().resolve()
        if path.is_file() and path.suffix.lower() in {".html", ".htm"}:
            files.add(path)
        elif path.is_dir():
            for candidate in path.rglob("*"):
                if any(part in EXCLUDED_DIRS for part in candidate.parts):
                    continue
                if candidate.is_file() and candidate.suffix.lower() in {".html", ".htm"}:
                    files.add(candidate.resolve())
    return sorted(files)


def audit_file(path: Path) -> list[Finding]:
    parser = FrontendParser(path)
    try:
        parser.feed(path.read_text(encoding="utf-8"))
        parser.close()
    except (OSError, UnicodeError) as exc:
        return [Finding(str(path), "error", "file-read-error", str(exc))]
    findings = parser.finalize()
    node = shutil.which("node")
    if parser.inline_scripts and node:
        for source, script_type, line in parser.inline_scripts:
            temporary_name = ""
            try:
                suffix = ".mjs" if script_type == "module" else ".js"
                with tempfile.NamedTemporaryFile("w", suffix=suffix, encoding="utf-8", delete=False) as handle:
                    handle.write(source)
                    temporary_name = handle.name
                process = subprocess.run(
                    [node, "--check", temporary_name],
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                )
                if process.returncode:
                    detail = next(
                        (item.strip() for item in process.stderr.splitlines() if "SyntaxError" in item),
                        "Inline JavaScript did not parse.",
                    )
                    findings.append(Finding(str(path), "error", "javascript-syntax-error", detail, line))
            except OSError as exc:
                findings.append(Finding(str(path), "warning", "javascript-check-failed", str(exc), line))
            finally:
                if temporary_name:
                    Path(temporary_name).unlink(missing_ok=True)
    elif parser.inline_scripts and not node:
        findings.append(Finding(str(path), "info", "javascript-check-unavailable", "Node.js was not found; inline JavaScript syntax was not checked."))
    return findings


def print_text(files: list[Path], findings: list[Finding]) -> None:
    grouped: dict[str, list[Finding]] = {str(path): [] for path in files}
    for finding in findings:
        grouped.setdefault(finding.file, []).append(finding)

    for file, items in grouped.items():
        print(file)
        if not items:
            print("  PASS: no deterministic findings")
            continue
        for item in sorted(items, key=lambda value: ({"error": 0, "warning": 1, "info": 2}[value.severity], value.line or 0)):
            location = f" line {item.line}" if item.line else ""
            print(f"  [{item.severity.upper()}] {item.code}{location}: {item.message}")

    counts = Counter(item.severity for item in findings)
    print(
        f"\nAudited {len(files)} file(s): "
        f"{counts['error']} error(s), {counts['warning']} warning(s), {counts['info']} info."
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Static frontend audit for HTML files.")
    parser.add_argument("paths", nargs="+", help="HTML files or directories to scan")
    parser.add_argument("--format", choices=("text", "json"), default="text")
    parser.add_argument("--fail-on", choices=("error", "warning", "never"), default="error")
    args = parser.parse_args()

    files = iter_html_files(args.paths)
    if not files:
        print("No HTML files found.", file=sys.stderr)
        return 2

    findings = [finding for file in files for finding in audit_file(file)]
    counts = Counter(item.severity for item in findings)

    if args.format == "json":
        print(
            json.dumps(
                {
                    "files": [str(path) for path in files],
                    "summary": {"errors": counts["error"], "warnings": counts["warning"], "info": counts["info"]},
                    "findings": [asdict(item) for item in findings],
                },
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        print_text(files, findings)

    if args.fail_on == "never":
        return 0
    if args.fail_on == "warning" and (counts["error"] or counts["warning"]):
        return 1
    if args.fail_on == "error" and counts["error"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
