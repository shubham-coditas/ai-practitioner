# NN Module Name: Tasks
Plan: [plan.md](plan.md) · Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md). Sizes: S <= 1 d, M 2-3 d, L 4-5 d.
Order per feature: tests (red) -> implement (green) -> verify.
## Backend
- [ ] T-XXX-01 (M) What; tests XXX-001..003 (deps: ...)
## Frontend
- [ ] T-XXX-02 (M) What; tests XXX-010
## Tests
- [ ] T-XXX-03 (S) Unit tests (pytest / Vitest) for spec section 5 rules
- [ ] T-XXX-04 (S) Integration tests: permissions, org-scoping, validation, error envelope
- [ ] T-XXX-05 (M) Playwright E2E for main journeys (e2e/NN-name/), per role
## Close
- [ ] T-XXX-06 (S) Verify all criteria map to green tests; tick tasks; spec matches code
