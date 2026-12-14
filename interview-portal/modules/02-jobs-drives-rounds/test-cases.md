# 02 Jobs, Drives & Rounds: Test Cases
Spec: [spec.md](spec.md). Type: F=functional, N=negative, S=security, E=edge, NF=non-functional. Priority: P0/P1/P2.

## Jobs
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| JOB-001 | Create draft job | Admin | POST /jobs with valid data | 201, status draft | F | P0 |
| JOB-002 | Title and openings validation | Admin | Title 2 chars; openings 0 | 400 with field errors | N | P1 |
| JOB-003 | Unique code per org | Existing code | Create duplicate | 409 | N | P1 |
| JOB-004 | Cannot open without rounds | Draft job, no rounds | POST open | 422 lists missing rounds | N | P0 |
| JOB-005 | Cannot open without hiring manager | Rounds set | Open | 422 | N | P1 |
| JOB-006 | Open and close job | Complete job | Open, then close | Status changes; closed blocks new applications and scheduling | F | P0 |
| JOB-007 | Existing interviews continue after close | Scheduled interviews | Close job | Interviews unaffected | E | P1 |
| JOB-008 | Delete job with candidates | Job has candidates | DELETE | Blocked; suggests close | N | P1 |
| JOB-009 | Clone job | Job with 3 rounds | POST clone | New draft with rounds copied, no candidates | F | P1 |
| JOB-010 | Permission check | Scheduler | POST /jobs | 403; GET allowed for `job.read` holders | S | P0 |

## Rounds
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| RND-001 | Define ordered rounds | Job | PUT rounds [Tech1, Tech2, HR] | Saved seq 1..3 | F | P0 |
| RND-002 | Non-contiguous seq | Job | PUT with seq 1,3 | 400 | N | P1 |
| RND-003 | Duration range and grid | Job | Durations 5, 500, 25 (grid 15) | Rejected / rejected / rejected | N | P1 |
| RND-004 | Panel size min ≤ max | Job | min 3, max 2 | 400 | N | P1 |
| RND-005 | Reorder rounds with scheduled interviews | Interviews scheduled | Reorder | Allowed; existing interviews keep snapshot | E | P0 |
| RND-006 | Remove round in use | Interview exists for round | Remove | 422 `ROUND_IN_USE` | N | P0 |
| RND-007 | Edit duration after scheduling | Interview scheduled | Change duration | Existing interview duration unchanged; new ones use new | E | P0 |
| RND-008 | Feedback form assigned | Round | Pick form | Pinned version at interview creation | F | P1 |
| RND-009 | Per-round buffer override | Round override 5 min | Create interview | Effective buffer 5 | F | P1 |

## Drives
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| DRV-001 | Create drive | Admin/Scheduler | POST /drives | Status planned | F | P0 |
| DRV-002 | Date validation | Create | end < start | 400 `DATE_RANGE_INVALID` | N | P1 |
| DRV-003 | Activate incomplete drive | No jobs | Activate | 422 `DRIVE_INCOMPLETE` lists missing items | N | P0 |
| DRV-004 | In-person drive needs cabins and panel pool | Job with in-person round | Activate without cabins | 422 | N | P0 |
| DRV-005 | Activate and close | Complete drive | Activate, then close | Status transitions; closed is read-only | F | P0 |
| DRV-006 | Closed drive rejects new interviews | Closed | Create interview | 422 | N | P0 |
| DRV-007 | Interview outside drive dates | Active drive | Schedule outside window | 422 `OUTSIDE_DRIVE_WINDOW` | N | P1 |
| DRV-008 | Drive overrides | Drive late threshold 20 | Create interview in drive | Snapshot 20; other drives 15 | F | P0 |
| DRV-009 | Remove cabin with future bookings | Booked cabin | Remove from drive | Warning list; blocked until reassigned | E | P1 |
| DRV-010 | Remove panelist from pool with interviews | Panelist booked | Remove | Warning; blocked until reassigned | E | P1 |
| DRV-011 | Drive summary counts | Mixed interviews | GET summary | Counts match list queries; < 500 ms | F | P1 |
| DRV-012 | Scheduler owns drive scope | Scheduler | Edit another's drive | 403 (if scoped) | S | P1 |

## UI and non-functional
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| JD-UI-001 | Round list drag-reorder with keyboard alternative | Reorder using keyboard | Works and announced | NF | P2 |
| JD-UI-002 | Job editor shows total interview time per candidate | Add rounds | Sum shown | F | P2 |
| JD-UI-003 | Lists p95 | 1,000 jobs / 200 drives | < 300 ms | NF | P2 |
| JD-UI-004 | Audit entries | Open/close job, activate drive | Audit rows exist | F | P1 |
