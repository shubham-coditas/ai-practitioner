# 02 Jobs, Drives & Rounds: Delivery Plan
Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md) · Tasks: [tasks.md](tasks.md) · Master plan: [../../plan.md](../../plan.md)
**Milestone:** M1 (weeks 5–7) · **Depends on:** 14, 13 (settings), 06 (cabins for drive assignment) · **Blocks:** 03, 04, 05

## Approach
- Straightforward CRUD with strict invariants. Two aggregates: `Job` (with ordered `RoundTemplate` children) and `Drive` (with assignments to jobs, cabins and panel pool).
- **Round replacement** is a single "replace ordered list" operation (`PUT /jobs/:id/rounds`) validated as a whole (contiguous sequence, ranges), and refuses to drop a round that has interviews (checked via a query exposed by module 05 so module 02 does not depend on its tables directly).
- **Snapshotting contract with module 05:** module 02 exposes `RoundDefinition` (name, mode, duration, panel min/max, form id, buffer override) and the effective settings resolver; scheduling copies these onto the interview. Template edits never touch existing interviews.
- **Drive lifecycle** is a small state machine (planned → active → closed) in `packages/shared`; activation runs a completeness check that returns every missing item at once.
- Drive overrides are stored as settings with `drive` scope (module 13), edited through the shared override component.
- Drive summary uses indexed counts, later served from the reporting read model (module 11) if needed.

## Frontend
Jobs list and editor (details, rounds tab with reorder including keyboard alternative), drives list, drive detail tabs (overview, jobs, candidates, panel pool, cabins, overrides, activity).

## Data and migrations
`jobs`, `round_templates`, `drives`, `drive_jobs`, `drive_cabins`, `drive_panel_pool`; unique `(org_id, code)`; `(job_id, seq)` unique.

## Risks
| Risk | Mitigation |
|---|---|
| Template edits break scheduled interviews | Snapshot contract and test RND-005/007 |
| Cross-module coupling (rounds in use) | Query via module 05 service interface, not table access |
| Drive window rules inconsistent with scheduling | Shared validator in `packages/shared` used by both |

## Definition of done
JOB/RND/DRV P0 and P1 cases automated; OpenAPI published; drive completeness check lists missing items; audit entries for open/close/activate.
