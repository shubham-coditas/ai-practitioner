# 13 Audit & Settings: Detailed Spec
Conventions: [SPEC-CONVENTIONS.md](../../SPEC-CONVENTIONS.md). Requirements: [README.md](README.md).

## 1. Scope
In (P1): append-only audit log, settings store with org/drive/round scopes, versioning and snapshotting, retention config. Out: external SIEM export (P2).

## 2. Actors & permissions
`audit.view` (Super Admin), `settings.read` (Admin+), `settings.manage` (Super Admin org-level; Admin drive-level).

## 3. Data model
**audit_log** (append-only, no UPDATE/DELETE grants): id, org_id, occurred_at, actor_id, actor_role, actor_type enum(user, system, candidate, kiosk), action (e.g. `interview.status_changed`), entity_type, entity_id, before jsonb, after jsonb, reason text, source enum(web, mobile, api, system), ip, request_id. Indexes: (entity_type, entity_id, occurred_at), (actor_id, occurred_at), (action, occurred_at). Optional hash chain column `prev_hash` for tamper evidence (P2).
**settings**: id, org_id, key, scope_type enum(org, drive, round), scope_id, value jsonb, version int, updated_by, updated_at; unique(org_id, key, scope_type, scope_id).
**settings_history**: setting_id, version, value, changed_by, changed_at.
**Setting keys (default):** `late_threshold_min`=15, `cabin_buffer_min`=10, `panel_late_alert_min`=5, `early_checkin_min`=60, `working_hours` {days, start, end}, `timezone`, `feedback_required_before_checkout`=true, `feedback_edit_window_min`=30, `slot_grid_min`=15, `slot_hold_min`=10, `candidate_retention_months`, `audit_retention_months`, `availability_link_ttl_hours`=72.

## 4. API
| Method & path | Permission | Notes |
|---|---|---|
| GET /audit-logs | audit.view | filters: entity_type, entity_id, actor_id, action, from, to, q; cursor paging |
| GET /audit-logs/export | audit.view | CSV, async job for >50k rows; export itself is audited |
| GET /settings?scope_type&scope_id | settings.read | returns effective values with source scope |
| GET /settings/:key/effective?drive_id&round_id | settings.read | resolution round > drive > org > default |
| PUT /settings/:key | settings.manage | {scope_type, scope_id, value, version} |
| GET /settings/:key/history | settings.read | |
| DELETE /settings/:key?scope... | settings.manage | removes override |

## 5. Rules & validation
- Resolution: round > drive > org > system default. Types and ranges validated per key (e.g. late_threshold 1–120 min).
- Interviews snapshot `late_threshold_min`, `buffer`, `duration`, `mode` at creation; changing a setting never alters existing interviews unless "apply to upcoming" is chosen explicitly (which re-queues discard jobs, audited).
- Audit writes happen in the same DB transaction as the change; failure to write aborts the change.
- Sensitive values (tokens, passwords) never stored in before/after; PII fields masked (email partially) unless permitted.
- Audit rows immutable: DB role has INSERT/SELECT only; retention purge by a separate privileged job, itself logged.
- Candidate data retention job anonymises candidates older than N months after final decision.

## 6. Screens
- **Audit log:** filter bar, table (time, actor, action, entity link, reason), row drawer with before/after JSON diff, export button.
- **Settings:** grouped sections (Check-in rules, Cabins, Feedback, Working hours, Retention); each shows value, scope badge, "override for drive" link; save with confirm showing impact text; history drawer.
- **Drive overrides:** inside drive detail (module 02) using same component.

## 7. Workflows
Change setting → validate → write version + history + audit → emit `settings.changed` → caches invalidated. Apply-to-upcoming → list affected interviews (count) → confirm → bulk update + re-queue jobs.

## 8. Events
`settings.changed`, `audit.exported`, `retention.run_completed`.

## 9. Edge cases & errors
`SETTING_INVALID` 422, `VERSION_CONFLICT` 409, `UNKNOWN_KEY` 404. Clock changes of org timezone affect only future computations. Audit export huge → async with notification.

## 10. Non-functional
Audit write overhead < 5 ms; audit query p95 < 500 ms for 30-day range at 10M rows (partition by month). Settings read cached with invalidation. Retention default audit 7 years (confirm).

## 11. Test scenarios
1 every status change produces an audit row with actor and reason; 2 audit rows cannot be updated or deleted; 3 round override beats org value; 4 changing threshold leaves existing interviews untouched; 5 export is audited; 6 failed audit write rolls back the business change.
