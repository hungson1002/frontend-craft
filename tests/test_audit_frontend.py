from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from audit_frontend import audit_file, iter_html_files  # noqa: E402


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
            {"missing-lang", "missing-viewport", "duplicate-id", "heading-level-jump", "unlabelled-control", "missing-image-alt", "unnamed-button"}.issubset(codes)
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
        if not __import__("shutil").which("node"):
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


if __name__ == "__main__":
    unittest.main()
