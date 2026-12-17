# Interview Portal: agent instructions

This project is **spec-driven**. Specs are the source of truth, not the code.

## Before any work
1. Read [CONSTITUTION.md](CONSTITUTION.md) and [SPEC-CONVENTIONS.md](SPEC-CONVENTIONS.md).
2. Identify the module (`modules/<nn>-<name>/`) and read its `spec.md`, `plan.md`, `tasks.md`, `test-cases.md`.
3. Use the `interview-portal-sdd` skill for the workflow (specify, plan, tasks, implement, verify, keep spec current).
4. UI work also uses `interview-portal-design-system`; new libraries use `interview-portal-library-vetting`.

## Rules
- Do not write or change code until the relevant spec section and task exist. If the spec is silent or wrong, propose a spec edit and wait for approval.
- Reference task IDs (`T-XXX-nn`) and test IDs (`XXX-nnn`) in commits, PRs and test names.
- Update `spec.md` / `test-cases.md` / `tasks.md` in the same change as the code.
- Do not edit `req.md`. `REQUIREMENTS.md` changes only with user approval.
- Stack as built: Django/DRF backend in `backend/`, React/Vite frontend in `frontend/`. Root `plan.md` mentions NestJS; it is stale, so trust the Constitution.
