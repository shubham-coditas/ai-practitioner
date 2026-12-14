# 06 Cabin Management: Delivery Plan
Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md) · Tasks: [tasks.md](tasks.md) · Master plan: [../../plan.md](../../plan.md)
**Milestone:** M1 (weeks 5–7); live board completes in M3 · **Depends on:** 14, 13, outbox · **Blocks:** 04, 05, 08

## Approach
- **Correctness lives in the database:** `cabin_bookings` has a PostgreSQL exclusion constraint `EXCLUDE USING gist (cabin_id WITH =, tstzrange(start_at, end_at) WITH &&) WHERE (status IN ('requested','confirmed','in_use'))` (needs the `btree_gist` extension, written as a hand-made SQL migration). Application code treats a constraint violation as `CABIN_UNAVAILABLE`.
- **Service interface for other modules:** `CabinService.book(tx, {interviewId, window, capacity, equipment, preferredCabin})` is called inside the scheduling transaction; `release(tx, interviewId, reason)` is idempotent and called by cancel, reschedule, discard and completion handlers.
- **Auto-assignment** query: eligible cabins (status available, capacity, equipment, no block, no overlap) ordered by smallest sufficient capacity, then least minutes used that day, then same floor as the candidate's previous round. Deterministic ordering for testability.
- **Blocks:** blocking a range returns the conflicting bookings and creates reassignment tasks; none are dropped silently.
- **Overrun detection:** a scheduled job (every minute during drive hours) flags in-use bookings past end time, marks the next booking at risk, and emits `cabin.overrun`.
- **Live board:** a read endpoint plus an SSE channel fed by booking events through Redis pub/sub; the client resyncs after reconnect.
- Optional approval workflow (`cabin_approval_required`) is a status step, off by default.

## Frontend
Cabins list/editor, booking calendar (day and week), live board tiles using the design-system cabin states, block dialog with conflicts table.

## Data and migrations
`cabins`, `cabin_bookings` (exclusion constraint), `cabin_blocks`, reassignment tasks; enable `btree_gist`.

## Risks
| Risk | Mitigation |
|---|---|
| Race conditions on booking | DB constraint is the final arbiter; concurrency tests CAB-014 and SCH-006 |
| Board drifts from reality | Event-driven updates plus periodic resync; E2E test CAB-041 |
| Overrun noise | Alert only after +5 min, configurable |

## Definition of done
CAB P0/P1 cases automated; constraint proven by concurrent test; board latency under 5 s measured; audit entries for book/release/block.
