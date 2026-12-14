# 11 Dashboards & Reports: Detailed Spec
Conventions: [SPEC-CONVENTIONS.md](../../SPEC-CONVENTIONS.md). Requirements: [README.md](README.md).

## 1. Scope
In (P1): live operations dashboard per role; standard reports with filters and CSV export. Out: custom report builder, BI integrations (P2).

## 2. Actors & permissions
`dashboard.view` (all staff, content by role), `report.view` (Admin, Scheduler, Hiring Manager limited), `report.export`.

## 3. Data model
Read models (materialised views or projection tables): **interview_facts** (interview, candidate, job, drive, round, panel ids, status, scheduled/arrived/started/ended/exit times, delay_min, late_min, discard flag, cabin_id, feedback_turnaround_min, decision, decided_at), **cabin_usage_hourly**, **panel_load_daily**, **funnel**. Updated from events in near real time plus a nightly full rebuild.
**report_exports**: id, user_id, report_key, filters, status, file_key, created_at, expires_at.

## 4. API
| Method & path | Permission |
|---|---|
| GET /dashboard/today?drive_id | dashboard.view: tiles and lists by role |
| GET /dashboard/stream | SSE of status, check-in and cabin changes |
| GET /reports/:key?from&to&drive_id&job_id&round&panel_id | report.view |
| POST /reports/:key/export | report.export: async CSV, returns export id |
| GET /exports/:id | status and signed download URL |

Report keys: `no-show-discard-rate`, `time-to-hire`, `panel-load`, `cabin-usage`, `average-delay`, `feedback-turnaround`, `drive-funnel`, `late-panel`.

## 5. Rules & validation
- **Discard rate** = discarded_late ÷ interviews scheduled (excluding cancelled and rescheduled). **No-show rate** = no_show ÷ scheduled. **Time-to-hire** = application created → final `select` decision (median and p90). **Panel load** = interviews and hours per panelist per day. **Cabin utilisation** = in-use minutes ÷ available minutes within working hours. **Average delay** = actual start − scheduled start for started interviews. **Feedback turnaround** = submitted_at − interview end.
- Date range max 366 days; default last 30 days; grouped in the user's timezone.
- Scope: Scheduler sees assigned drives; Hiring Manager sees own jobs; Panel sees personal stats only; candidate PII masked in exports unless `candidate.pii.read`.
- Exports: up to 100k rows inline, larger async; files expire after 24 h; every export is audited with its filters.
- Dashboard content by role. Scheduler/Admin: status counts, next-2-hours timeline, waiting candidates with wait time, cabin occupancy, late panel members, upcoming discard deadlines, pending overrides, unanswered availability requests. Gatekeeper: arrivals. Cabin Manager: live board. Hiring Manager: decisions pending, summaries ready. Panel: my schedule and pending feedback.

## 6. Screens
- **Today dashboard:** tiles (Scheduled, Arrived, In interview, Completed, Discarded, No-show), live list with search, cabin occupancy bar, alerts panel, drive selector, "last updated" stamp, SSE updates.
- **Reports:** report list, filter bar, chart plus table, export button, definition tooltip, empty state.

## 7. Workflows
Event published → projector updates read models → SSE push. Export: request → job → streamed CSV → notification when ready.

## 8. Events
Consumes interview, attendance, cabin, feedback and decision events. Emits `export.ready`.

## 9. Edge cases & errors
`RANGE_TOO_LARGE` 422, `EXPORT_NOT_READY` 409, `FORBIDDEN_SCOPE` 403. Empty drive shows an empty state. Late events reconcile in the nightly rebuild. Day boundaries use org timezone.

## 10. Non-functional
Dashboard refresh within 5 s of an event; report p95 < 3 s for 100k interviews; SSE reconnects with backoff; export streaming is memory-safe.

## 11. Test scenarios
1 totals equal list counts for the same filter; 2 discard rate excludes cancelled; 3 Hiring Manager cannot see other jobs; 4 export masks PII for a role without permission; 5 dashboard updates within 5 s of check-in; 6 time-to-hire median correct across rounds.
