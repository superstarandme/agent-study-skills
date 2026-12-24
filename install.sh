#!/usr/bin/env bash
# Install agent-study-skills into your agent's skills directory.
# Usage: ./install.sh [target-dir]   (default: ~/.claude/skills)
set -euo pipefail
TARGET="${1:-$HOME/.claude/skills}"
SRC="$(cd "$(dirname "$0")" && pwd)/skills"
mkdir -p "$TARGET"
count=0
for skill in "$SRC"/*/; do
  name="$(basename "$skill")"
  cp -r "$skill" "$TARGET/$name"
  echo "installed: $name"
  count=$((count + 1))
done
echo "Done: $count skills installed to $TARGET"
