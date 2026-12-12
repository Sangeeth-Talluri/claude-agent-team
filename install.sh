#!/usr/bin/env bash
# Install the Claude Agent Team kit into a target repo. Never overwrites.
set -euo pipefail
KIT="general-agent-control-plane"
if [ "${1:-}" = "--sre" ]; then KIT="sre-agent-control-plane"; shift; fi
TARGET="${1:?usage: ./install.sh [--sre] /path/to/your/repo}"
SRC="$(cd "$(dirname "$0")" && pwd)"
[ -d "$TARGET" ] || { echo "target not found: $TARGET" >&2; exit 1; }
copied=0; skipped=0
copy_tree() {
  local from="$1" to="$2"
  while IFS= read -r -d '' f; do
    local rel="${f#"$from"/}"; local dest="$to/$rel"
    if [ -e "$dest" ]; then echo "skip (exists): $rel"; skipped=$((skipped+1));
    else mkdir -p "$(dirname "$dest")"; cp "$f" "$dest"; copied=$((copied+1)); fi
  done < <(find "$from" -type f -print0)
}
copy_tree "$SRC/$KIT" "$TARGET"
copy_tree "$SRC/team" "$TARGET/team"
chmod +x "$TARGET/.claude/hooks/"*.sh 2>/dev/null || true
echo "installed $KIT + team/ into $TARGET ($copied copied, $skipped skipped)"
echo "next: fill TODO(owner) items, then see docs/QUICKSTART.md"
