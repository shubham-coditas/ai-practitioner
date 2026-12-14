# 07 Check-in / Check-out (Attendance)

**Purpose:** record real arrival, start, end and exit times for candidate and panel.

## Functional requirements
- FR1 Each interview has a QR code (signed, tied to interview id and candidate).
- FR2 Gatekeeper scans QR or searches by name/phone; candidate may self check-in at a kiosk.
- FR3 Timestamps per person: `arrived_at`, `interview_started_at`, `interview_ended_at`, `exited_at` (candidate and each panel member).
- FR4 Panel check-in via app or gate; Start/End buttons by panel lead.
- FR5 Online rounds: panel marks "candidate joined", or integration supplies join time.
- FR6 Late panel member: alert Scheduler after 5 min (configurable); never auto-discarded.
- FR7 Gatekeeper today view: expected, arrived, waiting, no-show; mark no-show manually.
- FR8 Offline mode (mobile): scans queued locally, synced later, judged by scan time. Server validates clock skew and rejects scans with implausible times.
- FR9 Optional rule: feedback required before check-out (see 09).

## Data
AttendanceEvent(interview_id, person_type, person_id, type, occurred_at, recorded_at, recorded_by, source[qr/manual/kiosk/offline/integration]).

## Rules
- Check-in after discard threshold is **blocked**; Gatekeeper sees "Discarded: contact the Scheduler" (08).
- Early check-in allowed from N min before start (default 60).
- Duplicate scan is idempotent (returns existing record).
- Interview starts only when candidate checked in; at least one panel member checked in.

## Acceptance criteria
- Scan response < 1 s p95.
- An offline scan made at 10:14 for a 10:00 start (threshold 15) is accepted when synced at 10:40, if the discard job has not yet run; if it already ran, the sync reconciles using scan time and requires an Admin decision (see 08 conflict rule).

## Open questions
- Does the panel need to be present for the candidate check-in to count? How are kiosks authenticated?

## Pages
Gatekeeper console (scan, search, arrivals, no-show), Candidate QR/kiosk check-in, Panel interview control (check-in/start/end).

Routes and roles: see [PAGES.md](../../PAGES.md).

**Detailed spec:** [spec.md](spec.md)
**Test cases:** [test-cases.md](test-cases.md)
**Plan:** [plan.md](plan.md) · **Tasks:** [tasks.md](tasks.md)
