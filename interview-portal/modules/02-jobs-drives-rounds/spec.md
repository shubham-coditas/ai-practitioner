# 02 Jobs, Drives & Rounds: Detailed Spec
Conventions: [SPEC-CONVENTIONS.md](../../SPEC-CONVENTIONS.md). Requirements: [README.md](README.md).

## 1. Scope
In (P1): job openings, ordered round templates, drives, drive-level assignments and overrides. Out: external job-board posting, ATS sync.

## 2. Actors & permissions
`job.read`, `job.manage` (Admin); `drive.read` (Scheduler, Admin, Cabin Manager, Hiring Manager), `drive.manage` (Admin; Scheduler may create/edit drives they own).

## 3. Data model
**jobs**: id, code (unique per org), title, department, location, openings int, status enum(draft, open, closed), hiring_manager_id, description, version.
**round_templates**: id, job_id, seq int (unique per job), name, mode enum(in_person, online), duration_min, panel_size_min, panel_size_max, skills text[] (required panel skills), feedback_form_id, buffer_min_override?.
**drives**: id, name, code, venue, start_date, end_date, status enum(planned, active, closed), notes, overrides jsonb (late_threshold_min, buffer_min, working_hours), owner_id.
**drive_jobs**: drive_id, job_id. **drive_cabins**: drive_id, cabin_id. **drive_panel_pool**: drive_id, user_id, rounds_allowed[] (optional).
Interview rows snapshot: round name, mode, duration, buffer, threshold (module 05).

## 4. API
| Method & path | Permission |
|---|---|
| GET/POST /jobs, GET/PATCH/DELETE /jobs/:id | job.read / job.manage (delete only if no candidates, else close) |
| POST /jobs/:id/clone | job.manage |
| PUT /jobs/:id/rounds | job.manage: replaces ordered list (validated) |
| POST /jobs/:id/close, /reopen | job.manage |
| GET/POST /drives, GET/PATCH /drives/:id | drive.read / drive.manage |
| PUT /drives/:id/jobs, /cabins, /panel-pool | drive.manage |
| POST /drives/:id/activate, /close | drive.manage |
| GET /drives/:id/summary | drive.read: counts of candidates, interviews by status |

## 5. Rules & validation
- Job: title 3–120 chars, openings ≥1; cannot open without ≥1 round and a hiring manager.
- Rounds: seq contiguous from 1; duration 10–480 min (multiples of slot grid); panel_size_min ≥1 and ≤ max; first round mode required.
- Changing rounds of a job with scheduled interviews is allowed (snapshots protect them); removing a round that has interviews is blocked (422 `ROUND_IN_USE`).
- Drive: end_date ≥ start_date; cannot activate without ≥1 job and, for in-person rounds, ≥1 cabin and a panel pool; closed drive is read-only; interviews must fall within drive dates.
- Overrides validated against setting ranges (module 13); stored under scope drive.
- A closed job blocks new candidate applications and scheduling, existing interviews continue.

## 6. Screens
- **Jobs list:** code, title, status, openings, candidates count; filters; "New job".
- **Job editor:** details tab; Rounds tab with drag-reorder list (name, mode, duration, panel size, form picker, skills); preview of total interview time per candidate.
- **Drives list:** name, dates, status, jobs, #candidates, #interviews.
- **Drive detail:** tabs Overview (summary tiles), Jobs, Candidates, Panel pool, Cabins, Overrides (settings component), Activity.

## 7. Workflows
Job: draft → configure rounds → open. Drive: planned → (assign jobs/cabins/panel) → active (on start or manual) → closed (manual or after end_date+1 with pending items warning).

## 8. Events
`job.opened|closed`, `drive.activated|closed`, `drive.panel_pool_changed`.

## 9. Edge cases & errors
`ROUND_IN_USE` 422, `DRIVE_INCOMPLETE` 422 (lists missing items), `DATE_RANGE_INVALID` 400, `JOB_CLOSED` 422. A cabin or panelist removed from a drive with future interviews → warning list, blocked until reassigned. Clone copies rounds but not candidates.

## 10. Non-functional
List p95 < 300 ms; drive summary computed from indexed counts (< 500 ms for 500 candidates).

## 11. Test scenarios
1 cannot open job without rounds; 2 reorder rounds keeps existing interviews intact; 3 cannot remove round in use; 4 drive override changes effective threshold only for that drive; 5 closed drive rejects new interviews; 6 clone job copies template.
