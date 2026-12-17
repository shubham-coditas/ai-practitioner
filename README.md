# AI-Practioner monorepo
```
AI-Practioner/
├── CLAUDE.md                shared rules (open Claude Code here)
├── .claude/                 SHARED setup for every project
│   ├── settings.json        permissions
│   ├── skills/sdd-*         20 skills: intake (entry), code-standards, requirements, workflow, plan, test-design, test-data, tdd, playwright,
│   │                        nfr-testing, design-system, library-vetting, security-privacy, spec-change,
│   │                        debug, review, git, deploy, verify-ship, demo-uat
│   ├── commands/            /start /gather /spec /testcases /red /green /verify /ship /design
│   └── agents/              requirements-analyst, spec-reviewer, test-designer, e2e-writer, code-reviewer
├── CONSTITUTION.md, SPEC-CONVENTIONS.md, DEFINITION-OF-READY.md, SECURITY.md, CODE-STANDARDS.md, CONTRIBUTING.md, .gitmessage, .editorconfig   COMMON to all projects
├── _templates/              project/ (scaffold), module/ (spec, design, plan, tests, tasks), docs/ (ADR, release, status, UAT), ci/
├── .claude/hooks/           spec-gate, secret-scan, auto-lint, prompt reminder (ENABLED in settings.json)
├── .github/                 PR + issue templates; CONTRIBUTING.md and .gitmessage at root
├── food-discovery/          project (setup only)
└── interview-portal/        project (has its own extra skills)
```
Commands take the project folder first: `/spec food-discovery 01-search`.
