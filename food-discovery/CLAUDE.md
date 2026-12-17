# Food Discovery: project instructions
Shared rules and the `sdd-*` skills/commands come from the monorepo root (`../CLAUDE.md`, `../.claude/`). This file adds only what is specific here. Claude acts as a forward deployed engineer on this project.

## Before any work
1. Read the common `../CONSTITUTION.md` and `../SPEC-CONVENTIONS.md`, then this project's [CONSTITUTION.md](CONSTITUTION.md) and [REQUIREMENTS.md](REQUIREMENTS.md).
2. Read `ROADMAP.md`, then the module's `spec.md`, `design.md`, `plan.md`, `test-cases.md`, `tasks.md` in `modules/<nn>-<name>/`.
3. Use the matching `sdd-*` skill for the phase.

## Project specifics
- Stack: CONSTITUTION section 1 is NOT confirmed; ask the user (sdd-requirements step 8) before planning or scaffolding.
- Code: `backend/`, `frontend/`, `e2e/` inside this folder.
- Third-party data (maps, places, menus): record licence, rate limit and fallback in each module plan.
