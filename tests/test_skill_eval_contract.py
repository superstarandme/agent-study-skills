"""Skill eval contract: every skill must state how success is verified.

Quality gate from team learning: no eval, no claim of improvement.
Each SKILL.md must mention a verification step (check/test/verify/score)
so a learner can tell whether the skill actually worked.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFY = re.compile(r"\b(verif\w*|check\w*|test\w*|score\w*|rubric)\b", re.I)


class SkillEvalContractTest(unittest.TestCase):
    def test_every_skill_states_verification(self):
        files = sorted((ROOT / "skills").glob("*/SKILL.md"))
        self.assertEqual(len(files), 8)
        for path in files:
            with self.subTest(skill=path.parent.name):
                self.assertRegex(path.read_text(encoding="utf-8"), VERIFY)


if __name__ == "__main__":
    unittest.main()
