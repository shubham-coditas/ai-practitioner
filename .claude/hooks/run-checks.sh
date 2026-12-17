#!/usr/bin/env bash
# PostToolUse hook (Edit|Write): fast lint on the touched file. Never blocks; prints problems.
input=$(cat)
path=$(printf '%s' "$input" | grep -o '"file_path"[[:space:]]*:[[:space:]]*"[^"]*"' | head -1 | sed 's/.*:[[:space:]]*"\(.*\)"/\1/' | tr '\\' '/')
case "$path" in
  *.py) command -v ruff >/dev/null && ruff check "$path" 2>&1 | tail -20;;
  *.ts|*.tsx) command -v npx >/dev/null && [ -f "$(dirname "$path")/../package.json" ] && npx --no-install eslint "$path" 2>&1 | tail -20;;
esac
exit 0
