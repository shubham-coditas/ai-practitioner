# 02 Jobs, Drives & Rounds

**Purpose:** define what is being hired for and the events (drives) that group interviews.

## Concepts
- **Job opening:** title, department, openings count, status (Draft/Open/Closed).
- **Round template:** ordered rounds per job, e.g. Technical 1 → Technical 2 → HR. Each round: name, duration, mode (In-person/Online), panel size, feedback form id, buffer override.
- **Drive:** dated event (e.g. walk-in 12 Dec) with venue, date range, linked jobs, cabins in scope, optional late-threshold override.

## Functional requirements
- FR1 CRUD job; clone job with its round template.
- FR2 Define/reorder rounds; changes do not alter already-scheduled interviews.
- FR3 Create drive; attach jobs, candidates, cabins, panel pool.
- FR4 Drive lifecycle: Planned → Active → Closed. Closed drive is read-only.
- FR5 Per-drive overrides: late threshold, buffer, working hours.

## Data
Job, RoundTemplate, Drive, DriveJob, DriveCabin, DrivePanelPool.

## Rules
- A candidate's next round is derived from the job's template.
- Round duration + cabin buffer determines slot length.

## Acceptance criteria
- Editing a template after scheduling leaves existing interviews unchanged (snapshot of duration/mode on the interview).
- Drive override beats org default; round override beats drive default for buffer.

## Open questions
- Can one candidate be in several jobs/drives at once? Same-day multiple rounds allowed?

## Pages
Jobs list, Job editor (with round template), Drives list, Drive detail/create (jobs, cabins, panel pool, overrides).

Routes and roles: see [PAGES.md](../../PAGES.md).

**Detailed spec:** [spec.md](spec.md)
**Test cases:** [test-cases.md](test-cases.md)
**Plan:** [plan.md](plan.md) · **Tasks:** [tasks.md](tasks.md)
