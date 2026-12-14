# 08 Auto-Discard: Delivery Plan
Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md) · Tasks: [tasks.md](tasks.md) · Master plan: [../../plan.md](../../plan.md)
**Milestone:** M3 (weeks 12–15); the job table and enqueue hook land earlier with scheduling in M2 · **Depends on:** 05, 07, 06, 12, 13 · **Blocks:** reporting accuracy (11)

## Approach
- **Source of truth is the `discard_jobs` table**, inserted inside the scheduling transaction. BullMQ delayed jobs (delay = `run_at − now`) only trigger execution after commit. If Redis loses a job, the sweeper still finds it from the table.
- **`execute_discard(interview_id, version)`** runs in one transaction: lock the interview row, verify status and version, check attendance, then either mark the job skipped or perform the discard through `InterviewStateService.transition(... 'discarded_late')`, release the cabin, update the application status, audit, emit events. Re-running is a no-op because the job row and the interview version gate it.
- **Race with check-in:** both paths use compare-and-set on the interview `version`; the loser re-reads and reacts (check-in returns Blocked, discard skips).
- **Sweeper:** BullMQ repeatable job every minute plus a run at worker startup; selects `scheduled` interviews whose `start_at + threshold < now()` without a finished job and executes them. It also repairs queue loss (flush test DIS-031).
- **Clock:** workers use database `now()` for deadlines; tests use the fake clock abstraction.
- **Override service:** reopen (back to `scheduled`, grace window, new job, rebook cabin or report conflict) and reschedule (delegates to module 05); mandatory reason ≥ 10 chars, per-interview limit with Admin exception; offline-sync conflict decisions come through the same service with `source=offline_sync`.
- **Setting changes:** the job reads the interview's threshold snapshot; "apply to upcoming" calls `requeue(interviewIds)`.
- **Online rounds:** same rule with join time, behind the confirmed product decision (open question 3).
- Failure handling: 3 retries with backoff then alert (`discard.job_failed`); the sweeper provides a second line of defence.

## Frontend
Discard & override queue, override dialog with impact preview, Gatekeeper blocked card (shared with module 07), interview-detail banner.

## Data and migrations
`discard_jobs` (unique `(interview_id, interview_version)`), `discard_overrides`.

## Risks
| Risk | Mitigation |
|---|---|
| Missed or duplicate discards | Table-authoritative design, sweeper, idempotency; chaos tests T-X-04 |
| Wrong discard due to offline scans | Scan-time judgement and conflict queue; rehearsal |
| Override abuse | Mandatory reason, limit per interview, audit, report in module 11 |
| Boundary mistakes (+15:00 vs +15:01) | Shared pure rule, boundary unit tests |

## Definition of done
DIS P0/P1 cases automated including restart and queue-flush tests; discard within 60 s p99 under load; override audit verified; runbook for stuck jobs written.
