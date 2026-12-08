from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from design_blueprint import generate_blueprint  # noqa: E402


class DesignBlueprintTests(unittest.TestCase):
    def test_luxury_vietnamese_resort_selects_editorial_monograph(self) -> None:
        bp = generate_blueprint(
            "LAM SƠN khu nghỉ dưỡng kiến trúc đá bazan gỗ tuyết tùng khoáng nóng Aman Kinfolk"
        )
        self.assertEqual("editorial-monograph", bp["archetype"])
        self.assertEqual("vi", bp["locale"])
        self.assertTrue(bp["omit_mono"])
        self.assertIn("0px", bp["morphology"]["radii"])
        self.assertIn("ZERO rounded-full", bp["morphology"]["radii"])
        self.assertIn("1-2", bp["morphology"]["spacing_and_measure"])
        self.assertIn("<=3", bp["morphology"]["controls"])
        self.assertIsNotNone(bp["vietnamese_typography"])

    def test_ai_workflow_platform_selects_modern_saas(self) -> None:
        bp = generate_blueprint("PulseFlow AI agent workflow orchestration developer SaaS platform")
        self.assertEqual("modern-saas", bp["archetype"])
        self.assertFalse(bp["omit_mono"])
        self.assertIn("overflow-x-auto", bp["morphology"]["motion_and_texture"])

    def test_analytics_dashboard_selects_operating_console(self) -> None:
        bp = generate_blueprint("Internal observability metrics analytics ops console dashboard table")
        self.assertEqual("operating-console", bp["archetype"])
        self.assertGreaterEqual(bp["dials"]["density"], 7)

    def test_project_dir_detects_nextjs_tailwind_v4_framer_motion_and_images(self) -> None:
        with tempfile.TemporaryDirectory() as raw:
            project = Path(raw)
            (project / "package.json").write_text(
                json.dumps(
                    {
                        "dependencies": {"next": "16.3.2", "react": "19.2.8", "framer-motion": "13.1.1"},
                        "devDependencies": {"tailwindcss": "4.3.3", "@tailwindcss/postcss": "4.3.3"},
                    }
                ),
                encoding="utf-8",
            )
            (project / "next.config.mjs").write_text(
                'export default { output: "export" };\n', encoding="utf-8"
            )
            img_dir = project / "public" / "images"
            img_dir.mkdir(parents=True)
            (img_dir / "hero-pavilion.jpg").write_bytes(b"fake")
            (img_dir / "thermal-bath.jpg").write_bytes(b"fake")

            bp = generate_blueprint("luxury resort architecture", project_dir=project)

        ctx = bp["project_context"]
        self.assertEqual("nextjs", ctx["framework"])
        self.assertEqual("v4", ctx["tailwind_version"])
        self.assertEqual("framer-motion", ctx["motion_package"])
        self.assertTrue(ctx["next_static_export"])
        self.assertEqual(2, len(ctx["local_images"]))
        self.assertIn("PHOTOGRAPHY PRESENT", bp["media_directive"])

    def test_layout_choreography_query_selects_kinetic_exhibition_with_sticky_law(self) -> None:
        bp = generate_blueprint("thiết kế trang web hiệu ứng bố cục sáng tạo awwwards")
        self.assertEqual("kinetic-exhibition", bp["archetype"])
        self.assertEqual("vi", bp["locale"])
        self.assertIn("clip-path", bp["morphology"]["surfaces_and_forms"])
        self.assertIn("overflow-x: clip", bp["morphology"]["motion_and_texture"])

    def test_cli_json_output_is_valid_json(self) -> None:
        proc = subprocess.run(
            [
                sys.executable,
                str(ROOT / "scripts" / "design_blueprint.py"),
                "Specialty coffee roastery e-commerce shop",
                "--format",
                "json",
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        data = json.loads(proc.stdout)
        self.assertEqual("tactile-commerce", data["archetype"])
        self.assertIn("morphology", data)
        self.assertIn("stack_guardrails", data)


if __name__ == "__main__":
    unittest.main()
