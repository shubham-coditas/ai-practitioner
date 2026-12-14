# 09 Feedback: Test Cases
Spec: [spec.md](spec.md). Type: F=functional, N=negative, S=security, E=edge, NF=non-functional. Priority: P0/P1/P2.

## Forms and versions
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| FB-001 | Create form | Admin | Build form with ratings, text, recommendation; publish | Version 1 published | F | P0 |
| FB-002 | Publish creates new version | Version 1 in use | Edit and publish | Version 2; existing interviews keep v1 | F | P0 |
| FB-003 | Form pinned at interview creation | Interview created with v1 | Publish v2, open feedback | v1 shown | F | P0 |
| FB-004 | Invalid form definition | Admin | Duplicate keys / no recommendation question | 400 `FORM_INVALID` | N | P1 |
| FB-005 | Permission | Panel user | Edit forms | 403 | S | P0 |

## Submission
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| FB-010 | Autosave draft | Interview completed | Edit, wait 10 s | Draft saved; reload restores | F | P0 |
| FB-011 | Submit valid | All required filled | Submit | Status submitted, ratings stored, overall computed | F | P0 |
| FB-012 | Missing required rating | One empty | Submit | 400 with field error | N | P0 |
| FB-013 | Rating out of range | Rating 6 / 0 / 2.5 | Submit | 400 | N | P0 |
| FB-014 | Missing recommendation | None | Submit | 400 | N | P0 |
| FB-015 | Text length and HTML | 5,000 chars; `<script>` | Submit | Length error; script sanitised | S | P1 |
| FB-016 | Submit twice | Submitted | Submit again | 409 `FEEDBACK_ALREADY_SUBMITTED` | N | P1 |
| FB-017 | Non-panelist submit | Other user | Submit | 403 | S | P0 |
| FB-018 | Before interview completed | Status in_progress | Submit | 422 not ready | N | P1 |
| FB-019 | Discarded/cancelled interview | Discarded | Open feedback | Not required/not available | F | P1 |

## Edit window
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| FB-020 | Edit within window | Edit 10 min after submit | Allowed; revision stored | F | P1 |
| FB-021 | Edit after window | Edit at 31 min | 422 `FEEDBACK_LOCKED` | N | P0 |
| FB-022 | Edit after decision | Decision made | Panelist edits | Locked | N | P1 |
| FB-023 | Admin edit with reason | After lock | Admin edits with reason | Allowed, audited | F | P1 |
| FB-024 | Edit marks summary stale | Summary exists | Edit | Summary status `stale` (module 10) | F | P1 |

## Blind rule
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| FB-030 | Hidden until own submit | Panel A, B; B submitted | A calls GET feedbacks before submit | Only A's own (or none); B's absent, no aggregates | S | P0 |
| FB-031 | Visible after own submit | A submits | GET feedbacks | B's feedback and consensus visible | F | P0 |
| FB-032 | Hiring Manager unrestricted | HM | GET | All feedback | F | P0 |
| FB-033 | Direct ID guess | A requests B's feedback id before submit | 403 | S | P0 |
| FB-034 | Waived panelist | B waived, A submitted | A views | Sees what exists, no error | E | P2 |

## Completion, gates, waiver
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| FB-040 | Interview → feedback_pending | Interview ends | Check status | `feedback_pending`; reminders scheduled | F | P0 |
| FB-041 | All submitted → feedback_done | 2 panelists | Both submit | `feedback_done`; `feedback.all_done` event | F | P0 |
| FB-042 | One pending | One submitted | Check | Remains `feedback_pending` | F | P0 |
| FB-043 | Waive | Admin waives B with reason | Waive | B status waived; interview can reach done; audited | F | P0 |
| FB-044 | Waive without reason / non-admin | Attempt | Rejected | N | P1 |
| FB-045 | Gate blocks checkout and next start | Gate enabled | Try both | `FEEDBACK_PENDING` (module 07) | F | P0 |
| FB-046 | Panel added late | New member added after end | Check | Must also submit | E | P2 |
| FB-047 | Reminders | Pending | +15 min, +1 h, +1 day | Notifications sent; stop after submit | F | P1 |

## Decision
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| FB-050 | Decide select/reject/hold | `feedback_done` | POST decision | `decided`; application status updated | F | P0 |
| FB-051 | Next round | Next round exists | Decision next_round | Application ready for scheduling round n+1 | F | P0 |
| FB-052 | Decision before feedback done | Pending | Decide as HM | 422 `DECISION_NOT_READY`; Admin with reason allowed | N | P1 |
| FB-053 | Against majority needs note | 2 of 3 "No", HM selects | Submit without note | Rejected; with note accepted and `overrides_majority`=true | F | P1 |
| FB-054 | Decide twice | Decided | Decide again | 409 unless revised by Admin with reason | N | P1 |
| FB-055 | Permission | Panel | Decide | 403 | S | P0 |
| FB-056 | Pending reviews list | Several rounds | GET /reviews/pending | Only HM's jobs, only feedback-done rounds | F | P1 |

## Non-functional / UI
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| FB-060 | Form load time | Open | < 500 ms | NF | P2 |
| FB-061 | Mobile form usability | 360 px | Ratings usable by touch | NF | P1 |
| FB-062 | Autosave offline behaviour | Network drops | Clear banner, no data loss on reconnect (P2) | E | P2 |
| FB-063 | Audit | Submit, edit, waive, decide | Audit rows | F | P1 |
