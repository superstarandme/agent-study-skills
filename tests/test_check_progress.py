import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from check_progress import check

GOOD = {"concepts": [{"name": "ROS2 Publisher", "last_tested": "2026-12-24",
                      "score": 6, "attempts": 2, "next_review": "2026-12-26",
                      "mastered": False}]}


class TestCheckProgress(unittest.TestCase):
    def test_good_record(self):
        self.assertEqual(check(GOOD), [])

    def test_missing_field(self):
        bad = {"concepts": [{"name": "x"}]}
        self.assertTrue(any("missing" in p for p in check(bad)))

    def test_bad_date_and_score(self):
        bad = {"concepts": [dict(GOOD["concepts"][0], next_review="soon", score=99)]}
        problems = check(bad)
        self.assertTrue(any("ISO date" in p for p in problems))
        self.assertTrue(any("0-10" in p for p in problems))


if __name__ == "__main__":
    unittest.main()
