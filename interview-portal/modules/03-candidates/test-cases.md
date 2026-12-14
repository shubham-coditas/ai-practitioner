# 03 Candidates: Test Cases
Spec: [spec.md](spec.md). Type: F=functional, N=negative, S=security, E=edge, NF=non-functional. Priority: P0/P1/P2.

## Create and edit
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| CAN-001 | Add candidate | Scheduler, open job | POST /candidates with job | 201, application `applied` | F | P0 |
| CAN-002 | Validation | None | Name 1 char; invalid email; phone letters; no email and no phone | 400 with field errors | N | P0 |
| CAN-003 | Phone normalisation | None | Add `98765 43210` | Stored as `+919876543210` | F | P1 |
| CAN-004 | Duplicate by email | Candidate exists | Add same email (case differs) | 409 `DUPLICATE_CANDIDATE` with matches | N | P0 |
| CAN-005 | Duplicate by phone different format | Candidate exists | Add same number formatted differently | 409 | N | P0 |
| CAN-006 | Link on duplicate | Duplicate | `?on_duplicate=link` | New application on existing candidate | F | P1 |
| CAN-007 | Edit candidate | Existing | PATCH fields | Saved, version incremented, audited | F | P1 |
| CAN-008 | Stale edit | Two editors | PATCH with old version | 409 `VERSION_CONFLICT` | E | P1 |
| CAN-009 | Add to second job | Candidate | POST applications | Second application; unique(candidate, job) enforced | F | P1 |
| CAN-010 | Closed job | Job closed | Add candidate | 422 `JOB_CLOSED` | N | P1 |

## Resume
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| CAN-020 | Upload valid resume | PDF 1 MB | Stored, scan pending → clean, marked current | F | P0 |
| CAN-021 | Wrong type | Upload .exe/.png | 400 `FILE_TYPE_NOT_ALLOWED` | N | P0 |
| CAN-022 | Too large | 6 MB | 413 `FILE_TOO_LARGE` | N | P1 |
| CAN-023 | Infected file | EICAR test file | `RESUME_INFECTED`, not downloadable | S | P0 |
| CAN-024 | Download via signed URL | Clean resume | GET download | Short-lived URL; access logged; expired URL fails | S | P0 |
| CAN-025 | Replace resume | Existing | Upload new | New is current, old kept in history | F | P2 |
| CAN-026 | Download permission | Role without `candidate.read` | GET | 403 | S | P0 |

## Import
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| CAN-030 | Happy path import | CSV 100 valid rows | Upload, map, validate, commit | 100 created, report downloadable | F | P0 |
| CAN-031 | Mixed rows | 100 rows: 10 invalid, 5 duplicates | Validate | Summary valid 85 / invalid 10 / duplicate 5 with per-row reasons | F | P0 |
| CAN-032 | Commit valid rows only | After CAN-031 | Commit with skip-duplicates | Valid created; invalid and duplicates not | F | P0 |
| CAN-033 | Duplicate options | Duplicate rows | Choose skip / link / update blanks | Behaves per choice | F | P1 |
| CAN-034 | Duplicates inside file | Two same emails in file | Validate | Second flagged as duplicate in-file | E | P1 |
| CAN-035 | Too many rows | 2,001 rows | Upload | 422 `IMPORT_TOO_LARGE` | N | P1 |
| CAN-036 | Excel format and header mapping | XLSX with different headers | Map columns | Imported correctly | F | P1 |
| CAN-037 | Resumable commit | Interrupt mid-commit | Re-run commit | No duplicates; remaining rows created | E | P1 |
| CAN-038 | Template download | None | GET template | CSV with correct headers | F | P2 |
| CAN-039 | Formula injection | Cell `=cmd|...` | Import then export | Value sanitised/prefixed in exports | S | P1 |
| CAN-040 | Import performance | 2,000 rows | Validate | < 30 s | NF | P2 |

## Pipeline status
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| CAN-050 | Status follows interview events | Schedule → check-in → start → complete → decide | applied → scheduled → checked_in → in_interview → completed → selected | F | P0 |
| CAN-051 | Discard sets status | Auto-discard runs | Status `discarded` | F | P0 |
| CAN-052 | No-show status | Gatekeeper marks no-show | Status `no_show` | F | P1 |
| CAN-053 | Scheduler cannot set status | PATCH status as Scheduler | 403 | S | P0 |
| CAN-054 | Admin override with reason | PATCH status as Admin | Needs reason, audited | F | P1 |

## Timeline, search, merge, privacy
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| CAN-060 | Timeline | Open candidate with 2 rounds | Shows interviews, attendance, feedback status, decisions in order | F | P1 |
| CAN-061 | Search and filters | 50k candidates | By q, job, drive, status, round | Correct; p95 < 300 ms | NF | P1 |
| CAN-062 | Merge candidates | Two records | Merge into target | Applications, interviews, feedback moved; audit kept; source retired | F | P1 |
| CAN-063 | PII masking | Role without `candidate.pii.read` | List and detail | Phone/email masked | S | P0 |
| CAN-064 | PII access audited | View/export | Audit rows | S | P1 |
| CAN-065 | Anonymise | Admin runs | Name/contact removed, resume deleted, history kept, unique constraints freed | F | P1 |
| CAN-066 | Legal hold blocks anonymise | Hold flag | Run | Skipped | E | P2 |
| CAN-067 | Candidate edits own contact | Candidate session | Change email | Re-verified by OTP before applied | S | P1 |
| CAN-068 | Send availability link | Candidate with email | Action | Request created, email sent (module 04) | F | P0 |
| CAN-069 | Delete not allowed | DELETE /candidates/:id | 405/403; only anonymise | N | P2 |
