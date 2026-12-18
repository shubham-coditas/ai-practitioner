# Claude Setup Guide (generic)

How this monorepo is set up for spec-driven, test-driven work with Claude Code, what lives at root vs. project level, and how to reuse the setup for a new project.

Written for: engineers joining this monorepo, and anyone setting up a similar multi-project repo.

---

## 1. Principles

1. **One repo, many projects.** Open Claude Code at the monorepo root and name the project you are working on. Never mix code or specs across projects.
2. **Shared rules at root, project specifics in the project.** Root holds what is common (process, code standards, git, templates). A project holds only what differs (stack, requirements, modules, app code).
3. **Spec before code.** Flow: requirements > spec > test cases > tasks > failing tests (red) > code (green) > verify > review > PR.
4. **Ask, do not assume.** Undecided items become open questions. Technology choices are always confirmed by the user, even when a file suggests a stack.
5. **Local-only.** No cloud accounts, hosted services, or paid/key-requiring APIs without explicit approval.

---

## 2. Root level (shared by every project)

### 2.1 Entry point: `CLAUDE.md`
The root `CLAUDE.md` is loaded for every session opened at the root. It defines:
- The operating loop: any problem statement runs the `sdd-intake` skill first (classify, locate project, state phase, do only the next step, stop at the approval gate).
- Local-only rule, ask-don't-assume rule, and the shared spec-driven/test-driven flow.
- Where things live and the read order before working in a project.
- Git rules: commit at each phase checkpoint, push the current branch, never force-push, never merge, never rewrite history.

### 2.2 Common documents (root)
| File | Purpose |
|---|---|
| `CONSTITUTION.md` | Non-negotiable engineering rules common to all projects (local-only, spec-driven, code rules, read order). Projects may only tighten these. |
| `CODE-STANDARDS.md` | Code rules: no hard-coded values or secrets, one validated config module, named constants, `.env.example` per new key, layered architecture, strict types, typed errors, safe logging, timeouts on external calls. |
| `SPEC-CONVENTIONS.md` | How specs are written, including the error envelope and ID conventions. |
| `DEFINITION-OF-READY.md` | Checklist a module must meet before work starts. |
| `CONTRIBUTING.md` | Branch, commit, PR, tag and commit-checkpoint conventions. |
| `SECURITY.md` | Security reporting and baseline rules. |
| `.gitmessage` | Commit message template (activate once, see section 6). |
| `.editorconfig` | UTF-8, LF, final newline, 2-space indent (4 for Python, tabs for Makefile). |
| `.gitignore` | Generic hygiene only: secrets (`.env`, `.env.*`, but not `.env.example`), OS/editor junk, `node_modules/`, `.venv/`, `__pycache__/`, `dist/`, `build/`. |
| `README.md` | Map of the monorepo for humans. |

### 2.3 Shared Claude tooling: `.claude/`
```
.claude/
├── settings.json        permissions (allow / ask / deny) and hooks
├── skills/sdd-*/        20 workflow skills (see 2.4)
├── skills/export/       /export: saves the current session to conversation/
├── commands/            slash commands (see 2.5)
├── agents/              sub-agents (see 2.6)
└── hooks/               shell hooks wired in settings.json (see 2.7)
```

#### Permissions (`.claude/settings.json`)
- **allow** (no prompt): read-only git (`status`, `diff`, `log`, `branch`), test and lint runners (`pytest`, `ruff`, `npm test`, `npm run lint`, `npm run typecheck`, `npx tsc`, `npx playwright test`), and `git add`, `git commit`, `git push`.
- **ask** (prompt every time): `git checkout`, `npm install`/`npm i`, `pip install`, `npx playwright install`. Dependencies go through `sdd-library-vetting` first.
- **deny**: force push, hard reset, `rm -rf`, reading `.env` files, and cloud/hosting CLIs (`az`, `azd`, `aws`, `gcloud`, `docker login`, `heroku`, `vercel`, `netlify`, `terraform`, `kubectl`). This enforces the local-only rule.

### 2.4 Skills (`.claude/skills/sdd-*`)
Skills are instructions Claude loads for a task. Each one owns one phase or concern.

