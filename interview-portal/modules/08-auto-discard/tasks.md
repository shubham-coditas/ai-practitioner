# 08 Auto-Discard: Tasks
Plan: [plan.md](plan.md) · Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md).

## Database and queueing (start in M2 with scheduling)
- [ ] T-DIS-01 (M) Migrations: discard_jobs (unique interview+version), discard_overrides
- [ ] T-DIS-02 (M) `DiscardJobService.schedule/cancel/requeue` called inside scheduling transactions; BullMQ enqueue after commit — tests DIS-001..007
## Execution
- [ ] T-DIS-03 (L) `execute_discard` transaction: lock, verify version/status, check attendance, discard or skip, release cabin, update application, audit, events; idempotent — tests DIS-010..020
- [ ] T-DIS-04 (M) Race handling with check-in via compare-and-set; panel-absent branch hands off to `panel_unavailable` — tests DIS-018/019
- [ ] T-DIS-05 (M) Retry/backoff and failure alert (`discard.job_failed`) — tests DIS-022
- [ ] T-DIS-06 (M) Sweeper (every minute and at startup), manual sweep endpoint — tests DIS-030..035
- [ ] T-DIS-07 (S) Notifications for discard (panel, Scheduler, candidate) through outbox events — tests DIS-023, NTF-004
## Override
- [ ] T-DIS-08 (L) Override service: reopen (grace window, new job, rebook), reschedule delegation, reason validation, per-interview limit, offline-sync conflict source — tests DIS-040..049
- [ ] T-DIS-09 (S) Permissions (`discard.view`, `discard.override`; org setting for Scheduler) and audit — tests DIS-046/047
## Frontend
- [ ] T-DIS-10 (M) Discard & override queue (filters, conflict badge, actions) — tests DIS-050
- [ ] T-DIS-11 (M) Override dialog with impact preview and required reason — tests DIS-053
- [ ] T-DIS-12 (S) Blocked verdict card and interview-detail banner — tests DIS-051/052
## Quality
- [ ] T-DIS-13 (L) Fake-clock boundary tests (+14:59, +15:00, +15:01) and race tests — tests DIS-012/013/018
- [ ] T-DIS-14 (M) Chaos tests: kill worker, flush Redis, rolling deploy — tests DIS-030/031/035 (links T-X-04)
- [ ] T-DIS-15 (M) Load test: 500 queued jobs, timing accuracy p99 < 60 s — tests DIS-021
- [ ] T-DIS-16 (S) Runbook: stuck or failed discard jobs, manual sweep
