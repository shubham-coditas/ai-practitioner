# 03 Candidates

**Purpose:** the candidate master record and hiring pipeline status.

## Functional requirements
- FR1 Add single candidate: name, email, phone, job, source, resume (PDF/DOC, size cap), notes.
- FR2 Bulk import CSV/Excel with a validation report (row errors, duplicates), downloadable.
- FR3 Duplicate detection by email or phone (normalized); show merge/skip options.
- FR4 Pipeline status: `Applied → Scheduled → Checked-in → In-interview → Completed → Selected / Rejected / On-hold / Discarded / No-show`.
- FR5 Search/filter by status, job, drive, round.
- FR6 Candidate timeline: all interviews, check-ins, feedback status, decisions.
- FR7 Send availability link (hands off to module 04).

## Data
Candidate, Resume, CandidateJobApplication (candidate x job x status), ImportBatch, ImportRow.

## Rules
- Pipeline status is derived from interview events (modules 05/07/08/10), not freely edited, except Admin manual override (audited).
- Resume and contact are PII: encrypted at rest, access logged.
- Retention: delete/anonymize after N months (configurable, in module 13).

## Acceptance criteria
- Import of 500 rows reports per-row errors without aborting valid rows.
- Same email imported twice never creates two candidates.

## Open questions
- Merge policy for duplicates? Retention period? Can a rejected candidate reapply to a new job?

## Pages
Candidates list, Candidate detail with timeline, Add candidate, Import CSV with validation report.

Routes and roles: see [PAGES.md](../../PAGES.md).

**Detailed spec:** [spec.md](spec.md)
**Test cases:** [test-cases.md](test-cases.md)
**Plan:** [plan.md](plan.md) · **Tasks:** [tasks.md](tasks.md)