| Skill | Use it for |
|---|---|
| `sdd-intake` | **Entry point** for any request. Classifies it and routes to the right skill. |
| `sdd-requirements` | Vague idea or new project: interview, surface gaps, write `REQUIREMENTS.md` and module map. |
| `sdd-workflow` | Orchestrates the whole lifecycle for a feature, with approval gates. |
| `sdd-spec-change` | Requirement changed after approval: impact analysis, spec diff, re-approval. |
| `sdd-plan` | Write `plan.md` (architecture, data model, API, integrations, risks). |
| `sdd-test-design` | Map each acceptance criterion to test IDs in `test-cases.md`. |
| `sdd-test-data` | Fixtures, factories, seed scripts, demo data. |
| `sdd-tdd` | Red-green-refactor for backend and frontend tasks. |
| `sdd-playwright` | End-to-end journeys (structure, locators, seeding, negative paths). |
| `sdd-nfr-testing` | Accessibility, performance, visual regression, cross-browser. |
| `sdd-design-system` | UI work: tokens, components, states, accessibility, responsive rules. |
| `sdd-code-standards` | Applied to every code write, review or refactor. |
| `sdd-library-vetting` | Checks necessity, licence, maintenance, size and security before adding a dependency. |
| `sdd-security-privacy` | Threat model, auth, input validation, secrets, personal data, consent. |
| `sdd-debug` | Bugs: reproduce with a failing test first, root cause, minimal fix, hotfix path. |
| `sdd-review` | Review a diff against spec, tests and constitution. |
| `sdd-git` | Branches, commit messages, PR size, merge and tag rules. |
| `sdd-verify-ship` | Run all checks, map ACs to green tests, close tasks, prepare the PR. |
| `sdd-deploy` | CI/CD, environments, config, migrations, release, rollback (local-only scope). |
| `sdd-demo-uat` | Demos, UAT, sign-off, handover, status reports, runbooks. |

### 2.5 Commands (`.claude/commands/`)
Commands are shortcuts for phases. Each takes the project folder first, for example `/spec food-discovery 01-search`.

| Command | Phase | What it does |
|---|---|---|
| `/start` | any | Runs `sdd-intake` on a problem statement. |
| `/gather` | 1 | Requirements interview (`sdd-requirements`). |
| `/spec` | 2 | Write `spec.md`, then stop for approval (Gate A). |
| `/testcases` | 3 | Write `test-cases.md` and `tasks.md`, then stop for approval (Gate B). No code. |
| `/red` | 4 | Write failing tests only; show they fail for the right reason. |
| `/green` | 5 | Minimal code to pass tests; lint clean; show output. |
| `/verify` | 6 | Unit, integration, Playwright, lint, typecheck; AC-to-test table. |
| `/ship` | 7 | Commit on a branch, ask before pushing, open PR from the template. |
| `/design` | UI | Design system or screen work (`sdd-design-system`). |

### 2.6 Sub-agents (`.claude/agents/`)
| Agent | Tools | Role |
|---|---|---|
| `requirements-analyst` | Read, Grep, Glob, Write, Edit | Interviews and structures requirements; finds gaps and contradictions. |
| `spec-reviewer` | Read, Grep, Glob (read-only) | Checks `spec.md` for testability, ambiguity, edge cases, constitution conflicts. |
| `test-designer` | Read, Grep, Glob, Write, Edit | Turns an approved spec into `test-cases.md` with AC coverage. |
| `e2e-writer` | Read, Grep, Glob, Write, Edit, Bash | Writes and debugs Playwright journeys. |
| `code-reviewer` | Read, Grep, Glob, Bash (read-only in intent) | Reviews a diff against spec, tests and constitution. |

### 2.7 Hooks (`.claude/hooks/`, wired in `settings.json`)
| Hook | Event | Behaviour |
|---|---|---|
| Prompt reminder | `UserPromptSubmit` | Prints a reminder to start with `sdd-intake` and not code before approval. |
| `spec-gate.sh` | `PreToolUse` on Edit/Write | **Blocks** edits under `<project>/backend/` or `<project>/frontend/src/` until some `modules/*/spec.md` in that project has `Status: Approved`. Project-level, not module-level. |
| `secret-scan.sh` | `PreToolUse` on Edit/Write | **Blocks** writes containing obvious secrets and any write to `.env` files. Regex-based, not a replacement for a real scanner. |
| `run-checks.sh` | `PostToolUse` on Edit/Write | Lints the edited file (ruff for Python, eslint for TS). Never blocks. |

Hooks are shell scripts. They need `bash` and `grep` on the PATH (Git Bash on Windows works). Remove the `hooks` block in `settings.json` to disable them.

---

## 3. Project level (one folder per project)

A project folder holds only what differs per project. Use `_templates/project/` to start a new one.

```
<project>/
├── CLAUDE.md             project rules; points to root rules and skills
├── CONSTITUTION.md       stack, commands, folder layout, UI/UX, product rules
├── README.md
├── REQUIREMENTS.md       why we build it; approved requirements
├── ROADMAP.md            modules, status, kept current at each commit checkpoint
├── .env.example          every config key, no real values (real .env is git-ignored)
├── backend/              app code (only after the spec is approved)
├── frontend/             app code (only after the spec is approved)
├── design-system/        DESIGN-SYSTEM.md, LIBRARIES.md, tokens, components
├── e2e/                  Playwright journeys
├── docs/                 risk-register.md, environments.md, glossary.md, adr/
└── modules/
    ├── README.md
    └── <nn>-<name>/      one folder per module
        ├── spec.md       what (has "Status: Approved" when signed off)
        ├── design.md     UI/UX design for the module
        ├── plan.md       how: architecture, data model, API, risks
        ├── test-cases.md AC-to-test mapping with IDs
        ├── tasks.md      ordered steps with IDs and checkboxes
        └── README.md
```

### 3.1 Project `CLAUDE.md`
Keep it short. It says the shared rules come from `../CLAUDE.md` and `../.claude/`, lists the read-before-work order, and records project specifics: stack status, code locations, and any licence or rate-limit rules for third-party data.

