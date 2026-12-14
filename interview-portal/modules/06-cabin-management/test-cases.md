# 06 Cabin Management: Test Cases
Spec: [spec.md](spec.md). Type: F=functional, N=negative, S=security, E=edge, NF=non-functional. Priority: P0/P1/P2.

## Cabin master
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| CAB-001 | Create cabin | Cabin Manager | POST /cabins | 201, status available | F | P0 |
| CAB-002 | Unique name per org | Existing name | Create same | 409 | N | P1 |
| CAB-003 | Capacity validation | None | Capacity 0 or negative | 400 | N | P1 |
| CAB-004 | Edit equipment and floor | Cabin | PATCH | Saved, audited | F | P2 |
| CAB-005 | Deactivate cabin with future bookings | Bookings exist | Deactivate | Blocked until reassigned | N | P1 |
| CAB-006 | Permission | Scheduler | POST /cabins | 403 | S | P0 |
| CAB-007 | Status Maintenance excludes from availability | Cabin | Set maintenance | Not in availability or auto-assign | F | P0 |

## Booking
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| CAB-010 | Auto-assign | Several free cabins | Interview created | Smallest sufficient capacity chosen | F | P0 |
| CAB-011 | Manual cabin choice | Cabin free | Create with cabin_id | Booked as requested | F | P1 |
| CAB-012 | Window includes buffer | Interview 10:00–11:00, buffer 10 | Inspect booking | 10:00–11:10 | F | P0 |
| CAB-013 | Back-to-back with buffer | Interview ends 11:00 | Book 11:00 start in same cabin | Rejected; 11:10 accepted | F | P0 |
| CAB-014 | Double booking prevention | Two requests same cabin/time | Simultaneous | One 409 `CABIN_UNAVAILABLE` (DB exclusion constraint) | E | P0 |
| CAB-015 | Capacity too small | Panel 3 + candidate = 4, cabin capacity 3 | Book | 422 `CAPACITY_INSUFFICIENT` | N | P0 |
| CAB-016 | Equipment filter | Needs "screen" | Book | Only cabins with screen considered | F | P1 |
| CAB-017 | No cabin found | All busy | Create | 422 `NO_CABIN_FOUND` with alternative slot hint | N | P0 |
| CAB-018 | Online round | Online interview | Create | No booking row | F | P0 |
| CAB-019 | Approval workflow | `cabin_approval_required` on | Create | Booking `requested`; Cabin Manager confirms | F | P2 |
| CAB-020 | Reassign booking | Confirmed booking | Reassign to free cabin | Old freed, new booked, notifications | F | P1 |

## Block / maintenance
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| CAB-030 | Block free period | Block tomorrow | Excluded from availability | F | P0 |
| CAB-031 | Block over existing bookings | Block with 3 bookings | Conflict list shown; reassignment tasks created; none silently dropped | F | P0 |
| CAB-032 | Remove block | Delete block | Cabin available again | F | P1 |
| CAB-033 | Unresolved conflicts surfaced | Tasks pending | Scheduler dashboard shows them | F | P1 |

## Release and live board
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| CAB-040 | Release on cancel | Cancel interview | Booking released immediately | F | P0 |
| CAB-041 | Release on discard | Discard runs | Freed; board updates < 5 s | F | P0 |
| CAB-042 | Release on reschedule | Reschedule | Old released, new booked | F | P0 |
| CAB-043 | Release idempotent | Trigger twice | Single effect, no error | E | P1 |
| CAB-044 | Release after completion | Interview ends | Released after buffer | F | P1 |
| CAB-045 | Board states | Mix of states | Free/Occupied/Overrunning/Upcoming/Blocked shown correctly | F | P0 |
| CAB-046 | Overrun detection | In use past end | "Overrunning" +mm; next booking "at risk"; Scheduler alerted at +5 min | F | P1 |
| CAB-047 | Auto-extend booking | Overrun, cabin free after | Booking extended | E | P2 |
| CAB-048 | Board real-time stream | Check-in event | Tile updates via SSE < 5 s; reconnect works | NF | P1 |

## UI and non-functional
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| CAB-050 | Calendar drag to reassign | Drag booking | Conflict-checked, saved | F | P2 |
| CAB-051 | Availability query speed | 50 cabins, 1 day | p95 < 300 ms | NF | P2 |
| CAB-052 | Colour not sole indicator | Board | Icons/text accompany colours | NF | P1 |
| CAB-053 | Audit | Book, release, block | Audit rows | F | P1 |
