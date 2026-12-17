# Monorepo purpose overview

- Date: 2026-12-17 15:45 India Standard Time
- Session: a80932cf-98ca-423a-8b39-cfdbd10db09c
- Folder: c:\Users\Coditas-Admin\Desktop\Projects\AI-Practioner
- Messages: 36

---

## User (15:45)

I wanted to understand what is this monorepo does?

## Claude (15:45)

I'll look at the repo structure first.

## Claude (15:45)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner\" && ls && echo ---- && ls .claude _templates && echo ---- && for d in */; do [ -f \"$d/CLAUDE.md\" ] && echo \"== $d\" && head

## Claude (15:45)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner\" && head -40 README.md; echo ----; head -12 food-discovery/REQUIREMENTS.md; echo ----; ls interview-portal food-discovery; head

## Claude (15:45)

This monorepo is a **spec-driven, test-driven development workspace**, built to be driven by Claude Code. It holds a shared AI-agent process and the independent projects built with it. It isn't a single product.

## Shared tooling (the repo root)
- **[CLAUDE.md](CLAUDE.md)** sets the operating loop. Any problem statement first goes through the `sdd-intake` skill, which classifies it, finds the project, states the current phase, does only the next step and stops at an approval gate.
- **Workflow:** requirements → spec → test cases → tasks → failing tests (red) → code (green) → verify (unit, integration, Playwright) → review → PR. No code is written until the spec, test cases and tasks are approved.
- **[.claude/](.claude/)** holds the shared setup:
  - about 20 `sdd-*` skills
  - slash commands (`/start /gather /spec /testcases /red /green /verify /ship /design`)
  - sub-agents (requirements-analyst, spec-reviewer, test-designer, e2e-writer, code-reviewer)
  - hooks (spec-gate, secret-scan, auto-lint)
  - permissions
- **Common rule files:** [CONSTITUTION.md](CONSTITUTION.md), [CODE-STANDARDS.md](CODE-STANDARDS.md), [SPEC-CONVENTIONS.md](SPEC-CONVENTIONS.md), [SECURITY.md](SECURITY.md), [CONTRIBUTING.md](CONTRIBUTING.md) and [DEFINITION-OF-READY.md](DEFINITION-OF-READY.md).
- **[_templates/](_templates/)** holds scaffolds for a new project, a module (spec, plan, tests, tasks), docs (ADR, release notes, UAT) and CI.
- **Local-only rule:** everything runs locally, with no cloud accounts, hosted services or paid APIs unless you approve them.

## Projects
- **[interview-portal/](interview-portal/)** is an Interview Management Platform. It handles interview drives end to end:
  - matching panel and candidate availability
  - booking cabins
  - check-in and check-out
  - auto-discarding candidates who are more than 15 minutes late
  - collecting feedback
  - an AI interview summary
  - role-based access

  It is the more advanced project. It has requirements, per-module specs, a plan, tasks, backend and frontend folders, and its own extra skills.
- **[food-discovery/](food-discovery/)** is only set up so far. Its REQUIREMENTS.md is still a stub and its tech stack isn't confirmed. It has the project skeleton (`backend/`, `frontend/`, `e2e/`, `modules/`), and the product itself is still undefined.

[conversation/](conversation/) holds exported Claude Code sessions.

I only read the README, CLAUDE.md files and requirements headers. I didn't dig into the code or the module specs.

I can go deeper into the interview-portal modules or the SDD skills if you'd like.

## User (15:45)

Is it ready for any probme statement which I gavce and it will start chain one after another?

## Claude (15:46)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner/.claude\" && sed -n 1,60p skills/sdd-intake/SKILL.md; echo ----; cat settings.json | head -60; ls hooks commands"}

## Claude (15:46)

**Yes, it's ready for any problem statement. It chains the steps, but it deliberately stops for your approval between phases.** It won't run from problem to PR on its own.

## What happens when you give it a problem
1. **Hook and CLAUDE.md:** a reminder hook fires on every prompt, and [CLAUDE.md](../CLAUDE.md) sends everything through `sdd-intake`.
2. **Classify and locate:** `sdd-intake` sorts the request into one of these types and routes it to the matching skill:
   - new project
   - vague idea
   - feature
   - spec change
   - bug
   - review
   - deploy
   - demo
   - security question
   - pure question
