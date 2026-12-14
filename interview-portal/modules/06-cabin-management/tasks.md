# 06 Cabin Management: Tasks
Plan: [plan.md](plan.md) · Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md).

## Database
- [ ] T-CAB-01 (M) Migrations: enable btree_gist; cabins, cabin_blocks, cabin_bookings with exclusion constraint, indexes; reassignment tasks table
## Master data and booking
- [ ] T-CAB-02 (M) Cabins API: CRUD, status change with reason, deactivate guard — tests CAB-001..007
- [ ] T-CAB-03 (M) Availability query (free windows by capacity/equipment/date range) — tests CAB-051
- [ ] T-CAB-04 (L) `CabinService.book/release` (transactional, idempotent), constraint-violation mapping, buffer from settings — tests CAB-010..018, 040..044
- [ ] T-CAB-05 (M) Auto-assignment strategy with deterministic ordering and alternatives hint on failure — tests CAB-010/017
- [ ] T-CAB-06 (M) Booking API: request/confirm/reassign/release; optional approval step — tests CAB-011, 019, 020
- [ ] T-CAB-07 (M) Blocks API with conflict listing and reassignment tasks; Scheduler dashboard feed — tests CAB-030..033
## Live board
- [ ] T-CAB-08 (M) Board endpoint (free/occupied/overrunning/upcoming/blocked) — tests CAB-045
- [ ] T-CAB-09 (M) Overrun detector job, at-risk flagging, `cabin.overrun` event, auto-extend where free — tests CAB-046/047
- [ ] T-CAB-10 (M) SSE stream via Redis pub/sub with resync on reconnect — tests CAB-048
## Frontend
- [ ] T-CAB-11 (M) Cabins list/editor and block dialog with conflicts table
- [ ] T-CAB-12 (L) Booking calendar (day/week, colour by status, drag to reassign) — tests CAB-050
- [ ] T-CAB-13 (M) Live board (tiles, floor filter, text/icon states) — tests CAB-052
## Quality
- [ ] T-CAB-14 (M) Concurrency test: parallel bookings of one cabin/time (exactly one succeeds) — tests CAB-014
- [ ] T-CAB-15 (S) Audit and events for book/release/block/reassign — tests CAB-053
