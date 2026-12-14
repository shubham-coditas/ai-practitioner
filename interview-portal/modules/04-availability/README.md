# 04 Availability

**Purpose:** capture when panel members and candidates are free, and compute feasible interview slots.

## Functional requirements
- FR1 Panel: recurring weekly slots, date-specific overrides, leave/blocked days.
- FR2 Candidate: pick from slots offered via link, or enter free windows; deadline on the link.
- FR3 Slot finder: intersect candidate free time, panel free time (required skills/round), cabin free time + buffer, existing interviews; return ranked options.
- FR4 Ranking: earliest, panel load balance, candidate preference, fewest cabin changes.
- FR5 Reminders for candidates who have not responded.
- FR6 Phase 2: Google/Outlook busy-time sync.

## Data
PanelAvailabilityRule, AvailabilityException, CandidateAvailability, AvailabilityRequest(token, expiry), SlotProposal.

## Rules
- Free time = availability minus booked interviews minus buffer minus leave.
- Slots snap to a grid (default 15 min), respect working hours (module 13).
- Online rounds skip the cabin constraint.
- Slot proposals are held (soft lock, 10 min default) while the Scheduler confirms, so two schedulers cannot take the same slot.

## Acceptance criteria
- Finder never returns a slot that would double-book panel, candidate or cabin.
- Expired availability link shows a clear message and notifies the Scheduler.

## Open questions
- Panel pools vs named panel? Time zones for remote candidates?

## Pages
My availability (panel), Candidate availability submit (link), Availability requests tracker, Slot finder.

Routes and roles: see [PAGES.md](../../PAGES.md).

**Detailed spec:** [spec.md](spec.md)
**Test cases:** [test-cases.md](test-cases.md)
**Plan:** [plan.md](plan.md) · **Tasks:** [tasks.md](tasks.md)
