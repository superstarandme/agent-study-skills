import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import validate_skills
from validate_skills import parse_frontmatter, validate

GOOD = """---
name: demo
description: A demo skill used only for testing the validator logic here.
---

# Demo

""" + ("Body text. " * 30)


class TestValidate(unittest.TestCase):
    def test_real_skills_pass(self):
        self.assertEqual(validate(), [])

    def test_parse_frontmatter(self):
        fields, body = parse_frontmatter(GOOD)
        self.assertEqual(fields["name"], "demo")
        self.assertIn("# Demo", body)

    def test_name_mismatch_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "other-name"
            folder.mkdir()
            (folder / "SKILL.md").write_text(GOOD, encoding="utf-8")
            errors = validate(Path(tmp))
            self.assertTrue(any("does not match" in e for e in errors))

    def test_missing_frontmatter_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "demo"
            folder.mkdir()
            (folder / "SKILL.md").write_text("# No frontmatter\n", encoding="utf-8")
            self.assertTrue(validate(Path(tmp)))


if __name__ == "__main__":
    unittest.main()


class TestCheckIndexes(unittest.TestCase):
    def test_readme_missing_skill_is_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "skills").mkdir()
            (root / "README.md").write_text("# nothing here", encoding="utf-8")
            errors = validate_skills.check_indexes(root / "skills", {"self-test"})
            self.assertTrue(any("missing from table" in e for e in errors))

    def test_manifest_mismatch_is_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "skills").mkdir()
            (root / ".claude-plugin").mkdir()
            (root / ".claude-plugin" / "plugin.json").write_text(
                '{"skills": ["./skills/other"]}', encoding="utf-8")
            errors = validate_skills.check_indexes(root / "skills", {"self-test"})
            self.assertTrue(any("plugin.json" in e for e in errors))
