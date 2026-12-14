# 06 Cabin Management: Detailed Spec
Conventions: [SPEC-CONVENTIONS.md](../../SPEC-CONVENTIONS.md). Requirements: [README.md](README.md).

## 1. Scope
In (P1): cabin master, bookings with buffer, auto-assignment, blocking, live board, auto-release, overrun detection. Out: IoT occupancy sensors, equipment inventory.

## 2. Actors & permissions
`cabin.read` (all staff), `cabin.manage`, `cabin.block`, `booking.approve` (Cabin Manager), `cabin.request` (Scheduler). System actor for auto-assign/release.

## 3. Data model
**cabins**: id, name (unique per org), floor, building, capacity int, equipment text[], status enum(available, maintenance, blocked), notes, active bool.
**cabin_bookings**: id, cabin_id, interview_id (unique active), start_at, end_at (interview end + buffer), buffer_min, status enum(requested, confirmed, in_use, released, cancelled), requested_by, released_reason, released_at. DB exclusion constraint: no overlapping `tstzrange(start_at,end_at)` per cabin where status in (requested, confirmed, in_use).
**cabin_blocks**: id, cabin_id, from_at, to_at, reason, type enum(maintenance, reserved, other), created_by.

## 4. API
| Method & path | Permission |
|---|---|
| GET/POST /cabins, GET/PATCH /cabins/:id | cabin.read / cabin.manage |
| POST /cabins/:id/status | cabin.manage: {status, reason} |
| POST/DELETE /cabins/:id/blocks | cabin.block: returns conflicting bookings list |
| GET /cabins/availability?from&to&min_capacity&equipment[] | cabin.read: free windows per cabin |
| POST /cabin-bookings | cabin.request: {interview_id?, start, end, capacity, equipment?, cabin_id?} (auto-assigns if no cabin_id) |
| POST /cabin-bookings/:id/confirm, /reassign, /release | booking.approve (release also system) |
| GET /cabins/board | cabin.read: live state; also SSE stream `/cabins/board/stream` |
| GET /cabin-bookings?cabin_id&date | cabin.read |

## 5. Rules & validation
- Booking window = interview start to interview end + buffer (buffer from effective settings, default 10 min).
- Capacity ≥ panel size + 1 (candidate); equipment filter hard if requested.
- Auto-assign: choose free cabin with smallest sufficient capacity, then lowest usage that day, preferring same floor as previous round.
- Concurrency: booking insert protected by exclusion constraint; on conflict return 409 `CABIN_UNAVAILABLE` and the slot finder retries.
- Block over existing bookings: allowed only after listing conflicts; each conflict becomes a reassignment task; unresolved ones show on Scheduler dashboard.
- Release: on interview Cancelled, Rescheduled, Discarded, NoShow, Completed+buffer elapsed; idempotent; sets `released_at` and updates board within 5 s.
- Overrun: if status in_use and now > interview end → board shows "Overrunning" and the next booking in that cabin is flagged "at risk"; Scheduler alerted at +5 min.
- Online interviews create no booking.
- Cabin with status maintenance/blocked is excluded from availability.

## 6. Screens
- **Cabins list/editor:** name, floor, capacity, equipment tags, status toggle, today's utilisation.
- **Booking calendar:** day/week grid per cabin, colour by status; click slot → interview detail; drag to reassign (Cabin Manager).
- **Live board:** tiles per cabin: Free (green), Occupied (with candidate initials, panel, timer), Overrunning (amber, +mm), Upcoming (next in mm), Blocked; filters by floor; auto-refresh through SSE.
- **Block dialog:** range, reason, conflicts table with reassign actions.

## 7. Workflows
Interview created → request booking → auto-assign confirm (or manager approval if org setting `cabin_approval_required`) → check-in/start marks `in_use` → end → release after buffer. Block cabin → conflicts → reassign or reschedule.

## 8. Events
`cabin.booked|released|reassigned|blocked`, `cabin.overrun`, `booking.conflict`.

## 9. Edge cases & errors
`CABIN_UNAVAILABLE` 409, `CAPACITY_INSUFFICIENT` 422, `NO_CABIN_FOUND` 422 (suggest alternative slots), `CABIN_NOT_AVAILABLE_STATUS` 422. Interview extends past planned end: auto-extend booking if free else warn. Clock drift: server time only. Cabin deleted: only deactivate when no future bookings.

## 10. Non-functional
Board update latency < 5 s; availability query p95 < 300 ms for 50 cabins/day. Booking creation is a single transaction with the interview.

## 11. Test scenarios
1 two schedulers book same cabin/time → one 409; 2 discard frees cabin on the board within 5 s; 3 maintenance block lists conflicts; 4 capacity too small rejected; 5 overrun flagged and next booking at risk; 6 online round creates no booking; 7 buffer applied between back-to-back interviews.
