from __future__ import annotations

import importlib.util
import pathlib
import unittest


SCRIPT = pathlib.Path(__file__).parents[1] / "evals" / "evaluate_tournament.py"
SPEC = importlib.util.spec_from_file_location("evaluate_tournament", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


def viewport(*, small_svg_text: bool = False, bad_chart_size: bool = False, collision: bool = False, clipped_text: bool = False) -> dict:
    return {
        "overflow": {
            "horizontalOverflow": False,
            "unownedCollisionSuspects": [{"overlapShare": 0.4}] if collision else [],
            "clippedTextSuspects": [{"text": "Moonflower"}] if clipped_text else [],
            "smallSvgTextSuspects": [{"text": "Aug 25"}] if small_svg_text else [],
            "chartSizingSuspects": [{"widthShare": 0.1}] if bad_chart_size else [],
        },
        "page": {"counts": {"offscreen_focusables": 0}},
    }


class EvaluateTournamentTests(unittest.TestCase):
    def test_responsive_score_rejects_severely_scaled_svg_text(self) -> None:
        page = {
            "title": "Dashboard",
            "text": "Useful dashboard content",
            "motion_declared": False,
            "external": [],
            "counts": {"status_regions": 1},
        }
        viewports = [viewport(), viewport(small_svg_text=True), viewport(), viewport(), viewport()]
        score, detail = MODULE.automated_score({}, {"error": 0, "warning": 0, "info": 0}, page, viewports, {}, 0, 0)
        self.assertEqual(16, detail["components"]["responsive_integrity"])
        self.assertEqual(96, score)

    def test_responsive_score_rejects_collapsed_chart_plot(self) -> None:
        page = {
            "title": "Dashboard",
            "text": "Useful dashboard content",
            "motion_declared": False,
            "external": [],
            "counts": {"status_regions": 1},
        }
        viewports = [viewport(), viewport(bad_chart_size=True), viewport(), viewport(), viewport()]
        score, detail = MODULE.automated_score({}, {"error": 0, "warning": 0, "info": 0}, page, viewports, {}, 0, 0)
        self.assertEqual(16, detail["components"]["responsive_integrity"])
        self.assertEqual(96, score)

    def test_responsive_score_caps_unowned_collision(self) -> None:
        page = {
            "title": "Landing page",
            "text": "Useful content",
            "motion_declared": False,
            "external": [],
            "counts": {"status_regions": 1},
        }
        viewports = [viewport(), viewport(collision=True), viewport(), viewport(), viewport()]
        score, detail = MODULE.automated_score({}, {"error": 0, "warning": 0, "info": 0}, page, viewports, {}, 0, 0)
        self.assertEqual(16, detail["components"]["responsive_integrity"])
        self.assertEqual(79, score)

    def test_responsive_score_caps_clipped_text(self) -> None:
        page = {
            "title": "Landing page",
            "text": "Useful content",
            "motion_declared": False,
            "external": [],
            "counts": {"status_regions": 1},
        }
        viewports = [viewport(), viewport(), viewport(clipped_text=True), viewport(), viewport()]
        score, detail = MODULE.automated_score({}, {"error": 0, "warning": 0, "info": 0}, page, viewports, {}, 0, 0)
        self.assertEqual(16, detail["components"]["responsive_integrity"])
        self.assertEqual(79, score)


if __name__ == "__main__":
    unittest.main()
