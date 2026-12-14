# 07 Check-in / Check-out: Test Cases
Spec: [spec.md](spec.md). Type: F=functional, N=negative, S=security, E=edge, NF=non-functional. Priority: P0/P1/P2. Assume interview start 10:00, threshold 15 min, early window 60 min unless stated.

## Candidate check-in (QR / manual)
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| CHK-001 | On-time scan | Scheduled interview | Gatekeeper scans at 09:55 | Verdict OK/Early; arrived event; status `candidate_checked_in`; panel notified | F | P0 |
| CHK-002 | Scan slightly late within threshold | Same | Scan at 10:10 | Verdict Late (amber) with 10 min; check-in recorded; `late_minutes`=10 | F | P0 |
| CHK-003 | Boundary at exactly +15:00 | Same | Scan at 10:15:00 | Allowed | E | P0 |
| CHK-004 | Boundary at +15:01 | Same | Scan at 10:15:01 | Blocked: "Discarded: contact the Scheduler"; no arrival event for check-in | E | P0 |
| CHK-005 | Too early | Early window 60 | Scan at 08:30 | 422 `TOO_EARLY` with allowed time | N | P1 |
| CHK-006 | Duplicate scan | Already checked in | Scan again | 200 `ALREADY_CHECKED_IN`, same record, no new row | E | P0 |
| CHK-007 | Two Gatekeepers simultaneously | Two devices | Scan same QR together | One record; both get success | E | P1 |
| CHK-008 | Invalid/tampered QR | None | Scan altered token | 400 `QR_INVALID` | S | P0 |
| CHK-009 | Expired QR | Interview ended > 2 h ago | Scan | 410 `QR_EXPIRED` | N | P1 |
| CHK-010 | QR for another day | Interview tomorrow | Scan today | 422 `INTERVIEW_NOT_TODAY` | N | P1 |
| CHK-011 | Old QR after reschedule | Rescheduled | Scan old QR | Rejected; message with new details | S | P0 |
| CHK-012 | Cancelled interview | Cancelled | Scan | Rejected with reason | N | P1 |
| CHK-013 | Already discarded | `discarded_late` | Scan | Blocked card | N | P0 |
| CHK-014 | Candidate with two interviews today | Two interviews | Scan | Chooser or nearest upcoming selected | E | P1 |
| CHK-015 | Manual check-in by search | Phone dead | Search name/phone, check in with reason | Recorded source `manual`, reason stored | F | P0 |
| CHK-016 | Search limited to today | Interviews other days | Search | Only today's results | S | P1 |
| CHK-017 | Permission | Panel user | POST /checkin/scan | 403 | S | P0 |
| CHK-018 | Self check-in (candidate app) | Candidate session | POST /candidate/checkin | Same rules apply | F | P1 |
| CHK-019 | Kiosk check-in | Kiosk device token | Enter code + last 4 digits | Success screen resets after 10 s | F | P1 |
| CHK-020 | Kiosk wrong digits ×5 | Kiosk | Try | Rate-limited | S | P1 |

## Panel and interview control
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| CHK-030 | Panel check-in | Panel assigned | Check in via app | Arrived event for that panelist | F | P0 |
| CHK-031 | Non-panel user | Other panelist | Check in to the interview | 403 | S | P0 |
| CHK-032 | Start requires candidate arrived | No candidate | Start | 422 `CANDIDATE_NOT_PRESENT` | N | P0 |
| CHK-033 | Start requires a panelist present | Candidate arrived, panel not | Start | 422 `PANEL_NOT_PRESENT` | N | P0 |
| CHK-034 | Start then End | Both present | Start, End | Times stored; status `in_progress` → `completed`; cabin board updates | F | P0 |
| CHK-035 | End before start | None | End | 422 | N | P0 |
| CHK-036 | Only panel lead can start/end | Member | Start | 403 | S | P1 |
| CHK-037 | Candidate exit | Completed | Exit scan | `exited_at` stored | F | P0 |
| CHK-038 | Exit without arrival | None | Exit | 422 | N | P1 |
| CHK-039 | Panel checkout blocked with pending feedback | Gate enabled | Panelist checks out | 422 `FEEDBACK_PENDING` | F | P0 |
| CHK-040 | Gate disabled | Setting off | Checkout | Allowed | F | P1 |
| CHK-041 | Next interview start blocked | Pending feedback | Start next | 422 `FEEDBACK_PENDING` | F | P0 |
| CHK-042 | Online: gate only at next start | Online round | Panel ends meeting | No checkout block; next start blocked | F | P1 |

