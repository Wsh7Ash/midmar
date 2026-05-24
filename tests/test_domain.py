import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "services" / "api"))
import core

class DomainTests(unittest.TestCase):
    def test_pedigree_cycle_is_prevented(self):
        self.assertTrue(core.would_create_pedigree_cycle("camel-2", "camel-1", core.SEED["pedigrees"]))

    def test_split_speeds_are_reproducible(self):
        speeds = core.split_speeds(4000, [100, 100, 100, 100])
        self.assertEqual(speeds, [10.0, 10.0, 10.0, 10.0])

    def test_invalid_show_score_is_rejected(self):
        with self.assertRaises(ValueError):
            core.validate_show_score(101)

if __name__ == "__main__":
    unittest.main()