### 3.2 Project `CONSTITUTION.md`
Stack, commands to run and test, folder layout, UI/UX rules, and product rules. It may only tighten the root constitution, never relax it.

### 3.3 Module folders
Each module goes through the same gates: `spec.md` > `plan.md` > `test-cases.md` > `tasks.md` > red tests > green code > verify > PR. Module IDs use `<nn>-<name>` (for example `00-foundation`, `01-customer-subscription`).

### 3.4 Project-specific skills
A project may keep extra skills in `<project>/.claude/skills/`. `interview-portal` does (design system, library vetting, SDD). Project skills add to the shared ones and do not replace them.

---

## 4. Current state of this monorepo

| Project | Status |
|---|---|
| `food-discovery/` | Requirements approved; modules 00 to 08 scaffolded. Module `00-foundation` has spec, design, plan, test cases, tasks, and library vetting done. Stack is marked as not yet confirmed in its `CLAUDE.md`; confirm it before planning or scaffolding code. `docs/adr/0001-stack.md` exists. |
| `interview-portal/` | Older project with its own `.claude/skills/`, modules 01 to 12, and a backend and frontend already in the repo. It predates the shared setup, so check it still matches root rules before reusing its patterns. |

### 4.1 Known inconsistencies to fix
- **Default branch name.** `CONTRIBUTING.md` says "never commit to `master`", but `sdd-git`, the CI template and `.claude/settings.json` refer to `main`. The repo's default branch is `master`. Pick one and update all of them.
- **Hooks README** describes a "auto-lint" hook. The hook is actually `run-checks.sh`, and it only lints.
- **Hooks and Windows.** Hooks are bash scripts. Confirm the team's machines can run them.
- **CI template** is a template only (`_templates/ci/ci.yml`). It is not active yet. Nothing under `.github/workflows/` exists.
- **Stack confirmation** for `food-discovery` is still pending per its `CLAUDE.md`.

---

## 5. How to start a new project

1. Create the folder `<project>/` at root. Copy `_templates/project/` into it.
2. Fill `REQUIREMENTS.md` and `CONSTITUTION.md` through `/gather` (`sdd-requirements`). Confirm the stack with the user; do not pick it silently.
3. Create `ROADMAP.md` and the module map in `modules/`.
4. For each module, in order: `/spec` (approve Gate A), `/testcases` (approve Gate B), `/red`, `/green`, `/verify`, `/ship`.
5. Commit at each phase checkpoint (see section 6). Push the branch when asked.
6. Update `.env.example` for every new config key. Never commit real `.env` files.
7. Before adding any dependency, run `sdd-library-vetting`.

---

## 6. Git setup (one time per clone)

```bash
git config commit.template .gitmessage
```

**Branches:** `<project>/<type>/<id>-<slug>`, for example `food-discovery/feat/T-SRC-03-search-api`. Types: `feat`, `fix`, `test`, `docs`, `refactor`, `chore`, `hotfix`.

**Commits:** Conventional style with project, module and task IDs:
`type(project/module): summary [T-XXX-nn, XXX-nnn]`

**Commit checkpoints:** one commit per approved phase: scaffold, requirements, stack, roadmap/modules, spec and design, plan and tests and tasks, red tests, each green task, module close, spec changes. Full table in `.claude/skills/sdd-git/SKILL.md`.

**PRs:** one project and one module per PR, aim for under about 400 changed lines, use `.github/pull_request_template.md`. The owner merges (squash). Claude pushes the current branch only when asked, and never merges or force-pushes.

---

## 7. Reusing this setup for another repo

Copy these to the new repo's root:
- `CLAUDE.md`, `CONSTITUTION.md`, `CODE-STANDARDS.md`, `SPEC-CONVENTIONS.md`, `DEFINITION-OF-READY.md`, `CONTRIBUTING.md`, `SECURITY.md`, `.gitmessage`, `.editorconfig`, `.gitignore`
- `.claude/` (skills, commands, agents, hooks, settings)
- `_templates/`
- `.github/` (PR and issue templates)

Then:
1. Remove or rename the "monorepo" and "AI-Practioner" wording in those files.
2. Change the branch name to match the new repo's default branch.
3. Check the `deny` list in `settings.json` still matches your local-only rule.
4. Run `git config commit.template .gitmessage`.
5. Keep the `interview-portal`-style extra skills in the project, not at root.

---

## 8. Quick reference

| I want to... | Do this |
|---|---|
| Start any new request | Open Claude Code at root and describe it, or run `/start <request>` |
| Gather requirements | `/gather` |
| Write a module spec | `/spec <project> <module>` |
| Design test cases and tasks | `/testcases <project> <module>` |
| Write failing tests | `/red <project> <module>` |
| Implement | `/green <project> <module>` |
| Verify everything | `/verify <project> <module>` |
| Ship a module | `/ship <project> <module>` |
| Design a screen | `/design <project> <screen>` |
| Save this session's conversation | `/export` |
