# 04 Availability: Test Cases
Spec: [spec.md](spec.md). Type: F=functional, N=negative, S=security, E=edge, NF=non-functional. Priority: P0/P1/P2.

## Panel availability
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| AV-001 | Set weekly rules | Panel user | PUT rules Mon–Fri 10–17 | Saved; computed free windows match | F | P0 |
| AV-002 | Overlapping/invalid rules | Panel | end < start; overlapping ranges | 400 | N | P1 |
| AV-003 | Leave day removes availability | Rules exist | Add leave for Tue | No free time Tue | F | P0 |
| AV-004 | Extra availability on a day off | Saturday not in rules | Add extra 10–13 | Free window appears | F | P1 |
| AV-005 | Booked interview reduces free time | Interview 11–12 | GET free windows | 11–12 plus buffer removed | F | P0 |
| AV-006 | Own scope | Panel A | Edit panel B's rules | 403 | S | P0 |
| AV-007 | DST transition | Rule 09:00 local on DST change | Compute | Correct local hours, stored UTC | E | P1 |
| AV-008 | Change after being scheduled | Interview exists | Mark that time unavailable | Interview unaffected but flagged conflicting to Scheduler | E | P1 |
| AV-009 | Mode allowed | Panel online-only | Search for in-person | Panelist excluded | F | P1 |

## Candidate availability
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| AV-020 | Send request | Candidate with email | POST /availability-requests | Email with tokenised link; status sent | F | P0 |
| AV-021 | Open link (no login) | Valid token | Open | Shows job/drive and slots; status viewed | F | P0 |
| AV-022 | Submit offered picks | Pick-offered mode | Select 3 slots, submit | Saved, Scheduler notified, status submitted | F | P0 |
| AV-023 | Submit free windows | Free-window mode | Add windows ≥ round duration | Saved | F | P0 |
| AV-024 | Window too short | Round 60 min | Add 30-min window | 422 `WINDOW_TOO_SHORT` | N | P1 |
| AV-025 | Windows in the past or beyond 14 days / >20 windows | Free mode | Submit | Rejected with reasons | N | P1 |
| AV-026 | Edit before scheduling | Submitted | Edit and resubmit | Allowed; previous replaced | F | P1 |
| AV-027 | Edit after scheduled | Interview exists | Edit | 409 `ALREADY_SUBMITTED` / locked | N | P1 |
| AV-028 | Expired link | Past expiry | Open | 410 `REQUEST_EXPIRED`; Scheduler notified | N | P0 |
| AV-029 | Reminders | No response | Wait 24 h ×3 | Max 3 reminders then none | F | P1 |
| AV-030 | Cancelled request | Cancelled | Open link | Rejected | N | P1 |
| AV-031 | Token scope | Availability token | Call check-in endpoint | 403 | S | P0 |
| AV-032 | Candidate timezone | Candidate in a different tz | Submit 10:00 local | Stored UTC; Scheduler sees org tz | E | P1 |
| AV-033 | Mobile layout | 360 px | Complete flow | Usable | NF | P1 |

## Slot finder
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| AV-040 | Basic proposal | Candidate windows, panel free, cabin free | POST /slots/find | Ranked list with panel, cabin, time | F | P0 |
| AV-041 | No double booking | Panel, candidate and cabin each have conflicts | Find | None of conflicting slots returned | F | P0 |
| AV-042 | Buffer respected | Back-to-back possible without buffer | Find | Slots honour cabin buffer and gap | F | P0 |
| AV-043 | Online round skips cabin | Online round, no cabins free | Find | Slots returned | F | P1 |
| AV-044 | Skill requirement | Round needs "Java"; panelist lacks it | Find | Panelist excluded | F | P1 |
| AV-045 | Panel size | Round needs 2 | Only 1 free | Slot not offered | F | P0 |
| AV-046 | No slots | No overlap | Find | 200 empty list with reasons (no panel / no cabin / no candidate overlap) | E | P0 |
| AV-047 | Ranking | Multiple valid | Find | Earliest and balanced load first; deterministic tie-break | F | P1 |
| AV-048 | Working hours and drive dates | Slot at 20:00 / outside drive | Find | Excluded | F | P1 |
| AV-049 | Performance | 30 panelists, 14 days, 5 cabins | Find | p95 < 2 s | NF | P1 |

## Holds
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| AV-060 | Hold excludes others | Scheduler A holds slot; B runs finder | Slot absent for B | F | P0 |
| AV-061 | Hold expires | Wait 10 min | Slot returns | F | P1 |
| AV-062 | Confirm after expiry | Schedule using expired hold | 409 `HOLD_EXPIRED` | N | P1 |
| AV-063 | Release hold | DELETE hold | Slot returns immediately | F | P1 |
| AV-064 | Hold converts on schedule | Confirm interview | Hold linked to interview, no duplicate block | F | P1 |