## Late panel and no-show
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| CHK-050 | Panel late alert | No panelist by 10:05 | Scheduler alerted once | F | P0 |
| CHK-051 | Panel never auto-discarded | No panelist by 10:15 | Interview `panel_unavailable`; candidate not discarded | F | P0 |
| CHK-052 | Partial panel present | One of two present | Interview can start; late member flagged | E | P1 |
| CHK-053 | Mark no-show | Gatekeeper marks | Status `no_show`, cabin released, pipeline updated | F | P1 |
| CHK-054 | Arrivals view | Mixed states | Expected/arrived/waiting/in interview/late/no-show lists with counts | F | P1 |
| CHK-055 | Waiting time shown | Candidate arrived 10 min ago | Console shows wait | F | P2 |

## Online rounds
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| CHK-060 | Mark candidate joined | Panel taps joined at 10:05 | `joined_online` event, lateness 5 | F | P0 |
| CHK-061 | Joined after threshold | Join at 10:20 | Blocked/discarded per 08 | N | P0 |
| CHK-062 | Integration-provided join time | Webhook | Source `integration`, used for lateness | F | P2 |

## Offline sync
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| CHK-070 | Queue offline | Device offline | Scan 3 candidates | Stored locally, queue count 3 shown | F | P0 |
| CHK-071 | Sync success | Back online | Sync | All accepted with `occurred_at` = scan time, source `offline_sync` | F | P0 |
| CHK-072 | Scan within threshold synced late | Scan 10:14, sync 10:40, discard not yet run | Sync | Accepted; judged by scan time | E | P0 |
| CHK-073 | Same but discard already ran | Interview `discarded_late` | Sync | Event stored, flagged conflict, appears in discard queue; status unchanged until Admin decides | E | P0 |
| CHK-074 | Scan time after threshold | Scan 10:20 offline | Sync | Rejected as late (blocked) | N | P0 |
| CHK-075 | Implausible timestamp | Future by 10 min / older than 24 h | Sync | `TIMESTAMP_IMPLAUSIBLE` per event; others processed | S | P0 |
| CHK-076 | Idempotent resync | Same batch twice | Sync | No duplicates (client_event_id) | E | P0 |
| CHK-077 | Queue survives app restart | Offline queue | Kill and reopen | Queue intact | F | P0 |
| CHK-078 | Batch limits | 501 events | Sync | Split or rejected beyond 500 with clear error | E | P2 |
| CHK-079 | Clock skew recorded | Device clock off 3 min | Sync | `clock_skew_ms` stored; policy applied | E | P1 |
| CHK-080 | Sync performance | 500 events | Sync | < 10 s | NF | P2 |

## Non-functional
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| CHK-090 | Scan latency | 20 scans/s for 5 min | p95 < 1 s, p99 < 2 s | NF | P0 |
| CHK-091 | Low bandwidth | 3G throttle | Scan still < 3 s or falls back to offline queue | NF | P1 |
| CHK-092 | 500-candidate drive day | Simulated peak | No errors, no duplicates | NF | P0 |
| CHK-093 | Console accessibility | Large text, high contrast | Verdict conveyed by text and icon, not only colour | NF | P1 |
| CHK-094 | Audit | Check-in, override, manual | Audit rows incl. source and device | F | P1 |
