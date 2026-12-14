# 05 Scheduling

**Purpose:** create and manage interviews and own the interview state machine.

## Functional requirements
- FR1 Create interview from a confirmed slot: candidate, round, panel (1..n), mode, cabin or meeting link.
- FR2 Reschedule and cancel with a reason; keep history; release cabin.
- FR3 Conflict checks (hard block): panel member, candidate, cabin.
- FR4 On create: book cabin (06), queue discard job (08), generate QR code (07), send invites with .ics (12).
- FR5 Online rounds: manual meeting link field in phase 1; integration in phase 2.
- FR6 Bulk scheduling for a drive (auto-assign proposals, Scheduler reviews).
- FR7 Panel member removed/unavailable → `PanelUnavailable`, Scheduler alerted to reassign.

## State machine
`Scheduled → CandidateCheckedIn → InProgress → Completed → FeedbackPending → FeedbackDone → Decided`
Exits: `Cancelled`, `Rescheduled`, `Discarded(Late)`, `NoShow`, `PanelUnavailable`.

## Data
Interview, InterviewPanelMember, InterviewStatusHistory, InterviewSlotSnapshot (duration/mode/buffer at creation).

## Rules
- Reschedule creates a new interview linked to the old (`rescheduled_from`), old one becomes `Rescheduled`, discard job for the old one is cancelled and a new one queued.
- Reschedule after a discard requires override (08).
- Interviews within a drive must be inside the drive window.

## Acceptance criteria
- Two concurrent bookings of the same cabin slot: exactly one succeeds.
- Rescheduling re-sends invites and updates cabin and discard job atomically.

## Open questions
- Can one interview have panel members with different roles (lead/shadow)? Max panel size?

## Pages
Interviews list/calendar, Interview detail, Schedule/reschedule dialog, My schedule (panel), My interview (candidate).

Routes and roles: see [PAGES.md](../../PAGES.md).

**Detailed spec:** [spec.md](spec.md)
**Test cases:** [test-cases.md](test-cases.md)
**Plan:** [plan.md](plan.md) · **Tasks:** [tasks.md](tasks.md)