3. **Scaffold:** if no project folder fits, it copies `_templates/project/` into a new one.
4. **One step, then stop:** it does only the next step and stops at the approval gate. The chain is:
   - requirements
   - spec
   - test cases and tasks
   - failing tests (red)
   - code (green)
   - verify
   - review
   - PR

   Each of these is also a slash command (`/gather`, `/spec`, `/testcases`, `/red`, `/green`, `/verify`, `/ship`).
5. **Enforcement:** the spec-gate, secret-scan and auto-lint hooks, plus the permissions in [settings.json](settings.json), block code before approval and protect secrets.

## Caveats
- **You'll approve at each gate.** If you want less stopping, you can say "proceed through all phases" for a given task. That would override the "stop at the gate" rule, so say so explicitly.
- **It asks before assuming.** It asks about the goal, scope, constraints and tech stack, even if a template suggests one. It does this in one round of up to 4 questions.
- **It pushes without asking.** `git add`, `commit` and `push` are pre-approved in the permissions. This contradicts the intake skill, which says to ask before pushing.
- **It asks before installing dependencies.** The permissions require approval for `npm install`, `pip install` and Playwright install.
- **Local-only limits it.** Anything needing cloud services, logins or paid APIs requires your approval. The cloud CLIs (az, aws, vercel and others) are denied.
- **Untested end to end.** `food-discovery` has no requirements yet, so I haven't seen the full chain run on a fresh problem. `interview-portal` is the one that has progressed through it.

If you want to try it, give it a problem statement, or use `/start <project> <problem>`.

## User (15:46)

Which model I should use at low to consume very very less and minimal tokens?

## Claude (15:46)

**Use Haiku 5.5 (`claude-haiku-5-5`).** It's the smallest and cheapest model in the current family. Switch with `/model` in Claude Code.

## How to keep tokens low
- **Model by phase:**
  - **Haiku:** quick questions, small edits, running tests, git steps, status checks.
  - **Sonnet 5.5:** writing specs, plans and test cases, and fixing bugs.
  - Avoid Opus and Fable except for hard design decisions. They cost the most.
- **Lower reasoning effort.** Set effort to low in `/model` or `/config` if it's offered. Extended thinking is a large part of token use.
- **Keep context small:**
  - Run `/clear` between unrelated tasks.
  - Run `/compact` when a session gets long.
  - Name the project and module in your prompt so it doesn't read the whole repo.
- **Trim what loads every turn:**
  - This repo loads a large CLAUDE.md and about 20 skills, and the connected MCP servers (Gmail, Jira, Drive and others) add tool definitions on top.
  - Disabling the MCP servers you don't need in `/mcp` saves tokens on every message.
- **Avoid fan-out:** don't use sub-agents or workflows for small tasks, because each one starts with fresh context.

## The trade-off
Haiku is fine for mechanical steps. Spec and test-case writing in this SDD flow need careful reasoning, and a weak spec causes rework that costs more tokens than it saved. A good default is Haiku for routine work and Sonnet for the spec and test phases.

I can't see your plan's exact pricing or limits, so check `/cost` or `/usage` to see what you're actually consuming.

## User (15:47)

export coversation and then push it also.

## Claude (15:47)

> _tool:_ `Skill` {"skill": "export"}

## User (15:47)

Base directory for this skill: c:\Users\Coditas-Admin\Desktop\Projects\AI-Practioner\.claude\skills\export

# Export conversations

Trigger: the user says **export** in any session.

## Do
- Scope: only sessions whose working folder is inside this monorepo; add `--all` for every project on the machine.
1. Run from the repo root (the folder that contains `conversation/`):
   `python .claude/skills/export/export_conversations.py`
   Optional filters: `--project <text>` (project folder name contains text), `--since YYYY-MM-DD`, `--out <dir>`.
2. Report the script's one-line summary (count and output path). Do not print conversation contents.

