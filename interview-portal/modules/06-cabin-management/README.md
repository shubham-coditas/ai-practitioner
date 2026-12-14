# 06 Cabin Management

**Purpose:** manage interview rooms and their bookings.

## Functional requirements
- FR1 Cabin master: name, floor, capacity, equipment, status (Available / Maintenance / Blocked).
- FR2 Booking tied to interview slot + buffer (default 10 min, configurable per org/drive).
- FR3 Request/approve/assign flow: auto-assign by default, manual assignment by Cabin Manager.
- FR4 Block a cabin for maintenance over a date range; conflicting bookings are listed for reassignment.
- FR5 Live board: Free / Occupied / Overrunning / Blocked, updated in real time.
- FR6 Auto-release on discard, cancel, reschedule, no-show.
- FR7 Overrun: when interview exceeds end time, flag and show next booking impact.

## Data
Cabin, CabinBooking(interview_id, start, end, buffer, status), CabinBlock.

## Rules
- No overlapping bookings (DB constraint on time range per cabin).
- Capacity must be >= panel size + candidate.
- Online rounds create no booking.
- Release is immediate and idempotent.

## Acceptance criteria
- Marking a cabin Maintenance with future bookings raises a reassignment task, never silently drops them.
- Discard frees the cabin within 5 seconds on the board.

## Open questions
- Does equipment (whiteboard, screen) act as a hard filter on booking?

## Pages
Cabins list/editor, Cabin booking calendar, Live cabin board.

Routes and roles: see [PAGES.md](../../PAGES.md).

**Detailed spec:** [spec.md](spec.md)
**Test cases:** [test-cases.md](test-cases.md)
**Plan:** [plan.md](plan.md) · **Tasks:** [tasks.md](tasks.md)
