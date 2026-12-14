# 13 Audit & Settings: Tasks
Plan: [plan.md](plan.md) · Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md).

## Audit
- [ ] T-AUD-01 (M) Migration: partitioned `audit_log`, indexes, DB roles and grants (INSERT/SELECT only for app role); partition-creation job — tests AUD-006
- [ ] T-AUD-02 (M) Request context (async local storage): actor, role, ip, source, request id; system and candidate/kiosk actor types
- [ ] T-AUD-03 (M) `AuditService.record(tx, ...)` with entity serializers (allow-list, PII masking, no secrets) — tests AUD-001..003, 008..010
- [ ] T-AUD-04 (S) Rollback-on-audit-failure behaviour and test — tests AUD-007
- [ ] T-AUD-05 (M) Audit query API with cursor paging, filters, text search; permission `audit.view` — tests AUD-011/012
- [ ] T-AUD-06 (M) Async CSV export job, self-audited, expiring download — tests AUD-005/013
- [ ] T-AUD-07 (S) Audit coverage checklist from specs (every status change, override, role change, login failure, export, PII view) wired by each module's tasks
## Settings
- [ ] T-SET-01 (M) Settings registry in `packages/shared` (keys, types, ranges, defaults, scopes, impact text)
- [ ] T-SET-02 (M) Migrations: `settings`, `settings_history`; seeded defaults — tests SET-001
- [ ] T-SET-03 (M) `SettingsService.effective()` with round > drive > org > default resolution and cache invalidation on `settings.changed` — tests SET-002/003/013
- [ ] T-SET-04 (M) Settings API: read, put with version check and validation, delete override, history; permissions (Super Admin org-level, Admin drive-level) — tests SET-004..007, 010, 011, 014
- [ ] T-SET-05 (M) Snapshot helper used by scheduling and "apply to upcoming" operation with impact count (integration with module 08) — tests SET-008/009
- [ ] T-SET-06 (S) Working-hours and timezone helpers shared with availability and validation — tests SET-012
## Retention
- [ ] T-RET-01 (M) Retention jobs: candidate anonymisation (calls module 03), audit purge via maintenance role, legal hold, dry-run mode, run records — tests RET-001..003
## Frontend
- [ ] T-AUD-08 (M) Audit log page with filter bar, table, diff drawer, export — tests AUD-UI-001
- [ ] T-SET-07 (M) Settings page (sections, scope badges, impact text, history drawer) and reusable drive-override component — tests SET-UI-001/002
## Quality
- [ ] T-AUD-09 (S) Benchmarks: audit overhead < 5 ms, query p95 < 500 ms on 10M rows — tests AUD-014/016
