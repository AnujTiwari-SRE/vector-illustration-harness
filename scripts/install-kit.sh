#!/usr/bin/env bash
# Install the harness skills into Muse custom-skills (idempotent).
set -euo pipefail
SRC="$(cd "$(dirname "$0")/.." && pwd)"
DEST="${MUSE_SKILLS_DIR:-$HOME/workspace/custom-skills}"
mkdir -p "$DEST"
for skill in "$SRC"/skills/*/; do
  name="$(basename "$skill")"
  rm -rf "$DEST/$name"
  cp -r "$skill" "$DEST/$name"
  echo "installed $name"
done
echo "Done. Skills live in $DEST"
