#!/usr/bin/env python3
"""Validate every SKILL.md in skills/: frontmatter name/description present,
name matches its folder, body non-empty, and README + plugin manifest list
exactly the same skills (no doc drift). Exits non-zero on errors."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"


def parse_frontmatter(text):
    match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.DOTALL)
    if not match:
        return None, text
    fields = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    return fields, match.group(2)


def validate(skills_dir=SKILLS_DIR):
    errors = []
    skill_files = sorted(skills_dir.glob("*/SKILL.md"))
    if not skill_files:
        errors.append(f"no SKILL.md files found under {skills_dir}")
    for path in skill_files:
        fields, body = parse_frontmatter(path.read_text(encoding="utf-8"))
        if fields is None:
            errors.append(f"{path}: missing YAML frontmatter")
            continue
        name = fields.get("name", "")
        if name != path.parent.name:
            errors.append(f"{path}: name '{name}' does not match folder '{path.parent.name}'")
        if len(fields.get("description", "")) < 40:
            errors.append(f"{path}: description missing or too short")
        if len(body.strip()) < 200:
            errors.append(f"{path}: body too short")
        for section in ("## Workflow", "## Rules"):
            if section not in body:
                errors.append(f"{path}: missing '{section}' section (execution contract)")
    errors.extend(check_indexes(skills_dir, {p.parent.name for p in skill_files}))
    return errors


def check_indexes(skills_dir, names):
    """README table and .claude-plugin/plugin.json must list every skill."""
    errors = []
    root = skills_dir.parent
    readme = root / "README.md"
    if readme.exists():
        text = readme.read_text(encoding="utf-8")
        for name in sorted(names):
            if f"skills/{name}/SKILL.md" not in text:
                errors.append(f"README.md: skill '{name}' missing from table")
    manifest = root / ".claude-plugin" / "plugin.json"
    if manifest.exists():
        listed = {Path(s).name for s in json.loads(manifest.read_text(encoding="utf-8")).get("skills", [])}
        if listed != names:
            errors.append(f"plugin.json: skills {sorted(listed)} != folders {sorted(names)}")
    return errors


if __name__ == "__main__":
    problems = validate()
    if problems:
        for problem in problems:
            print("ERROR:", problem)
        sys.exit(1)
    count = len(list(SKILLS_DIR.glob("*/SKILL.md")))
    print(f"OK: {count} skills validated")
