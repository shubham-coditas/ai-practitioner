#!/usr/bin/env bash
# PreToolUse hook (Edit|Write): block app-code edits in a project that has no approved spec.
# Reads the tool call JSON on stdin. Exit 2 = block and show stderr to Claude.
input=$(cat)
path=$(printf '%s' "$input" | grep -o '"file_path"[[:space:]]*:[[:space:]]*"[^"]*"' | head -1 | sed 's/.*:[[:space:]]*"\(.*\)"/\1/' | tr '\\' '/')
case "$path" in
  */backend/*|*/frontend/src/*|*/frontend/app/*)
    project_dir=$(printf '%s' "$path" | sed -E 's#/(backend|frontend)/.*##')
    if ! grep -rqs "^Status:.*Approved" "$project_dir"/modules/*/spec.md 2>/dev/null; then
      echo "BLOCKED: no module spec with 'Status: Approved' in $project_dir/modules. Write and get the spec approved first (sdd-workflow)." >&2
      exit 2
    fi;;
esac
exit 0
