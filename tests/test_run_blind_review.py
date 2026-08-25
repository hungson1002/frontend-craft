from __future__ import annotations

import importlib.util
import pathlib
import sys
import unittest


SCRIPT = pathlib.Path(__file__).parents[1] / "evals" / "run_blind_review.py"
sys.path.insert(0, str(SCRIPT.parent))
SPEC = importlib.util.spec_from_file_location("run_blind_review", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


class RunBlindReviewTests(unittest.TestCase):
    def test_manifest_cases_file_is_used(self) -> None:
        configured = pathlib.Path("benchmark-runs/custom-cases.yaml")
        expected = (MODULE.ROOT / configured).resolve()
        self.assertEqual(expected, MODULE.cases_file_from_manifest({"cases_file": str(configured)}))

    def test_default_cases_file_remains_available(self) -> None:
        expected = MODULE.ROOT / "evals" / "cases.yaml"
        self.assertEqual(expected, MODULE.cases_file_from_manifest({}))


if __name__ == "__main__":
    unittest.main()
