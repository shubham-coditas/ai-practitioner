---
name: interview-portal-sdd
description: Use for ANY change to the Interview Portal that touches behaviour - new feature, bug fix, refactor with behaviour impact, new endpoint, new screen, or starting a module task. Enforces spec-driven development - find the module spec, change the spec first, then plan, tasks, tests, code, and tick tasks. Triggers - implement task T-xxx, build module, add endpoint, fix bug, change a rule, "start module N", review a PR against its spec.
---

# Interview Portal: Spec-Driven Development

Specs are the source of truth. Code is built from them. Rules are in `CONSTITUTION.md`; shared conventions in `SPEC-CONVENTIONS.md`.

## Steps (do them in order, stop at each gate)
1. **Locate.** Find the module in `modules/<nn>-<name>/`. Read `spec.md`, `plan.md`, `tasks.md`, `test-cases.md`. Pick the task ID(s) (`T-XXX-nn`) and test IDs (`XXX-nnn`) in scope. If none fits, the work is new: go to step 2.
2. **Specify.** If behaviour is new, changed or unclear, edit `spec.md` (sections 1 to 11). Describe what and why, not how. Record unknowns as open questions. **Gate: show the spec diff and wait for approval.**
3. **Plan.** If the approach is non-obvious, update `plan.md` (data model, services, endpoints, libraries, test strategy). New library (including Playwright, Vitest plugins): run `interview-portal-library-vetting`.
4. **Test design.** Update `test-cases.md`: every acceptance criterion gets a test ID, a level and a status. Levels: **U** unit, **I** integration/API, **E** Playwright end-to-end. Rule: business rules = U; endpoints, permissions, DB constraints = I; user-visible journeys of the module's main flows = E. Include negative paths.
5. **Tasks.** `tasks.md`: checkbox tasks with size (S/M/L), dependencies and the test IDs each proves. Separate tasks for backend, frontend, unit tests, integration tests and the E2E script. Split anything larger than L. **Gate: user approves spec, test cases and tasks before code starts.**
6. **Write tests first (red).**
   - Unit: backend `backend/tests/` or `backend/apps/<module>/tests/` with pytest; frontend Vitest + Testing Library beside the component. Name tests with the ID (`test_AUTH_045_...`).
   - Integration: pytest + DRF client against real PostgreSQL; cover permission, org-scoping, validation and error-envelope cases.
   - E2E: Playwright script in `e2e/<module>/<id>.spec.ts` (or `frontend/e2e/`), one file per journey, titled with the test IDs. Use role/label locators, no CSS selectors or fixed sleeps; seed data via API/fixtures; one test = one independent journey. Run against a local stack with seeded test org.
   Run them and confirm they fail for the right reason.
7. **Implement (green).** Backend in `backend/apps/<module>/` (rules in services, views thin). Frontend in `frontend/src/`, following `interview-portal-design-system`. Make the tests pass one task at a time, then refactor with tests green. No behaviour beyond the spec.
8. **Verify.** Run, and show output for: backend `pytest` + `ruff check`; frontend `npm test` + `npm run lint` + `npm run typecheck`; Playwright suite for the module (`npx playwright test e2e/<module>`). Map every acceptance criterion to a passing test ID. Use `superpowers:verification-before-completion`. Also exercise the feature once manually in the browser.
9. **Review.** Spec review is done at the gate in step 2; now request code review against the spec (`superpowers:requesting-code-review`).
10. **Close.** Tick task boxes in `modules/<nn>/tasks.md` (and master `tasks.md` if cross-cutting); set statuses in `test-cases.md`; confirm spec still matches the code. PR lists module, task IDs, test IDs, spec changes and test output.

## Rules of thumb
- Code and spec disagree: the spec wins; fix the spec first if the code is right.
- Spec silent: ask, do not invent. Log it as an open question.
- Reverse-engineering: when touching code that has no spec, write a short spec of current behaviour first and get it reviewed.
- Never edit `req.md`. Edit `REQUIREMENTS.md` only with approval.
- New module or feature folder: copy `modules/_TEMPLATE/`.

## Quick checklist for a PR
- [ ] Spec/test-cases updated in this PR
- [ ] Task IDs and test IDs referenced
- [ ] Unit, integration and Playwright tests named with test IDs, all green (output attached)
- [ ] Lint clean
- [ ] Tasks ticked
