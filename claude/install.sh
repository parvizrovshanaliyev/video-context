#!/bin/bash
# Claude Code skill-lərini ~/.claude/skills qovluğuna köçürür.
#   ./install.sh          quraşdır (fərqli köhnə nüsxə .backup/ qovluğunda saxlanır)
#   ./install.sh --check  yalnız fərqləri göstər
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
DEST="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}"
MODE="${1:-install}"
case "$MODE" in install|--check) ;; *) echo "İstifadə: ./install.sh [--check]" >&2; exit 2;; esac
STAMP="$(date +%Y%m%d-%H%M%S)"; changed=0
for name in video watch; do
  src="$ROOT/skills/$name"; dst="$DEST/$name"
  if [ -d "$dst" ] && diff -rq -x __pycache__ -x .DS_Store "$src" "$dst" >/dev/null; then echo "$name: eynidir"; continue; fi
  changed=1
  if [ "$MODE" = "--check" ]; then
    echo "$name: fərqlidir və ya qurulmayıb"; [ -d "$dst" ] && diff -rq -x __pycache__ -x .DS_Store "$src" "$dst" || true
    continue
  fi
  mkdir -p "$DEST"
  if [ -e "$dst" ]; then mkdir -p "$ROOT/.backup/$STAMP"; mv "$dst" "$ROOT/.backup/$STAMP/$name"; echo "$name: köhnə nüsxə .backup/$STAMP/$name"; fi
  cp -R "$src" "$dst"; echo "$name: quruldu"
done
[ "$MODE" != "--check" ] || exit $changed
