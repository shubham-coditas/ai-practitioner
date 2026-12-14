# 08 Auto-Discard (15 min late): Test Cases
Spec: [spec.md](spec.md). Type: F=functional, N=negative, S=security, E=edge, NF=non-functional. Priority: P0/P1/P2. Assume start 10:00 and threshold 15 min unless stated.

## Queueing
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| DIS-001 | Job queued on create | None | Create interview | `discard_jobs` row run_at 10:15, status queued, version = interview version | F | P0 |
| DIS-002 | Threshold from snapshot | Drive override 20 | Create in that drive | run_at 10:20 | F | P0 |
| DIS-003 | Reschedule re-queues | Scheduled | Reschedule to 14:00 | Old job `cancelled`; new job run_at 14:15 | F | P0 |
| DIS-004 | Cancel cancels job | Scheduled | Cancel | Job `cancelled` | F | P0 |
| DIS-005 | Unique job per interview+version | Duplicate enqueue | Enqueue twice | One row | E | P1 |
| DIS-006 | Setting change does not move deadline | Org changes to 20 | Check existing job | Still 10:15 | F | P0 |
| DIS-007 | Apply to upcoming | Admin chooses re-queue | Confirm | Jobs re-queued with new threshold; audited | F | P1 |

## Execution
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| DIS-010 | No check-in → discard | Job due | Run at 10:15 | Interview `discarded_late`; application `discarded`; cabin released; audit; events for panel, Scheduler, candidate | F | P0 |
| DIS-011 | Checked in → skipped | Candidate arrived 10:05 | Run | Job `skipped` (checked_in); interview untouched | F | P0 |
| DIS-012 | Check-in at +14:59 prevents discard | Scan at 10:14:59 | Run at 10:15 | Skipped | E | P0 |
| DIS-013 | Check-in at +15:01 blocked | Scan 10:15:01 | Scan | Blocked card; discard executes | E | P0 |
| DIS-014 | Interview already cancelled | Status cancelled | Run | Skipped (not scheduled) | E | P1 |
| DIS-015 | Version mismatch | Rescheduled but old job fires | Run | Skipped | E | P0 |
| DIS-016 | Idempotent re-run | Job done | Run again | No change, no duplicate notifications | E | P0 |
| DIS-017 | Two workers same job | Parallel workers | Run both | Exactly one executes (row lock/unique key) | E | P0 |
| DIS-018 | Race: check-in vs discard | Simultaneous at 10:15 | Run both | One status transition wins; no double state; loser re-reads and responds correctly | E | P0 |
| DIS-019 | Panel absent | No panelist present | Run | Candidate not discarded; interview `panel_unavailable` (07) | F | P0 |
| DIS-020 | Online interview | Candidate joined 10:05 | Run | Skipped; not joined by 10:15 → discarded (confirm rule) | F | P1 |
| DIS-021 | Timing accuracy | 100 due jobs | Observe | Executed within 60 s of run_at (p99) | NF | P0 |
| DIS-022 | Failure and retry | Force DB error | Run | Rolls back; retried with backoff; after 3 attempts alert and status failed | E | P0 |
| DIS-023 | Notifications | Discard | Check | Panel, Scheduler and candidate notified within 60 s | F | P0 |
| DIS-024 | Pipeline status | After discard | Candidate | `discarded` (or `no_show` if marked) | F | P1 |

## Sweeper and durability
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| DIS-030 | Worker restart | Queue 5 jobs due in 2 min, kill worker, restart after due | Jobs execute on startup; none lost | E | P0 |
| DIS-031 | Queue (Redis) wiped | Flush broker | Sweeper finds overdue interviews from DB and discards | E | P0 |
| DIS-032 | Sweeper skips checked-in | Overdue but arrived | No discard | F | P0 |
| DIS-033 | Sweeper idempotent with jobs | Both run | Single effect | E | P1 |
| DIS-034 | Manual sweep endpoint | Admin POST sweep | Runs; non-admin 403 | S | P2 |
| DIS-035 | Deployment during due time | Rolling deploy | No missed or double discards | NF | P1 |

## Override
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| DIS-040 | Override reopen | Discarded | Admin reopens with reason ≥10 chars | `scheduled` with grace window, new job queued, cabin rebooked, notifications, audit with reason | F | P0 |
| DIS-041 | Reason missing/short | Discarded | Submit without / 5 chars | 422 `OVERRIDE_REASON_REQUIRED` | N | P0 |
| DIS-042 | Override reschedule | Discarded | Choose reschedule with new time | New interview linked; old stays discarded | F | P0 |
| DIS-043 | Not discarded | Scheduled interview | Override | 422 `NOT_DISCARDED` | N | P1 |
| DIS-044 | Override limit | Already overridden once | Scheduler overrides again | 422 `OVERRIDE_LIMIT`; Admin with second reason OK | N | P1 |
| DIS-045 | Cabin unavailable on reopen | Cabin taken | Reopen | 409 `CABIN_UNAVAILABLE`; choose other slot | E | P1 |
| DIS-046 | Permission | Panel / Gatekeeper | Override | 403 | S | P0 |
| DIS-047 | Scheduler override per setting | Setting disallows Scheduler | Scheduler attempts | 403 | S | P1 |
| DIS-048 | Offline sync conflict decision | Conflict item from CHK-073 | Admin approves | Interview reopened, source `offline-sync`, audited | F | P0 |
| DIS-049 | Reopened interview discards again | Reopen then no show | Run | Discarded again after grace window | E | P1 |

## UI
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| DIS-050 | Discard queue filters | Filter by date, drive, status | Correct list; conflict badge for sync items | F | P1 |
| DIS-051 | Blocked card text | Gatekeeper scans late candidate | Red "Discarded: contact the Scheduler" with contact | F | P0 |
| DIS-052 | Interview banner | Open discarded interview | Shows time and reason; override button only for permitted | F | P1 |
| DIS-053 | Override dialog impact | Open | Shows cabin/panel availability before confirm | F | P2 |
