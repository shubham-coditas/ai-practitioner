#!/usr/bin/env bash
# PreToolUse hook (Edit|Write): block writes that contain obvious secrets. Exit 2 = block.
# Placeholders like <KEY>, ${VAR}, your-key-here, example, changeme, xxxx are allowed. Not a replacement for gitleaks.
input=$(cat)
path=$(printf '%s' "$input" | grep -o '"file_path"[[:space:]]*:[[:space:]]*"[^"]*"' | head -1 | sed 's/.*:[[:space:]]*"\(.*\)"/\1/')
case "$path" in *.env.example|*.md|*secret-scan.sh|*CODE-STANDARDS*) exit 0;; esac
case "$path" in *.env|*/.env.*) echo "BLOCKED: do not write real values into env files via Claude; edit them yourself." >&2; exit 2;; esac
hit=$(printf '%s' "$input" | grep -E -o \
 -e 'AKIA[0-9A-Z]{16}' \
 -e '-----BEGIN [A-Z ]*PRIVATE KEY-----' \
 -e 'gh[pousr]_[A-Za-z0-9]{36,}' \
 -e 'sk-[A-Za-z0-9]{20,}' \
 -e 'AIza[0-9A-Za-z_-]{35}' \
 -e 'xox[baprs]-[A-Za-z0-9-]{10,}' \
 -e '(password|passwd|secret|api_?key|token)[A-Za-z_]*["'"'"']?[[:space:]]*[:=][[:space:]]*\\?["'"'"'][A-Za-z0-9/+_.=-]{12,}\\?["'"'"']' \
 | grep -v -i -E 'example|placeholder|changeme|your[-_]|xxxx|<[A-Za-z_]+>|\$\{' | head -1)
if [ -n "$hit" ]; then
  echo "BLOCKED: possible hard-coded secret detected. Use the config module and environment variables (see CODE-STANDARDS.md section 1)." >&2
  exit 2
fi
exit 0
