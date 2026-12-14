# 07 Check-in / Check-out: Detailed Spec
Conventions: [SPEC-CONVENTIONS.md](../../SPEC-CONVENTIONS.md). Requirements: [README.md](README.md).

## 1. Scope
In (P1): QR and manual check-in, kiosk self check-in, panel check-in, interview start/end, exit/check-out, online join marking, late-panel alerts, offline scan queue and sync. Out: facial recognition, badge printing (P2).

## 2. Actors & permissions
`checkin.mark`, `arrivals.view`, `noshow.mark` (Gatekeeper); `checkin.self` (Panel, Candidate, kiosk device); `interview.start/end` (Panel lead); Scheduler/Admin view and correct.

## 3. Data model
**attendance_events** (append-only): id, interview_id, person_type enum(candidate, panel), person_id, type enum(arrived, started, ended, exited, joined_online, no_show), occurred_at (scan/device time), recorded_at (server), recorded_by, source enum(qr, manual, kiosk, offline_sync, integration, panel_app), device_id?, client_event_id (unique, idempotency), clock_skew_ms, notes.
**interview_attendance** (current-state projection): interview_id, person_type, person_id, arrived_at, started_at, ended_at, exited_at, late_minutes.
**offline_sync_batches**: id, device_id, received_at, event_count, accepted, rejected, details jsonb.
**QR token:** signed (HMAC) string with interview id, candidate id, interview version, expiry = end + 2 h. The server verifies signature and current version.

## 4. API
| Method & path | Permission |
|---|---|
| POST /checkin/scan | checkin.mark: {qr_token, occurred_at?, client_event_id} → result card |
| POST /checkin/manual | checkin.mark: {interview_id, person_type, person_id, reason} |
| GET /checkin/search?q= | checkin.mark: name/phone/email, today's interviews only |
| POST /candidate/checkin | candidate token or kiosk device: self check-in |
| POST /interviews/:id/panel-checkin | checkin.self |
| POST /interviews/:id/start, /end | interview.start/end: panel lead |
| POST /interviews/:id/checkout | Gatekeeper/candidate exit; panel blocked if feedback required and pending |
| POST /interviews/:id/join-online | panel marks candidate joined {at?} |
| POST /checkin/sync | device: array of offline events (max 500) → per-event result |
| GET /arrivals?date&status | arrivals.view: expected, arrived, waiting, in interview, late, no-show |
| POST /interviews/:id/no-show | noshow.mark |
| GET /interviews/:id/attendance | timeline for both sides |

## 5. Rules & validation
- Scan verdicts: OK (green), Early (blue, allowed from `early_checkin_min` before start), Late (amber, within threshold, shows minutes), Blocked (red, past threshold: "Discarded: contact the Scheduler").
- `late_minutes = max(0, arrived_at - start_at)`. Blocked when `arrived_at - start_at > late_threshold_min` (snapshot on the interview). Exactly 15:00 is allowed, 15:01 is blocked.
- Timestamp used is the device scan time (`occurred_at`), validated: not more than 2 min in the future, not older than 24 h, else `TIMESTAMP_IMPLAUSIBLE`.
- Idempotent: same `client_event_id` returns the first result; a second arrival for the same person returns the existing record.
- Start requires candidate arrived and at least one panel member arrived. End requires started. Exit requires arrived.
- Panel late: no panel member arrived by `start + panel_late_alert_min` → alert Scheduler; none by `start + threshold` → interview `panel_unavailable` (candidate is never discarded for this).
- Feedback gate: if `feedback_required_before_checkout`, a panel member with pending feedback cannot check out or start another interview (`FEEDBACK_PENDING`). Online rounds enforce at next start only. Not applied to candidates.
- Offline: Gatekeeper app stores events with device time in a local queue; sync processes in time order; each event is judged by its own `occurred_at` against the snapshot threshold. If the interview is already `discarded_late`, the event is stored, flagged `conflict`, and shown in the discard queue for an Admin decision (module 08).
- Online rounds: join time from `joined_online`, same lateness rule.
- Two Gatekeepers scanning one QR at once: a unique constraint keeps one record and both get the same result.

## 6. Screens
- **Gatekeeper console:** large scan button (camera) and manual search box; result card with verdict colour and next actions; tabs Expected, Arrived/Waiting, In interview, Done, No-show; counters; offline banner with queue size and "Sync now".
- **Kiosk:** scan QR or enter code + last 4 phone digits; confirmation screen; auto-resets after 10 s.
- **Panel interview control:** Check in → Start → End; shows candidate arrival and waiting time; then "Submit feedback".
- **Candidate check-in:** QR display and "I've arrived".

## 7. Workflows
Arrival → scan → verify signature and version → verdict → event and projection → status `candidate_checked_in` → notify panel. Panel Start/End → `in_progress` → `completed` → feedback gate → exit scan. The discard job later sees the check-in and skips.

## 8. Events
`checkin.candidate`, `checkin.panel`, `interview.started|ended`, `checkin.blocked_late`, `panel.late`, `checkout.done`, `offline.sync_completed`, `checkin.sync_conflict`.

## 9. Edge cases & errors
`QR_INVALID` 400, `QR_EXPIRED` 410, `INTERVIEW_NOT_TODAY` 422, `TOO_EARLY` 422, `LATE_BLOCKED` 422, `ALREADY_CHECKED_IN` 200 (idempotent), `PANEL_NOT_PRESENT` 422, `FEEDBACK_PENDING` 422, `TIMESTAMP_IMPLAUSIBLE` 422. QR for a rescheduled interview (old version) is rejected and shows the new details. Phone dead: manual search with reason. Candidate with two interviews on one day: scan picks the nearest upcoming and offers a chooser.

## 10. Non-functional
Scan API p95 < 1 s, p99 < 2 s at 20 scans/s. Works on low bandwidth. Offline queue persists across app restarts (SQLite/IndexedDB). Sync of 500 events < 10 s. Event table partitioned by date.

## 11. Test scenarios
1 on-time scan OK; 2 scan at +16 min blocked; 3 offline scan at +14 min synced after the discard run creates a conflict item; 4 duplicate scan idempotent; 5 end before start rejected; 6 panel checkout blocked when feedback pending; 7 future-dated offline event rejected; 8 old QR after reschedule rejected; 9 whole panel absent → panel_unavailable.
