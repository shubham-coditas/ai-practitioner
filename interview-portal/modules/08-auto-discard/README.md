# 08 Auto-Discard Rule (15 min late)

**Purpose:** automatically discard candidates who do not check in within the threshold after interview start.

## Functional requirements
- FR1 On interview creation queue a delayed job for `start + threshold` (default 15 min; per org or per drive).
- FR2 At run time, if candidate not checked in: status `Discarded(Late/No-show)`, cabin released, notify panel, Scheduler, candidate.
- FR3 Late check-in after threshold is blocked (07).
- FR4 Override by Admin/Scheduler with mandatory reason; reopens the interview or reschedules; audited.
- FR5 Job is cancelled/re-queued on reschedule or cancel, and when start time changes.
- FR6 Candidate pipeline status becomes `Discarded` (or `No-show` if never arrived).

## Rules
- "Late" is measured from scheduled interview start (assumption A4).
- Idempotent: job keyed by interview id + version; running twice has no effect.
- Queue is durable (survives restart); a sweeper re-checks overdue interviews on startup to catch missed jobs.
- Check-in vs job race: decided by a single atomic status transition on the interview row; first writer wins. An offline scan with scan time <= threshold but synced late reverses a discard only via the override path with source `offline-sync`.
- Online rounds: proposed default applies the same rule using candidate join time (confirm Q3).
- Panel members are never auto-discarded; if the whole panel is absent, interview becomes `PanelUnavailable`, not Discarded.

## Data
DiscardJob(interview_id, version, run_at, status), OverrideRecord(reason, user, previous_state).

## Acceptance criteria
- No check-in by start+15 → discarded within 1 min of the deadline.
- Override without a reason is rejected.
- Killing and restarting the worker still discards on time.

## Open questions
- Should the candidate get a warning at start+10? Can a discarded candidate be given one more chance automatically?

## Pages
Discard & override queue with reason form; discarded banner on Gatekeeper console and interview detail.

Routes and roles: see [PAGES.md](../../PAGES.md).

**Detailed spec:** [spec.md](spec.md)
**Test cases:** [test-cases.md](test-cases.md)
**Plan:** [plan.md](plan.md) · **Tasks:** [tasks.md](tasks.md)
