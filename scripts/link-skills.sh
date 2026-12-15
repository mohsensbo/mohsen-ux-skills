#!/usr/bin/env bash
set -euo pipefail

# Maintainer script, not an installer. Links every skill in this repo into
# the skill directories an agent reads, so a `git pull` keeps them current.
# Re-run after adding, removing or renaming a skill.
#
#   scripts/link-skills.sh                 # ~/.claude/skills and ~/.agents/skills
#   scripts/link-skills.sh <dir> [<dir>]   # only the directories given

REPO="$(cd "$(dirname "$0")/.." && pwd)"
if [ "$#" -gt 0 ]; then DESTS=("$@"); else DESTS=("$HOME/.claude/skills" "$HOME/.agents/skills"); fi

for DEST in "${DESTS[@]}"; do
  mkdir -p "$DEST"
  # Remove links into this repo whose skill no longer exists (renamed or removed).
  for link in "$DEST"/*; do
    [ -L "$link" ] || continue
    target="$(readlink "$link")"
    case "$target" in
      "$REPO"/skills/*) [ -e "$target" ] || { rm "$link"; echo "removed stale $(basename "$link") ($DEST)"; } ;;
    esac
  done
  for skill in "$REPO"/skills/*/; do
    skill="${skill%/}"
    name="$(basename "$skill")"
    target="$DEST/$name"
    if [ -e "$target" ] && [ ! -L "$target" ]; then
      echo "skipped $name: $target exists and is not a link" >&2
      continue
    fi
    ln -sfn "$skill" "$target"
    echo "linked $name ($DEST)"
  done
done
