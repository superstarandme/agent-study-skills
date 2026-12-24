#!/usr/bin/env python3
"""Validate a .agent-study/progress.json against the record contract.

Stdlib only. Usage: python3 scripts/check_progress.py [path]
Exit 0 = valid, 1 = problems listed.
"""
import json
import sys
from datetime import date
from pathlib import Path

REQUIRED = {"name": str, "last_tested": str, "score": (int, float),
            "attempts": int, "next_review": str, "mastered": bool}


def check(data):
    problems = []
    if not isinstance(data, dict) or not isinstance(data.get("concepts"), list):
        return ["top level must be an object with a 'concepts' list"]
    for i, c in enumerate(data["concepts"]):
        if not isinstance(c, dict):
            problems.append(f"concepts[{i}]: not an object")
            continue
        for field, types in REQUIRED.items():
            if field not in c:
                problems.append(f"concepts[{i}]: missing '{field}'")
            elif not isinstance(c[field], types) or isinstance(c[field], bool) != (types is bool):
                problems.append(f"concepts[{i}].{field}: wrong type")
        for field in ("last_tested", "next_review"):
            if field in c:
                try:
                    date.fromisoformat(c[field])
                except (ValueError, TypeError):
                    problems.append(f"concepts[{i}].{field}: not an ISO date")
        if isinstance(c.get("score"), (int, float)) and not 0 <= c["score"] <= 10:
            problems.append(f"concepts[{i}].score: outside 0-10")
    return problems


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".agent-study/progress.json")
    if not path.exists():
        print(f"no progress record at {path} (nothing learned yet?)")
        return 1
    problems = check(json.loads(path.read_text(encoding="utf-8")))
    for p in problems:
        print("ERROR:", p)
    print("OK: progress record valid" if not problems else f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
