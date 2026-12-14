# 13 Audit & Settings

**Purpose:** accountability and central configuration.

## Audit
- FR1 Log every status change, override, permission/role change, login failure, export and PII view.
- FR2 Fields: who, role, when (UTC), action, entity, before/after, reason, source (web/mobile/system), IP.
- FR3 Append-only; searchable by entity, user, date; export for Super Admin.
- FR4 Retention policy configurable.

## Settings
| Setting | Default | Scope |
|---|---|---|
| Late threshold | 15 min | org, drive |
| Cabin buffer | 10 min | org, drive, round |
| Panel late alert | 5 min | org |
| Early check-in window | 60 min | org |
| Working hours / timezone | 09:00–18:00 | org |
| Feedback required before checkout | on | org, round |
| Feedback edit window | 30 min | org |
| Slot grid / proposal hold | 15 min / 10 min | org |
| Data retention (candidates) | TBD | org |
| Notification templates, quiet hours | n/a | org |

## Rules
- Resolution order: round > drive > org > system default.
- Settings changes are audited and versioned; interviews snapshot the values they were created with.
- Only Super Admin edits settings; Admin edits drive-level overrides.

## Acceptance criteria
- Audit entries cannot be edited or deleted via the API.
- Changing the late threshold affects only interviews created afterward (and re-queues only on explicit request).

## Open questions
- Retention duration, audit export format, who can view PII-access logs?

## Pages
Audit log (search, export), Org/drive settings.

Routes and roles: see [PAGES.md](../../PAGES.md).

**Detailed spec:** [spec.md](spec.md)
**Test cases:** [test-cases.md](test-cases.md)
**Plan:** [plan.md](plan.md) · **Tasks:** [tasks.md](tasks.md)