## Output
- Folder: `conversation/` at the repo root.
- File name: `YYYY-MM-DD_HH-MM_<title-slug>_<session8>.md` (local start time; title is the session's AI/custom title, else first prompt).
- Contents: title, date, session id, folder, then every user and Claude message in order. Tool calls are one-line summaries; system reminders are stripped.
- Re-running is safe: same session overwrites its file (renamed if the title changed). Nothing is deleted otherwise.

## Rules
- Source is read-only: `~/.claude/projects/*/*.jsonl`. Never modify it.
- Conversations may hold sensitive data. `conversation/` is tracked in git, so skim for secrets before pushing.

## Claude (15:47)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner\" && python .claude/skills/export/export_conversations.py && git status --short && git branch --show-current", "description": "R

## Claude (15:47)

The export wrote 9 files. Before pushing, I'll scan them for secrets, since `conversation/` is tracked in git.

## Claude (15:47)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner\" && grep -inE \"(api[_-]?key|secret|token|password|passwd|bearer |sk-[A-Za-z0-9]{8,}|ghp_[A-Za-z0-9]{10,}|AKIA[0-9A-Z]{12,}|---

## Claude (15:47)

The scan found a real-looking Postgres password (`admin123`) in one export. I'll check the exact lines before deciding what to do.

## Claude (15:47)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner\" && grep -noE \"(PGPASSWORD=[^ ;\\\"]+|postgres(ql)?://[^ \\\"']+)\" conversation/*.md | sort | uniq -c", "description": "Show

## Claude (15:47)

The only real credential is `PGPASSWORD=admin123` (2 occurrences). The DB URL uses a placeholder. I'll redact the real password in the exported copy only, then commit and push. The source transcripts are not touched.

## Claude (15:47)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner\" && sed -i 's/PGPASSWORD=admin123/PGPASSWORD=<REDACTED>/g' conversation/2026-12-08_15-43_interview-management-web-app_95799dcf.

## Claude (15:48)

I'll list the export files first, so I only delete the ones dated before today (2026-12-17).

## Claude (15:48)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner\" && ls conversation/", "description": "List exported conversation files"}

## Claude (15:48)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner\" && git rm -q conversation/2026-12-08_*.md conversation/2026-12-14_*.md conversation/2026-12-15_*.md && git add conversation/ &

## Claude (15:48)

I removed the exports from before today, so `conversation/` now holds only the three from 2026-12-17. The commit is pushed to `master` (`2d23d46`).

Earlier in this turn I also redacted the local Postgres password (`admin123`) in the 2026-12-08 export, which was committed in `20a924a`. The password is still in the raw session files under `~/.claude/projects/`. Those are outside the repo, so I left them alone.

## User (15:48)

update export skill to not to export all conversation,. only session I am in and aksing

## Claude (15:48)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner\" && cat .claude/skills/export/export_conversations.py; echo ----; ls -t ~/.claude/projects/*/*.jsonl 2>/dev/null | head -3", "d

## Claude (15:48)

The script exports every session in the repo by default. I'll change it to export only the current session, with `--all-sessions` for the old behaviour. First I'll read the file so I can edit it.

## Claude (15:48)

> _tool:_ `Read` {"file_path": "c:\\Users\\Coditas-Admin\\Desktop\\Projects\\AI-Practioner\\.claude\\skills\\export\\export_conversations.py", "limit": 5}

## Claude (15:48)

> _tool:_ `Edit` {"replace_all": false, "file_path": "c:\\Users\\Coditas-Admin\\Desktop\\Projects\\AI-Practioner\\.claude\\skills\\export\\export_conversations.py", "old_string": "Reads ~/.claude/projects/*/*.jsonl. R

## Claude (15:48)

> _tool:_ `Edit` {"replace_all": false, "file_path": "c:\\Users\\Coditas-Admin\\Desktop\\Projects\\AI-Practioner\\.claude\\skills\\export\\export_conversations.py", "old_string": "def main():\n    ap = argparse.Argume

## Claude (15:48)

The script uses `os` but doesn't import it yet, so I'll add the import, then update the skill doc and test it.

## Claude (15:48)

> _tool:_ `Edit` {"replace_all": false, "file_path": "c:\\Users\\Coditas-Admin\\Desktop\\Projects\\AI-Practioner\\.claude\\skills\\export\\export_conversations.py", "old_string": "import argparse, json, re, sys", "new

## Claude (15:48)

> _tool:_ `Edit` {"replace_all": false, "file_path": "c:\\Users\\Coditas-Admin\\Desktop\\Projects\\AI-Practioner\\.claude\\skills\\export\\SKILL.md", "old_string": "- Scope: only sessions whose working folder is insid

## Claude (15:48)

The skill's description still says "all its sessions", so I'll fix that too. Then I'll run the default export to check it writes only the current session.

## Claude (15:48)

> _tool:_ `Edit` {"replace_all": false, "file_path": "c:\\Users\\Coditas-Admin\\Desktop\\Projects\\AI-Practioner\\.claude\\skills\\export\\SKILL.md", "old_string": "Exports Claude Code conversations of this monorepo (

## Claude (15:48)

> _tool:_ `Bash` {"command": "cd \"c:/Users/Coditas-Admin/Desktop/Projects/AI-Practioner\" && python .claude/skills/export/export_conversations.py && ls conversation/", "description": "Run updated export for the curre
