# Food Discovery
Spec-driven, test-driven web app. Shared Claude setup lives at the monorepo root; this folder holds only project-specific files.

```
food-discovery/
├── CLAUDE.md            project rules (points to root ../CLAUDE.md and ../.claude/)
├── CONSTITUTION.md      project-only: stack, commands, UI/UX, product rules
├── REQUIREMENTS.md      client, users, scope, assumptions, decisions
(common rules, spec conventions, templates, Definition of Ready live at the monorepo root)
├── modules/             specs: 00-foundation/, next modules (from ../_templates/module/)
├── design-system/       tokens, components, approved LIBRARIES.md
├── backend/             API (proposed: Django + DRF + PostgreSQL)
├── frontend/            UI (proposed: React + TS + Vite)
├── e2e/                 Playwright journeys
├── docs/                risks, environments, glossary, ADRs, status, UAT (instances)
└── .env.example
```
Run from the monorepo root: `/gather food-discovery <idea>`, `/spec food-discovery 01-search`, etc.
Status: setup only, no app code. Stack not yet confirmed.
