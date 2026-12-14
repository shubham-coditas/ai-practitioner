# 05 Scheduling: Delivery Plan
Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md) · Tasks: [tasks.md](tasks.md) · Master plan: [../../plan.md](../../plan.md)
**Milestone:** M2 (weeks 8–11) · **Depends on:** 02, 03, 04, 06, 12, 13 · **Blocks:** 07, 08, 09

## Approach
- **One transaction creates an interview:** lock panel members, candidate and (through the cabin exclusion constraint) the cabin; re-check conflicts; insert interview, panel rows and status history; book the cabin; insert the `discard_jobs` row (module 08 service call) and enqueue the delayed job after commit; generate the QR token; write audit and outbox events. Any failure rolls the whole thing back, so there are never orphan bookings or jobs.
- **Locking strategy:** `SELECT ... FOR UPDATE` on the panel members' and candidate's rows ordered by id (avoids deadlocks), plus a conflict query over active interviews with buffers. Optimistic `version` on the interview for later edits.
- **State machine** lives in `packages/shared` (transition table, side exits, who may trigger each). All status changes go through `InterviewStateService.transition(tx, id, to, actor, reason)`, which does the compare-and-set on `version`, writes history and audit, and emits events. There is no generic status PATCH endpoint.
- **Snapshot:** round name, mode, duration, buffer, late threshold and feedback form version are copied onto the interview at creation.
- **Reschedule** creates a linked new interview and marks the old one `rescheduled` in the same transaction; cabin release, discard job cancel/re-queue and invite update (same ICS UID, SEQUENCE+1) follow from events.
- **Bulk scheduling:** runs the finder per application, produces proposals, Scheduler confirms a selection, creates interviews one by one with partial-success reporting.
- **QR:** HMAC-signed token (interview id, candidate id, version, expiry), only a hash stored; rendered client-side with `qrcode` (see LIBRARIES.md exception) or server-side.
- **Panel unavailable:** consumes `user.deactivated` and panel-removal events, recalculates panel size and transitions accordingly.
- Online meeting links are a manual field in P1 (validated URL).

## Frontend
Interviews list and calendar (FullCalendar), interview detail (timeline, panel, cabin, QR, history, actions), schedule/reschedule dialog, my schedule (panel), my interview (candidate) with QR and add-to-calendar.

## Data and migrations
`interviews`, `interview_panel_members`, `interview_status_history`; indexes on `(panel_user_id, start_at)`, `(candidate_id, start_at)`, `(status, start_at)`.

## Risks
| Risk | Mitigation |
|---|---|
| Deadlocks or double booking under load | Ordered locking, DB constraint, concurrency tests SCH-006 |
| Invalid status writes | No raw status updates; transition service only; test SCH-042 |
| Partial failures on reschedule | Single transaction plus events for side effects, idempotent consumers |
| Invite confusion | ICS UID/SEQUENCE discipline, tested in Outlook and Google (NTF-052) |

## Definition of done
SCH P0/P1 cases automated; concurrency and atomicity tests green; every transition audited; workflow A E2E passing.
