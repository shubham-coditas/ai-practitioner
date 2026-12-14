# 04 Availability: Tasks
Plan: [plan.md](plan.md) · Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md).

## Interval library and data
- [ ] T-AV-01 (M) Pure interval library in `packages/shared` (union, subtract, intersect, grid snapping, rule expansion with timezone/DST) with unit and property tests — tests AV-005, 007, 032
- [ ] T-AV-02 (M) Migrations: panel_availability_rules, availability_exceptions, candidate_availability_requests, candidate_availability, slot_holds
## Panel
- [ ] T-AV-03 (M) Panel availability API (rules replace, exceptions/leave, computed free windows, own scope) — tests AV-001..009
## Candidate
- [ ] T-AV-04 (M) Availability request API: create (hashed token, TTL, mode), list, remind, cancel; email via module 12 — tests AV-020, 029, 030
- [ ] T-AV-05 (M) Public candidate endpoints (token scope): get offered slots/limits, submit/update with validation (future, ≤14 days, ≥ duration, ≤20 windows) — tests AV-021..027, 031
- [ ] T-AV-06 (S) Reminder and expiry jobs, Scheduler notifications — tests AV-028/029
## Slot finder
- [ ] T-AV-07 (L) Slot finder service: candidate windows, panel pools (skills, mode, size), cabin set-query, working hours and drive dates — tests AV-040..048
- [ ] T-AV-08 (M) Ranking and reasons-for-empty-result; deterministic tie-break — tests AV-046/047
- [ ] T-AV-09 (M) Holds: create/release/expire, finder exclusion, conversion hook for scheduling — tests AV-060..064
- [ ] T-AV-10 (M) Benchmark dataset and performance tuning (30 panelists, 14 days, 5 cabins) — tests AV-049
## Frontend
- [ ] T-AV-11 (L) My availability: weekly grid painter, exceptions/leave, two-week preview with interviews overlaid
- [ ] T-AV-12 (L) Public candidate availability page (offered slots with preference or free windows, timezone selector, confirmation), 360 px layout — tests AV-033
- [ ] T-AV-13 (M) Requests tracker (status chips, remind/cancel/resend)
- [ ] T-AV-14 (M) Slot finder UI with ranked cards, empty-state reasons, hold-and-schedule handoff to module 05
## Quality
- [ ] T-AV-15 (M) Property-based test: no returned slot double-books panel, candidate or cabin — tests AV-041
- [ ] T-AV-16 (S) Audit and events (`availability.*`, `slot.*`)
