from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from audit_frontend import audit_file, audit_source_file, iter_html_files  # noqa: E402


def write_fixture(directory: Path, name: str, content: str) -> Path:
    path = directory / name
    path.write_text(content, encoding="utf-8")
    return path


class AuditFrontendTests(unittest.TestCase):
    def test_clean_document_has_no_errors_or_warnings(self) -> None:
        html = """<!doctype html>
<html lang="en">
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <style>
    button { transition: opacity 120ms ease; }
    @media (prefers-reduced-motion: reduce) { button { transition: none; } }
  </style>
</head>
<body>
  <main>
    <h1>Sign in</h1>
    <form>
      <label for="email">Email</label>
      <input id="email" type="email" autocomplete="email">
      <button type="submit">Continue</button>
    </form>
  </main>
</body>
</html>"""
        with tempfile.TemporaryDirectory() as raw:
            findings = audit_file(write_fixture(Path(raw), "clean.html", html))
        self.assertFalse([item for item in findings if item.severity in {"error", "warning"}])

    def test_reports_structural_accessibility_errors(self) -> None:
        html = """<!doctype html>
<html>
<head><title>Broken</title></head>
<body>
  <main>
    <h1 id="same">Example</h1>
    <h3 id="same">Skipped heading</h3>
    <input type="text">
    <img src="example.png">
    <button><svg aria-hidden="true"></svg></button>
  </main>
</body>
</html>"""
        with tempfile.TemporaryDirectory() as raw:
            findings = audit_file(write_fixture(Path(raw), "broken.html", html))
        codes = {item.code for item in findings}
        self.assertTrue(
            {
                "missing-lang",
                "missing-viewport",
                "duplicate-id",
                "heading-level-jump",
                "unlabelled-control",
                "missing-image-alt",
                "unnamed-button",
            }.issubset(codes)
        )

    def test_reports_motion_without_reduced_motion(self) -> None:
        html = """<!doctype html>
<html lang="en">
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <style>.card { animation: enter 300ms ease; transition: all 200ms; }</style>
</head>
<body><main><h1>Motion</h1></main></body>
</html>"""
        with tempfile.TemporaryDirectory() as raw:
            findings = audit_file(write_fixture(Path(raw), "motion.html", html))
        codes = {item.code for item in findings}
        self.assertIn("missing-reduced-motion", codes)
        self.assertIn("transition-all", codes)

    def test_reports_inline_javascript_syntax_error_when_node_is_available(self) -> None:
        if not shutil.which("node"):
            self.skipTest("Node.js is not installed")
        html = """<!doctype html><html lang="en"><head><meta name="viewport" content="width=device-width"></head><body><main></main><script>const broken = ;</script></body></html>"""
        with tempfile.TemporaryDirectory() as raw:
            findings = audit_file(write_fixture(Path(raw), "broken-script.html", html))
        self.assertIn("javascript-syntax-error", {item.code for item in findings})

    def test_directory_scan_ignores_generated_dependencies(self) -> None:
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw)
            write_fixture(root, "index.html", "<main></main>")
            dependency = root / "node_modules" / "package"
            dependency.mkdir(parents=True)
            write_fixture(dependency, "index.html", "<main></main>")
            files = iter_html_files([str(root)])
        self.assertEqual(1, len(files))

    def test_reports_low_contrast_pair(self) -> None:
        html = """<!doctype html>
<html lang="en">
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <style>.muted { color: #8A8A8A; background: #FFFFFF; font-size: 15px; }</style>
</head>
<body><main><h1>Contrast</h1><p class="muted">Low contrast</p></main></body>
</html>"""
        with tempfile.TemporaryDirectory() as raw:
            findings = audit_file(write_fixture(Path(raw), "contrast.html", html))
        contrast = [item for item in findings if item.code == "low-contrast-pair"]
        self.assertEqual(1, len(contrast))
        self.assertEqual("error", contrast[0].severity)
        self.assertIn("3.45", contrast[0].message)

    def test_accepts_passing_contrast_pair(self) -> None:
        html = """<!doctype html>
<html lang="en">
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <style>.muted { color: #5F5A50; background: #FAFAF9; font-size: 15px; }</style>
</head>
<body><main><h1>Contrast</h1><p class="muted">Readable</p></main></body>
</html>"""
        with tempfile.TemporaryDirectory() as raw:
            findings = audit_file(write_fixture(Path(raw), "contrast-ok.html", html))
        self.assertNotIn("low-contrast-pair", {item.code for item in findings})

    def test_reports_tiny_font_size_without_background(self) -> None:
        html = """<!doctype html>
<html lang="en">
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <style>.caption { font-size: 10px; }</style>
</head>
<body><main><h1>Tiny</h1><p class="caption">Small print</p></main></body>
</html>"""
        with tempfile.TemporaryDirectory() as raw:
            findings = audit_file(write_fixture(Path(raw), "tiny.html", html))
        self.assertIn("tiny-font-size", {item.code for item in findings})

    def test_render_audit_and_viewport_probes_parse(self) -> None:
        node = shutil.which("node")
        if not node:
            self.skipTest("Node.js is not installed")
        for script_name in ("render_audit.js", "viewport_probe.js"):
            probe = ROOT / "scripts" / script_name
            self.assertTrue(probe.is_file(), f"Missing {script_name}")
            process = subprocess.run([node, "--check", str(probe)], capture_output=True, text=True)
            self.assertEqual(0, process.returncode, process.stderr)

    def test_accepts_11px_tracked_uppercase_eyebrow(self) -> None:
        html = """<!doctype html>
<html lang="vi">
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <style>.eyebrow { font-size: 11px; text-transform: uppercase; letter-spacing: 0.2em; }</style>
</head>
<body><main><h1>Lam Sơn</h1><p class="eyebrow">Chương I</p></main></body>
</html>"""
        with tempfile.TemporaryDirectory() as raw:
            findings = audit_file(write_fixture(Path(raw), "eyebrow.html", html))
        self.assertNotIn("tiny-font-size", {item.code for item in findings})

    def test_check_source_reports_tsx_defects(self) -> None:
        tsx = """export function Hero() {
  return (
    <section className="w-screen transition-all">
      <img src="https://picsum.photos/800/600" />
    </section>
  );
}
"""
        with tempfile.TemporaryDirectory() as raw:
            src = write_fixture(Path(raw), "Hero.tsx", tsx)
            findings = audit_source_file(src)
        codes = {item.code for item in findings}
        self.assertTrue(
            {
                "transition-all",
                "viewport-width-overflow",
                "placeholder-external-media",
                "missing-image-alt",
            }.issubset(codes)
        )

    def test_skill_references_exist(self) -> None:
        skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        for ref in ("design-data.md", "micro-craft.md", "moves.md", "slop-rules.md", "stack-patterns.md"):
            self.assertTrue((ROOT / "references" / ref).is_file(), f"Missing reference {ref}")
            self.assertIn(f"references/{ref}", skill_text)
        self.assertTrue((ROOT / "scripts" / "design_blueprint.py").is_file())
        self.assertIn("scripts/design_blueprint.py", skill_text)


if __name__ == "__main__":
    unittest.main()
