import importlib.util
import pathlib
import unittest


SCRIPT = pathlib.Path(__file__).parents[1] / "scripts" / "direction_seed.py"
SPEC = importlib.util.spec_from_file_location("direction_seed", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


class DirectionSeedTests(unittest.TestCase):
    def test_is_deterministic_and_complete(self):
        first = MODULE.seed_direction("Northbound Sleeper booking")
        second = MODULE.seed_direction("  northbound   sleeper BOOKING ")
        self.assertEqual(first, second)
        self.assertEqual(set(first), set(MODULE.AXES))

    def test_independent_briefs_do_not_collapse_to_one_seed(self):
        seeds = {
            tuple(MODULE.seed_direction(name).values())
            for name in ("seed exchange", "audio archive", "bearing quote", "night train")
        }
        self.assertEqual(len(seeds), 4)


if __name__ == "__main__":
    unittest.main()
