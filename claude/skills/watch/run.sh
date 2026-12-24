#!/bin/bash
# Lokal başladıcı: Python 3.12 (uv) + açar Keychain-dən, yalnız bu proses üçün.
# İstifadə: run.sh watch.py ... | run.sh setup.py --json
set -eu
DIR="$(cd "$(dirname "$0")" && pwd)"
case "${1:-}" in watch.py|setup.py) ;; *) echo "watch.py və ya setup.py göstərin" >&2; exit 2;; esac
PY="$("$HOME/.local/bin/uv" python find 3.12)"
KEY="$(security find-generic-password -a "$USER" -s gemini-api-key -w 2>/dev/null || true)"
[ "${#KEY}" -ge 30 ] && export GEMINI_API_KEY="$KEY"
SCRIPT="$1"; shift
exec "$PY" "$DIR/scripts/$SCRIPT" "$@"
