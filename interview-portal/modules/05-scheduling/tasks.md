# 05 Scheduling: Tasks
Plan: [plan.md](plan.md) · Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md).

## Database and state machine
- [ ] T-SCH-01 (M) Migrations: interviews, interview_panel_members, interview_status_history, indexes
- [ ] T-SCH-02 (M) State machine in `packages/shared` (statuses, transitions, side exits, actor rules) with exhaustive unit tests — tests SCH-040..044
- [ ] T-SCH-03 (M) `InterviewStateService.transition` (compare-and-set on version, history, audit, outbox); no generic status endpoint — tests SCH-041..043
## Create and change
- [ ] T-SCH-04 (L) Create interview transaction: lock, conflict checks (panel, candidate, cabin), snapshot, cabin booking, discard job insert, QR token, audit, events — tests SCH-001..015
- [ ] T-SCH-05 (M) Rules: panel size/lead, active panelist, drive window and working hours, round order with Admin override — tests SCH-007..011
- [ ] T-SCH-06 (L) Reschedule (linked interview, release/re-queue, invites) and cancel — tests SCH-020..026, 051
- [ ] T-SCH-07 (M) Panel change, panel-unavailable handling (consumes deactivation events), recovery — tests SCH-027..029
- [ ] T-SCH-08 (S) Meeting link field, ICS endpoint, QR endpoint with candidate/scheduler access — tests SCH-050..054
- [ ] T-SCH-09 (M) Bulk scheduling (proposals, confirm, partial-success report) — tests SCH-063/064
## Read side
- [ ] T-SCH-10 (M) Interviews list/filter API, `/me/interviews`, detail with ownership scoping — tests SCH-060..062
- [ ] T-SCH-11 (S) Snapshot builder using module 02 round definition and module 13 settings — tests SCH-013
- [ ] T-SCH-12 (S) Audit and events (`interview.*`, `invite.sent`) — tests SCH-067
## Frontend
- [ ] T-SCH-13 (L) Interviews list and calendar (FullCalendar, day/week/agenda, filters)
- [ ] T-SCH-14 (L) Interview detail: header, timeline, panel, cabin/link, QR dialog, history, feedback status, actions
- [ ] T-SCH-15 (M) Schedule/reschedule dialog from slot finder or manual: panel picker with availability badges, cabin auto/manual, impact summary
- [ ] T-SCH-16 (M) My schedule (panel cards with resume link and actions) and My interview (candidate view with QR and add-to-calendar)
## Quality
- [ ] T-SCH-17 (M) Concurrency and atomicity tests (parallel creates, forced failure rollback) — tests SCH-006/012
- [ ] T-SCH-18 (S) Latency checks: create p95 < 800 ms; timezone display checks — tests SCH-065/066
- [ ] T-SCH-19 (M) E2E workflow A (availability → finder → schedule → invites) — links T-X-01
