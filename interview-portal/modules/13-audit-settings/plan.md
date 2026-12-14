# 13 Audit & Settings: Delivery Plan
Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md) · Tasks: [tasks.md](tasks.md) · Master plan: [../../plan.md](../../plan.md)
**Milestone:** M0 core (audit writer, settings resolver), UI and retention in M1/M5 · **Depends on:** kernel, 14 · **Blocks:** every state-changing module

## Approach
- **AuditService** is called inside the business transaction (`audit.record(tx, {...})`), so a failed audit write rolls back the change. Request context (actor, role, ip, request id, source) comes from an async-local-storage context set by middleware.
- `audit_log` is **append-only by privilege**: the application database role has INSERT and SELECT only; a separate maintenance role runs the retention purge. Monthly range partitions (created by a scheduled job) keep queries fast; optional hash chain column reserved for phase 2.
- Sensitive fields are filtered through a serializer allow-list per entity so secrets never enter `before/after`; PII is masked for viewers without permission.
- **Settings**: typed registry in `packages/shared` (key, type, range, default, allowed scopes, who may edit, description, impact text). `SettingsService.effective(key, {roundId, driveId})` resolves round > drive > org > default with a short-lived cache invalidated by the `settings.changed` event.
- **Snapshotting:** modules read effective values once when they create an interview and store them on it (late threshold, buffer, duration, mode). "Apply to upcoming" is a separate explicit operation that lists affected interviews first and re-queues discard jobs through module 08.
- **Retention:** BullMQ scheduled job anonymises candidates (module 03 exposes the operation), purges audit rows beyond retention through the maintenance role, and writes its own run record. Legal hold flag respected.

## Frontend
Audit log page (filters, table, diff drawer, async export), settings page (grouped sections, scope badges, history, impact confirm), drive override component reused inside module 02.

## Data and migrations
`audit_log` (partitioned), `settings`, `settings_history`; DB role grants; partition-maintenance job.

## Risks
| Risk | Mitigation |
|---|---|
| Audit slows writes | Narrow rows, partitioned, indexed on three access paths; benchmark AUD-016 |
| Secrets or PII leaked into audit | Allow-list serializers and tests AUD-009/010 |
| Setting change surprises existing interviews | Snapshot rule and explicit apply-to-upcoming flow (SET-008/009) |

## Definition of done
Audit coverage list (every state change in the specs) checked off; P0/P1 cases automated; role grants verified in a migration test; retention job dry-run mode proven on staging data.
