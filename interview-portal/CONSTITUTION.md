# Interview Portal Constitution

Non-negotiable rules for this project. Specs say *what*; this file says *how we always build*. If code and a spec disagree, the spec wins until the spec is changed (see "Changing behaviour"). Feature-level conventions (API shape, errors, IDs, audit, events) live in [SPEC-CONVENTIONS.md](SPEC-CONVENTIONS.md) and apply on top of this file.

## 1. Spec-driven rule
1. No behaviour change without a spec change. Update `modules/<nn>/spec.md` (and `test-cases.md`) **first**, in the same PR as the code.
2. Every code PR links a module and at least one task ID (`T-AUTH-06`) or test ID (`AUTH-045`).
3. A task is done only when its listed test cases pass and its box in `tasks.md` is ticked in the same PR.
4. Anything not decided in the spec is an open question: write it in the spec's open-questions section and ask; do not guess in code.

## 2. Source of truth (read order)
`REQUIREMENTS.md` (why) → `SPEC-CONVENTIONS.md` → `modules/<nn>/spec.md` (what) → `modules/<nn>/plan.md` (how) → `modules/<nn>/tasks.md` (steps) → `modules/<nn>/test-cases.md` (proof). UI also needs `design-system/`. `req.md` is the original brief and is never edited.

## 3. Stack (as built)
- Backend: Python >= 3.12, Django 6.1, Django REST Framework, PostgreSQL (psycopg 3), PyJWT, gunicorn. Lint: ruff. Tests: pytest + pytest-django. Code in `backend/apps/<module>/`.
- Frontend: React 19, TypeScript, Vite, TanStack Query, react-hook-form + zod, react-router. Lint: eslint + prettier. Tests: Vitest + Testing Library. Code in `frontend/src/`.
- Any new library goes through the `interview-portal-library-vetting` skill and `design-system/LIBRARIES.md` before use.
- **Known drift:** root `plan.md` still describes NestJS/Node. The built stack above is Django/React. Fix `plan.md` before relying on it (tracked as a spec task, not a code task).

## 4. Code rules
- Every query is org-scoped (`org_id`). No cross-org reads, ever.
- Deny by default: every endpoint declares its required permission; ownership scoping as `scope: own`.
- Business rules live in service functions, not in views or serializers. Views validate, call a service, shape the response.
- Errors use the envelope in SPEC-CONVENTIONS.md; add new codes to the error-code registry in the spec first.
- State changes write an audit record in the same DB transaction. Events go through the outbox.
- Time is UTC `timestamptz` end to end; convert only at display.
- No secrets in the repo. Config via environment; `.env.example` stays current.
- Migrations are forward-only in shared environments and must be reversible locally.
- Ruff and eslint clean, no `noqa` or `eslint-disable` without a one-line reason.

## 5. Testing
Three levels, all mapped to IDs in `test-cases.md` (U unit, I integration/API, E Playwright end-to-end):
- **Unit (U):** business rules in services and pure functions; components with Testing Library (query by role/label). Fast, no network.
- **Integration (I):** pytest + DRF client on real PostgreSQL for anything touching transactions, locking, constraints, permissions or org-scoping. Check the error envelope.
- **End-to-end (E):** Playwright scripts in `e2e/<module>/`, one per main user journey of the module (and one per role where flows differ). Role/label locators, no fixed sleeps, API-seeded data, independent tests. Required before a module is marked done.
Rules:
- Test IDs are the acceptance contract. Each P0/P1 ID has an automated test with the ID in its name (e.g. `test_AUTH_045_...`, Playwright title `AUTH-100 login happy path`).
- Write the failing test first (red), then implement (green), then refactor.
- Bug fixes start with a failing regression test.
- Security-sensitive modules (01, 14) need negative-path tests (lockout, expiry, reuse, forbidden).
- Playwright is a new dependency: vet it via `interview-portal-library-vetting` before installing.

## 6. UI rules
Start from `design-system/layout.html`; use only tokens and components from `design-system/` (see the `interview-portal-design-system` skill). WCAG 2.2 AA is required, not optional.

## 7. Changing behaviour (the loop)
Spec change → review the spec → plan → test cases (U/I/E) → tasks → write tests (red) → implement (green) → verify (unit, integration, Playwright) → code review → tick tasks. Spec review happens before code review.

## 8. Definition of done
Spec current, unit + integration + Playwright tests green,  lint clean, audit/events present where the spec says, tasks ticked, PR links the module and task IDs.
