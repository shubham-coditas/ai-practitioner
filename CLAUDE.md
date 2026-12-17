# AI-Practioner monorepo: shared agent rules

Several independent projects live here (e.g. `food-discovery/`, `interview-portal/`). Open Claude Code at THIS root and name the project you work on. Never mix code or specs across projects.

## Operating loop: any problem statement
When the user gives a problem, idea, bug or request, do NOT start coding or answer ad hoc. Run the `sdd-intake` skill: classify it, locate the project (or scaffold one from `_templates/project/`), state the current phase, do only the next step, and stop at the approval gate. Slash commands (`/start`, `/gather`, `/spec` ...) are shortcuts, not requirements.

## Local-only
Everything runs locally: local database, local setup, no cloud accounts, no logins, no Azure/AWS/GCP or hosted services, no paid or key-requiring APIs without explicit approval. See `CONSTITUTION.md` section 0.

## Ask, do not assume
If the problem statement leaves anything material unclear, ask (AskUserQuestion, recommendation first, max 4 questions per round). **Technology choices are always asked and confirmed by the user**, even when a project file suggests a stack. See `sdd-intake` 2b and `sdd-requirements` step 8.

## Shared way of working (spec-driven + test-driven)
Flow: requirements > spec > test cases > tasks > tests (red) > code (green) > verify (unit, integration, Playwright) > review > PR.
- No code before the spec, test cases and tasks are approved by the user.
- Tests first; bug fixes start with a failing test; spec wins over code.
- Spec silent: ask and log an open question. Do not invent.
- Git: commit at every phase checkpoint (see sdd-git) and push the current branch; add, commit and push are allowed; never force-push, never merge, never rewrite history. Never install a dependency or delete files without asking. Never hard-code values or secrets.

## Where things live
- `.claude/` shared tooling: skills `sdd-*`, commands `/start /gather /spec /testcases /red /green /verify /ship /design`, sub-agents, permissions. Generic, no project specifics.
- `_templates/project/` copy this to start a new project.
- Root common files: `CONSTITUTION.md`, `SPEC-CONVENTIONS.md`, `DEFINITION-OF-READY.md`, `SECURITY.md`, `CONTRIBUTING.md`, `.gitmessage`, `_templates/module/` (spec/plan/tests/tasks), `_templates/docs/` (ADR, release notes, status, UAT), `_templates/ci/`.
- `<project>/` ONLY what differs per project: `CLAUDE.md`, `ROADMAP.md`, `CONSTITUTION.md` (stack, commands, UI/UX, product rules), `REQUIREMENTS.md`, `modules/`, `design-system/`, app code, `e2e/`, `docs/` instances (risks, environments, glossary).
- `.github/` shared PR template.

## Before working in a project
Read the root `CONSTITUTION.md`, then `<project>/CLAUDE.md` and `<project>/CONSTITUTION.md`. A project's own rules and stack override these shared defaults. A project may keep its own extra skills in `<project>/.claude/skills/` (interview-portal does).

## Skills
sdd-intake (entry point), sdd-requirements, sdd-workflow, sdd-plan, sdd-test-design, sdd-test-data, sdd-tdd, sdd-playwright, sdd-nfr-testing, sdd-design-system, sdd-library-vetting, sdd-security-privacy, sdd-spec-change, sdd-debug, sdd-review, sdd-git, sdd-deploy, sdd-verify-ship, sdd-demo-uat.

## Git
Branches, commits and PRs follow `CONTRIBUTING.md` and `sdd-git`. Run once: `git config commit.template .gitmessage`.

## Code quality (no compromise)
Every code change follows `CODE-STANDARDS.md` via the `sdd-code-standards` skill: no hard-coded values or secrets, one validated config module, named constants, `.env.example` updated with each new key, layered architecture, strict types, typed errors, safe logging, timeouts on external calls. Enforced by hooks (`secret-scan`), `.editorconfig`, pre-commit and CI.
