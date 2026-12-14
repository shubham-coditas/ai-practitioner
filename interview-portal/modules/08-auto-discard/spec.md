# 08 Auto-Discard (15-minute late): Detailed Spec
Conventions: [SPEC-CONVENTIONS.md](../../SPEC-CONVENTIONS.md). Requirements: [README.md](README.md).

## 1. Scope
In (P1): delayed discard job per interview, discard execution, blocked late check-in, override/reopen with reason, sweeper for missed jobs, discard queue UI. Out: automatic re-offer of slots (P2).

## 2. Actors & permissions
System worker; `discard.view` (Scheduler, Admin; Gatekeeper sees the blocked message only); `discard.override` (Admin, Scheduler per org setting).

## 3. Data model
**discard_jobs**: id, interview_id, interview_version, run_at (= start_at + late_threshold_min), status enum(queued, running, done, skipped, cancelled, failed), attempts, last_error, executed_at, result enum(discarded, checked_in, not_scheduled). Unique(interview_id, interview_version).
**discard_overrides**: id, interview_id, discarded_at, overridden_by, reason (min 10 chars), action enum(reopen, reschedule), new_interview_id?, source enum(manual, offline_sync), created_at.
Interview statuses `discarded_late` and `no_show` live in module 05.

## 4. API
| Method & path | Permission |
|---|---|
| GET /discards?date&drive&status | discard.view: discarded and sync-conflict items |
| POST /interviews/:id/discard-override | discard.override: {reason, action: reopen or reschedule, new_start_at?} |
| GET /interviews/:id/discard-job | discard.view |
| POST /admin/discard-jobs/sweep | settings.manage: manual sweeper run |
| Internal worker handler `execute_discard(interview_id, version)` | system |

## 5. Rules & validation
- Queue: at interview creation and every reschedule, enqueue a job with `run_at` and cancel the previous one. The database table is the source of truth; the queue (pg-boss or BullMQ with Redis persistence) only triggers it.
- Execute in one transaction with a row lock on the interview: if version differs or status is not `scheduled` → job `skipped`; if the candidate has arrived → `skipped` (checked_in); else set `discarded_late`, release the cabin, set application status `discarded`, write audit, write outbox events. Re-running a finished job does nothing.
- Race with check-in: both use `UPDATE interviews SET status=... WHERE id=? AND version=?`. First commit wins; the other re-reads (check-in then sees Blocked; discard sees checked-in and skips).
- Boundary: discard applies when `now > start_at + threshold`. Server time decides for live scans; the device scan time decides for offline events (module 07).
- Sweeper: every minute and at startup, find `scheduled` interviews with `start_at + threshold < now` and no finished job, then execute them. This covers lost jobs and outages.
- Override: reason required (min 10 chars); interview must be `discarded_late` or `no_show`. `reopen` returns it to `scheduled` with a grace window (default 15 min from now) and queues a new job. `reschedule` goes through module 05. Cabin is rebooked or a conflict is flagged. Audit stores before/after. Notifies panel, candidate, Scheduler. Default limit one override per interview; Admin can exceed with a second reason.
- Online rounds: same rule using join time (proposed, confirm with product).
- If the whole panel is absent, the candidate is not discarded (see module 07).
- The threshold comes from the interview snapshot, so later setting changes do not move existing deadlines unless "apply to upcoming" re-queues them.

## 6. Screens
- **Discard & override queue:** table (candidate, round, scheduled time, threshold, discarded at, source, arrival attempts, status); filters; row actions Reopen, Reschedule; conflict badge for offline-sync items.
- **Override dialog:** impact (cabin and panel availability), required reason, choice reopen/reschedule, confirm.
- **Gatekeeper blocked card:** red "Discarded: contact the Scheduler" with contact.
- **Interview detail banner:** "Discarded at hh:mm (no check-in within 15 min)" with override button for permitted roles.

## 7. Workflows
Schedule → job queued → `run_at` → check-in exists? skip : discard → release cabin → notify → candidate status discarded. Override → reopen or reschedule → job re-queued. Restart → sweeper catches overdue interviews.

## 8. Events
`interview.discarded_late`, `discard.skipped`, `discard.overridden`, `discard.job_failed` (ops alert), `discard.sync_conflict`.

## 9. Edge cases & errors
`OVERRIDE_REASON_REQUIRED` 422, `NOT_DISCARDED` 422, `OVERRIDE_LIMIT` 422, `CABIN_UNAVAILABLE` on reopen (choose another slot). Worker crash mid-run: transaction rolls back, retry with backoff (3 attempts, then alert; sweeper still covers). Duplicate workers: row lock plus unique job key. Reschedule inside the threshold window: old job cancelled before it runs. Clock drift: workers use database `now()`.

## 10. Non-functional
Discard runs within 60 s of the deadline (p99). At-least-once delivery with exactly-once effect. Survives restarts and deploys. Handles 500 queued jobs for a drive day. Job metrics and failure alerts.

## 11. Test scenarios
1 no check-in → discarded at +15 min, cabin freed, three notifications; 2 check-in at +14:59 prevents discard; 3 check-in at +15:01 blocked; 4 job executed twice has one effect; 5 worker killed before run, restart, sweeper discards; 6 reschedule cancels old job; 7 override needs a reason and is audited; 8 panel absent does not discard the candidate; 9 offline scan within threshold syncing late creates a conflict item.
