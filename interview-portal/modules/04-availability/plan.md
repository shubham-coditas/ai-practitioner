# 04 Availability: Delivery Plan
Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md) · Tasks: [tasks.md](tasks.md) · Master plan: [../../plan.md](../../plan.md)
**Milestone:** M2 (weeks 8–11) · **Depends on:** 02, 03, 06, 13 (working hours), 12 (email), 01 (candidate access) · **Blocks:** 05

## Approach
- **Interval arithmetic in a pure library** (`packages/shared/scheduling`): half-open intervals in UTC, functions `union`, `subtract`, `intersect`, `snapToGrid`, `expandRules(rule, timezone, range)`. It has no database access, which makes it fast to unit test (DST, leave, buffers, grids).
- **Panel free time** = expanded weekly rules + extra availability − unavailability − leave − booked interviews (± buffer) restricted to working hours; computed on demand for the date range (no stored free slots).
- **Slot finder pipeline:** (1) candidate windows ∩ round constraints; (2) candidate panel pools (skills, mode, active); (3) for each grid start generate panel combinations that satisfy min size; (4) check cabin availability in one set-based SQL query for in-person rounds; (5) score and rank (earliest 0.4, candidate preference 0.2, load balance 0.2, cabin continuity 0.1, gaps 0.1; weights kept in code constants, configurable later); (6) return top N with reasons when empty.
- **Soft holds** use a `slot_holds` table with `expires_at` and a unique key per `(panel, cabin, start)`; the finder excludes held slots belonging to other users; confirming scheduling converts the hold; an expiry job cleans up.
- **Candidate link:** random 32-byte token stored hashed, TTL from settings, reminder job (max 3, 24 h apart) and an expiry job that notifies the Scheduler. Page is public, mobile first, built from the public layout variant.
- Candidate timezone captured in the form; all storage in UTC.
- Calendar sync (Google/Outlook) is phase 2; the free-time function takes an extra "external busy" input so it can be added later without redesign.

## Frontend
Panel "My availability" weekly grid and exceptions, candidate availability page (offered slots or free windows), Scheduler requests tracker, slot finder with ranked result cards and hold-and-schedule action.

## Data and migrations
`panel_availability_rules`, `availability_exceptions`, `candidate_availability_requests`, `candidate_availability`, `slot_holds`.

## Risks
| Risk | Mitigation |
|---|---|
| Timezone and DST bugs | Rules stored in local time with tz, expansion tested across DST changes (AV-007, AV-032) |
| Finder slow at scale | Set-based cabin query, early pruning, benchmark AV-049; cache panel free time per request |
| Candidates ignore links | Reminders, expiry notifications, tracker view |

## Definition of done
AV P0/P1 cases automated; finder never returns conflicting slots in a randomised property test; p95 < 2 s on the benchmark dataset.
