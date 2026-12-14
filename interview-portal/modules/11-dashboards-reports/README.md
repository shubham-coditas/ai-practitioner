# 11 Dashboards & Reports

**Purpose:** operational visibility on the day and analytics afterward.

## Functional requirements
- FR1 Today view: interviews by status, waiting candidates, cabin occupancy, late panel members, upcoming discard deadlines (live).
- FR2 Reports: no-show and discard rate, time-to-hire, panel load, cabin utilization, average delay (scheduled vs actual start), feedback turnaround, drive funnel.
- FR3 Filters: drive, job, round, date range, panel member.
- FR4 CSV export; exports are permission-checked and audited.
- FR5 Role-specific home (Scheduler ops view, Gatekeeper arrivals, Hiring Manager decisions pending).

## Data
Read models/views over Interview, AttendanceEvent, CabinBooking, Feedback; optional nightly aggregates.

## Rules
- Real-time view driven by events (websocket/SSE), reports from DB/aggregates.
- Metric definitions are written down (e.g. time-to-hire = application date → final decision).

## Acceptance criteria
- Today view updates within 5 s of a check-in.
- Report totals reconcile with the interview list for the same filter.

## Open questions
- Which KPIs does HR leadership want first? Retention of report data?

## Pages
Today dashboard (role-specific), Reports with filters and CSV export.

Routes and roles: see [PAGES.md](../../PAGES.md).

**Detailed spec:** [spec.md](spec.md)
**Test cases:** [test-cases.md](test-cases.md)
**Plan:** [plan.md](plan.md) · **Tasks:** [tasks.md](tasks.md)
