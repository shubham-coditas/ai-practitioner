---
name: export
description: Use when the user says "export" (or "export conversations", "export chats", "save my sessions"). Exports the CURRENT Claude Code conversation (only this session, not all of them) into the root `conversation/` folder as Markdown files named with date, time and title.
---
# Export conversations

Trigger: the user says **export** in any session.

## Do
- Scope: by default ONLY the current session (the conversation the user is in now). Other sessions are not exported unless asked.
1. Run from the repo root (the folder that contains `conversation/`):
   `python .claude/skills/export/export_conversations.py`
   Options: `--session <id>` (one specific session), `--all-sessions` (every session of this repo), `--all` (every folder on the machine), `--since YYYY-MM-DD`, `--project <text>`, `--out <dir>`.
2. Report the script's one-line summary (count and output path). Do not print conversation contents.

## Output
- Folder: `conversation/` at the repo root.
- File name: `YYYY-MM-DD_HH-MM_<title-slug>_<session8>.md` (local start time; title is the session's AI/custom title, else first prompt).
- Contents: title, date, session id, folder, then every user and Claude message in order. Tool calls are one-line summaries; system reminders are stripped.
- Re-running is safe: same session overwrites its file (renamed if the title changed). Nothing is deleted otherwise.

## Rules
- Source is read-only: `~/.claude/projects/*/*.jsonl`. Never modify it.
- Conversations may hold sensitive data. `conversation/` is tracked in git, so skim for secrets before pushing.
