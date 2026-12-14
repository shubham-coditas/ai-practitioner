# 11 Dashboards & Reports: Tasks
Plan: [plan.md](plan.md) · Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md).

## Read models
- [ ] T-DSH-01 (M) Migrations/views: interview_facts, cabin_usage_hourly, panel_load_daily, funnel, report_exports; indexes
- [ ] T-DSH-02 (L) Projector consuming outbox events (interview, attendance, cabin, feedback, decision) with idempotent upserts — tests DSH-012
- [ ] T-DSH-03 (M) Nightly full rebuild and drift check — tests DSH-042
## Dashboard
- [ ] T-DSH-04 (L) `/dashboard/today` API (tiles, waiting, late panel, discard deadlines, pending overrides, unanswered availability requests) with role composition and scope — tests DSH-001, 004..011
- [ ] T-DSH-05 (M) Dashboard SSE stream with delta payloads and resync — tests DSH-002/003
## Reports
- [ ] T-RPT-01 (M) Metric definitions and query modules: discard/no-show rate, time-to-hire — tests RPT-001..003
- [ ] T-RPT-02 (M) Panel load, cabin utilisation, average delay, feedback turnaround, drive funnel, late panel — tests RPT-004..009
- [ ] T-RPT-03 (M) Filters, range limit, timezone day boundaries, scope enforcement — tests RPT-020..026
- [ ] T-RPT-04 (M) Reconciliation tests (report totals equal list endpoints) — tests RPT-010
- [ ] T-RPT-05 (M) Export jobs: streaming CSV, masking, injection neutralisation, signed expiring URLs, audit — tests RPT-030..037
## Frontend
- [ ] T-DSH-06 (L) Today dashboard UI (tiles, live list, cabin occupancy bar, alerts, drive selector, "last updated")
- [ ] T-DSH-07 (S) Role-specific home blocks for Gatekeeper, Cabin Manager, Hiring Manager, Panel
- [ ] T-RPT-06 (L) Reports UI: report list, filter bar, Recharts chart with accessible table alternative, definition tooltips, export — tests DSH-043/044
## Quality
- [ ] T-DSH-08 (M) Load tests: 500 candidates and 100 viewers; report performance on 100k interviews — tests DSH-040/041
