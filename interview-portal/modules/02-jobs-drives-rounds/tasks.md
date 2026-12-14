# 02 Jobs, Drives & Rounds: Tasks
Plan: [plan.md](plan.md) · Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md).

## Database
- [ ] T-JOB-01 (M) Migrations: jobs, round_templates, drives, drive_jobs, drive_cabins, drive_panel_pool with constraints — deps: T-PLAT-05
## Jobs and rounds
- [ ] T-JOB-02 (M) Jobs API: CRUD, clone, open/close/reopen, delete-guard (no candidates) — tests JOB-001..010
- [ ] T-JOB-03 (M) Rounds API: replace ordered list with validation (contiguous seq, duration grid, panel min/max, form id), in-use guard via scheduling service — tests RND-001..009
- [ ] T-JOB-04 (S) Shared `RoundDefinition` type and snapshot builder in `packages/shared` (consumed by module 05)
## Drives
- [ ] T-DRV-01 (M) Drives API: CRUD, assign jobs, cabins, panel pool, owner scope — tests DRV-001, 012
- [ ] T-DRV-02 (M) Drive lifecycle state machine and completeness check (lists all missing items) — tests DRV-003..006
- [ ] T-DRV-03 (S) Window validator (interview within drive dates) shared with scheduling — tests DRV-007
- [ ] T-DRV-04 (M) Drive overrides via settings scope `drive`; effective-value endpoint — tests DRV-008 (deps: T-SET-03)
- [ ] T-DRV-05 (M) Removal guards for cabins and panelists with future interviews — tests DRV-009/010
- [ ] T-DRV-06 (S) Drive summary endpoint (counts by status) — tests DRV-011
- [ ] T-DRV-07 (S) Events and audit: `job.opened|closed`, `drive.activated|closed` — tests JD-UI-004
## Frontend
- [ ] T-JOB-05 (M) Jobs list and editor with rounds tab (drag and keyboard reorder, total interview time) — tests JD-UI-001/002
- [ ] T-DRV-08 (L) Drives list, drive detail tabs (overview tiles, jobs, panel pool, cabins, overrides, activity)
## Quality
- [ ] T-JOB-06 (M) Integration tests for P0/P1 cases; list performance check — tests JD-UI-003
