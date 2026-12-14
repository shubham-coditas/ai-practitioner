# 05 Scheduling: Test Cases
Spec: [spec.md](spec.md). Type: F=functional, N=negative, S=security, E=edge, NF=non-functional. Priority: P0/P1/P2.

## Create
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| SCH-001 | Create in-person interview | Candidate, panel free, cabin free | POST /interviews | 201 `scheduled`; cabin booked; discard job queued (run_at = start+15); QR generated; invites queued; audit row | F | P0 |
| SCH-002 | Create online interview | Online round | POST with meeting_link | No cabin; discard job queued; link in invite | F | P0 |
| SCH-003 | Panel conflict | Panelist booked at the time | Create | 409 `PANEL_CONFLICT`, nothing persisted | N | P0 |
| SCH-004 | Candidate conflict | Candidate has another interview | Create | 409 `CANDIDATE_CONFLICT` | N | P0 |
| SCH-005 | Cabin conflict | Cabin booked | Create with that cabin | 409 `CABIN_UNAVAILABLE` | N | P0 |
| SCH-006 | Concurrent creation same slot | Two schedulers | Simultaneous POST | Exactly one succeeds, other conflicts | E | P0 |
| SCH-007 | Past start time | Scheduler | Start in past | 422; Admin may backdate with reason | N | P1 |
| SCH-008 | Outside drive window / working hours | Drive dates set | Create outside | 422 / warning for working hours | N | P1 |
| SCH-009 | Panel size and lead rules | Round min 2 | Create with 1 panelist / no lead | 422 `PANEL_SIZE_INVALID` | N | P0 |
| SCH-010 | Inactive panelist | Deactivated user | Add to panel | Rejected | N | P1 |
| SCH-011 | Round order | Round 2 without round-1 "next round" decision | Create | 422 `ROUND_ORDER_VIOLATION`; Admin override with reason works | N | P1 |
| SCH-012 | Atomicity | Force failure on queue step | Create | Whole transaction rolled back (no orphan cabin booking) | E | P0 |
| SCH-013 | Snapshot values | Round duration 60, buffer 10, threshold 15 | Create then edit templates/settings | Interview keeps its values | F | P0 |
| SCH-014 | Create from slot hold | Valid hold | Create with hold_id | Hold converted | F | P1 |
| SCH-015 | Permission | Panel user | POST /interviews | 403 | S | P0 |

## Reschedule and cancel
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| SCH-020 | Reschedule | Scheduled interview | POST reschedule with reason | Old `rescheduled`; new linked via `rescheduled_from`; old cabin released; old job cancelled; new job queued; invites updated | F | P0 |
| SCH-021 | Reschedule conflicts | New slot busy | Reschedule | 409; original unchanged | N | P0 |
| SCH-022 | Reschedule reason required | None | Omit reason | 400 | N | P1 |
| SCH-023 | Reschedule within 15 min of start | Start in 10 min | Reschedule | Allowed with warning | E | P2 |
| SCH-024 | Reschedule after discard | `discarded_late` | Reschedule without override | 422; with override (module 08) OK | N | P0 |
| SCH-025 | Cancel | Scheduled | POST cancel with reason | `cancelled`; cabin released; job cancelled; notifications | F | P0 |
| SCH-026 | Cancel after start | `in_progress` | Cancel | 422 `INVALID_TRANSITION` | N | P0 |
| SCH-027 | Change panel | Scheduled | PUT panel | Conflict-checked; new panelist notified; removed one informed | F | P1 |
| SCH-028 | Panel removed below minimum | Panel deactivated | Check status | `panel_unavailable`, Scheduler alerted | F | P0 |
| SCH-029 | Recover from panel_unavailable | Status set | Assign new panel | Back to `scheduled` | F | P1 |
| SCH-030 | Stale version | Two editors | Edit with old version | 409 `VERSION_CONFLICT` | E | P1 |

## State machine
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| SCH-040 | Valid forward path | scheduled → checked_in → in_progress → completed → feedback_pending → feedback_done → decided | Each allowed, history rows written | F | P0 |
| SCH-041 | Invalid transitions | Try completed → scheduled, in_progress → cancelled, decided → anything | 422 `INVALID_TRANSITION` | N | P0 |
| SCH-042 | Direct status PATCH | API call setting status | Not exposed / 403 | S | P0 |
| SCH-043 | History recorded | Any transition | `interview_status_history` row with actor and reason | F | P1 |
| SCH-044 | Side exits | scheduled → no_show / discarded_late / panel_unavailable | Allowed | F | P1 |

## Invites, links, QR
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| SCH-050 | Invites sent | Create | Candidate and panel get email + ICS | F | P0 |
| SCH-051 | ICS update | Reschedule | Same UID, SEQUENCE+1; cancel sends METHOD CANCEL | F | P1 |
| SCH-052 | Meeting link edit | PATCH link | Saved and notified | F | P2 |
| SCH-053 | QR visibility | Candidate opens interview | Sees own QR only | S | P0 |
| SCH-054 | QR after reschedule | Use old QR | Rejected (module 07) | S | P1 |

## Views, bulk, scope
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| SCH-060 | List filters and calendar | Filter by date, status, panel, cabin | Correct results | F | P1 |
| SCH-061 | Panel sees only own | Panel calls /interviews/:id of others | 403 | S | P0 |
| SCH-062 | Candidate sees only own | Candidate calls another id | 403 | S | P0 |
| SCH-063 | Bulk scheduling | 100 applications | Proposals; confirm; partial failures reported | F | P1 |
| SCH-064 | Bulk performance | 100 interviews | < 30 s | NF | P2 |
| SCH-065 | Create latency | Normal load | p95 < 800 ms; notifications async | NF | P1 |
| SCH-066 | Timezone display | Users in different tz | Times correct per user | F | P1 |
| SCH-067 | Audit | Create/reschedule/cancel | Audit entries with before/after | F | P0 |
