# 05 Scheduling: Detailed Spec
Conventions: [SPEC-CONVENTIONS.md](../../SPEC-CONVENTIONS.md). Requirements: [README.md](README.md).

## 1. Scope
In (P1): create/reschedule/cancel interviews, panel assignment, conflict checks, state machine, QR token generation, invites (.ics), manual meeting link, bulk scheduling. Out (P2): automatic Meet/Teams link creation.

## 2. Actors & permissions
`interview.create/reschedule/cancel` (Scheduler, Admin), `interview.read` (staff), `interview.read_own` (Panel, Candidate), system for state transitions.

## 3. Data model
**interviews**: id, application_id, candidate_id, round_seq, round_name, mode, start_at, end_at, duration_min, buffer_min, late_threshold_min, status (enum below), status_reason, cabin_id?, meeting_link?, qr_token_hash, rescheduled_from_id?, drive_id, version, created_by.
**interview_panel_members**: interview_id, user_id, role enum(lead, member, shadow), attendance_status, feedback_status.
**interview_status_history**: id, interview_id, from, to, actor, reason, at.
**Status enum:** scheduled, candidate_checked_in, in_progress, completed, feedback_pending, feedback_done, decided, cancelled, rescheduled, discarded_late, no_show, panel_unavailable.
**Allowed transitions:** scheduled→candidate_checked_in|cancelled|rescheduled|discarded_late|no_show|panel_unavailable; candidate_checked_in→in_progress|cancelled|rescheduled|no_show; in_progress→completed; completed→feedback_pending→feedback_done→decided; panel_unavailable→scheduled|rescheduled|cancelled; discarded_late→scheduled (override only) .

## 4. API
| Method & path | Permission |
|---|---|
| GET /interviews | interview.read; filters: date, status, drive, job, panel_id, candidate_id, cabin_id |
| POST /interviews | interview.create: {application_id, start_at, panel_user_ids[], cabin_id?|auto, meeting_link?, hold_id?} |
| GET /interviews/:id | read / read_own |
| POST /interviews/:id/reschedule | {new_start_at, panel_user_ids?, cabin_id?, reason}; creates linked interview |
| POST /interviews/:id/cancel | {reason} |
| PUT /interviews/:id/panel | interview.reschedule: replace panel with conflict check |
| PATCH /interviews/:id/meeting-link | interview.create |
| GET /interviews/:id/ics | invite file for candidate/panel |
| GET /interviews/:id/qr | returns QR payload image (permission: Scheduler, candidate own) |
| POST /interviews/bulk | interview.create: auto-propose for list of applications; returns proposals to confirm |
| GET /me/interviews | own (Panel/Candidate) with date filter |

## 5. Rules & validation
- Conflict check inside one transaction with locks: panel member overlapping any active interview (including buffer) → 409 `PANEL_CONFLICT`; candidate overlap → `CANDIDATE_CONFLICT`; cabin → `CABIN_UNAVAILABLE`.
- Start must be future (Admin may backdate with reason), inside drive dates and working hours (warn, Admin override).
- Panel size within round min/max; at least one lead; panel members must be active and hold the `panel` role.
- Rounds sequential: round n+1 only after round n decision "next round" (Admin override with reason).
- On create (single transaction): insert interview, book cabin, create discard job, generate QR token (signed, includes interview id + version, hashed in DB), write audit, outbox events for invites.
- Reschedule: old interview → `rescheduled`, new interview linked, old cabin released, old discard job cancelled, new job queued, invites updated (same ICS UID, sequence+1).
- Cancel: allowed until in_progress; releases cabin, cancels discard job, notifies all.
- Panel member removal/deactivation → if remaining below min → `panel_unavailable` + Scheduler alert; otherwise warn.
- Reschedule after discard/no_show needs override (module 08) with reason.
- Status changes only through the transition table (server rejects others with 422 `INVALID_TRANSITION`); optimistic `version`.

## 6. Screens
- **Interviews list/calendar:** day/week/agenda toggle, colour by status, filters; quick actions.
- **Interview detail:** header with status chip and countdown, candidate, round, panel, cabin/link, timeline (scheduled/arrived/started/ended/exit), actions (reschedule, cancel, change panel, show QR, resend invite), history tab, feedback status per panelist.
- **Schedule/reschedule dialog:** from slot finder result or manual: date/time, panel multiselect with availability badges, cabin picker with auto option, reason (reschedule), summary of impacts (cabin, discard timer).
- **My schedule (panel):** today/upcoming cards with candidate name, resume link, round, cabin, buttons Check in / Start / End.
- **My interview (candidate):** date, time, venue/cabin hint, QR code, map/directions text, "Add to calendar", reschedule request.

## 7. Workflows
Create: validate → lock → persist → book cabin → queue discard → notify → status `scheduled`. Reschedule: validate new → create new → mark old → release/queue → notify. Bulk: for each application run finder → proposals → Scheduler approves all/selected → creates individually (partial success report).

## 8. Events
`interview.scheduled|rescheduled|cancelled|status_changed`, `interview.panel_unavailable`, `invite.sent`.

## 9. Edge cases & errors
`PANEL_CONFLICT`, `CANDIDATE_CONFLICT`, `CABIN_UNAVAILABLE` 409; `INVALID_TRANSITION`, `PANEL_SIZE_INVALID`, `ROUND_ORDER_VIOLATION`, `OUTSIDE_DRIVE_WINDOW` 422; `VERSION_CONFLICT` 409. Daylight-saving shift in recurring availability handled by UTC storage. Reschedule within 15 min of start allowed but warns. Two schedulers race: loser gets conflict and refreshed finder.

## 10. Non-functional
Create interview p95 < 800 ms; bulk 100 interviews < 30 s; invites queued, never block the request.

## 11. Test scenarios
1 concurrent creates same slot → one wins; 2 reschedule keeps link and cancels old discard job; 3 cancel releases cabin; 4 invalid transition rejected; 5 panel deactivation yields panel_unavailable; 6 reschedule after discard blocked without override; 7 ICS update has sequence+1; 8 candidate sees only own interview.
