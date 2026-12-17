# Hooks (ENABLED in settings.json)
Wired in `.claude/settings.json`: UserPromptSubmit reminder, spec-gate (PreToolUse), run-checks (PostToolUse). Remove the "hooks" block there to disable. Original block for reference:
```json
"hooks": {
  "PreToolUse":  [{ "matcher": "Edit|Write", "hooks": [{ "type": "command", "command": "bash .claude/hooks/spec-gate.sh" }] }],
  "PostToolUse": [{ "matcher": "Edit|Write", "hooks": [{ "type": "command", "command": "bash .claude/hooks/run-checks.sh" }] }]
}
```
- `secret-scan.sh` blocks writes containing obvious secrets and any write to `.env` files (tested on 5 cases; regex based, not a replacement for gitleaks).
- `spec-gate.sh` blocks edits under `<project>/backend/` or `<project>/frontend/src/` until some `modules/*/spec.md` in that project says `Status: Approved`. Tested on a scratch project: blocks without an approved spec, allows with one, allows spec edits. Coarse: project-level, not module-level.
- `run-checks.sh` lints the edited file, never blocks.
- Hooks run on every edit and can slow or block work; remove the block to disable.
