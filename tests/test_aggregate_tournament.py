from __future__ import annotations

import importlib.util
import pathlib
import unittest


SCRIPT = pathlib.Path(__file__).parents[1] / "evals" / "aggregate_tournament.py"
SPEC = importlib.util.spec_from_file_location("aggregate_tournament", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


class AggregateTournamentTests(unittest.TestCase):
    def test_single_candidate_review_is_valid(self) -> None:
        result = {
            "ranking": ["A"],
            "entries": [{"label": "A", "scores": {}}],
        }
        ranking, entries = MODULE.validate_review_result(result, {"A": "frontend-craft"})
        self.assertEqual(["A"], ranking)
        self.assertEqual(["A"], list(entries))

    def test_duplicate_review_label_is_rejected(self) -> None:
        result = {
            "ranking": ["A", "A"],
            "entries": [
                {"label": "A", "scores": {}},
                {"label": "A", "scores": {}},
            ],
        }
        with self.assertRaisesRegex(ValueError, "exactly once"):
            MODULE.validate_review_result(result, {"A": "frontend-craft"})

    def test_single_condition_headline_omits_competitive_efficiency(self) -> None:
        score = MODULE.headline_score(94.67, 90.70, None)
        self.assertAlmostEqual(91.8027777778, score)

    def test_competitive_headline_keeps_efficiency_weight(self) -> None:
        score = MODULE.headline_score(90, 80, 70)
        self.assertEqual(81.5, score)


if __name__ == "__main__":
    unittest.main()
