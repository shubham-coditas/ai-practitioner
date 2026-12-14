# 13 Audit & Settings: Test Cases
Spec: [spec.md](spec.md). Type: F=functional, N=negative, S=security, E=edge, NF=non-functional. Priority: P0/P1/P2.

## Audit log
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| AUD-001 | Status change audited | Interview exists | Change status via API | Row with actor, role, action, entity, before/after, source, request_id | F | P0 |
| AUD-002 | Override audited with reason | Discarded interview | Override | Entry contains reason and previous state | F | P0 |
| AUD-003 | Role/permission change audited | Role | Edit permissions | Before/after diff stored | F | P0 |
| AUD-004 | Login failures and lockouts recorded | None | Fail login 5 times | Failure and lock entries | F | P1 |
| AUD-005 | Export and PII view recorded | Candidate with PII | Export list, open resume | Both audited | F | P1 |
| AUD-006 | Append-only enforced at DB | DB access | Attempt UPDATE/DELETE with app role | Permission denied | S | P0 |
| AUD-007 | Audit write failure rolls back change | Force audit insert error | Make change | Business change not committed, error returned | E | P0 |
| AUD-008 | System actor recorded | Discard job runs | Check entry | actor_type system, source system | F | P1 |
| AUD-009 | Secrets never stored | Password change, token events | Inspect rows | No passwords/tokens in before/after | S | P0 |
| AUD-010 | PII masking in audit view | Role without PII permission | View entries | Emails/phones partially masked | S | P1 |
| AUD-011 | Search and filters | 100k rows | Filter by entity, actor, action, date, text | Correct, paged by cursor | F | P1 |
| AUD-012 | Access control | Scheduler | GET /audit-logs | 403; Super Admin 200 | S | P0 |
| AUD-013 | Large export async | 200k rows | Export | Async job, notified, file expires; export audited | F | P2 |
| AUD-014 | Query performance | 10M rows, 30-day range | Query | p95 < 500 ms | NF | P2 |
| AUD-015 | Retention purge logged | Rows past retention | Run job | Purged by privileged job; run recorded | F | P2 |
| AUD-016 | Audit overhead | Load test | Compare with/without | < 5 ms added per write | NF | P2 |

## Settings
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| SET-001 | Defaults returned | Fresh org | GET effective settings | late 15, buffer 10, panel alert 5, early 60, grid 15, hold 10 | F | P0 |
| SET-002 | Resolution order | Org=15, drive=20, round=10 | GET effective with drive and round | 10 (round > drive > org > default) | F | P0 |
| SET-003 | Drive override only for that drive | Override on D1 | Read for D2 | Org value | F | P0 |
| SET-004 | Validation ranges | Super Admin | Set late threshold 0, 121, "abc" | 422 `SETTING_INVALID` | N | P0 |
| SET-005 | Unknown key | Super Admin | PUT /settings/foo | 404 `UNKNOWN_KEY` | N | P1 |
| SET-006 | Versioning and history | Setting changed twice | GET history | Two versions with who/when | F | P1 |
| SET-007 | Optimistic concurrency | Two admins | Save stale version | 409 `VERSION_CONFLICT` | E | P1 |
| SET-008 | Existing interviews keep snapshot | Interview created with threshold 15 | Change org to 20 | Interview still 15 | F | P0 |
| SET-009 | Apply to upcoming | 10 upcoming interviews | Confirm "apply to upcoming" | Count shown first; threshold updated; discard jobs re-queued; audited | F | P1 |
| SET-010 | Permissions | Admin / Scheduler | Org-level change by Admin; any change by Scheduler | Admin org-level 403, drive-level allowed; Scheduler 403 | S | P0 |
| SET-011 | Remove override | Drive override | DELETE override | Falls back to org value | F | P1 |
| SET-012 | Working hours and timezone | Set 09–18 IST | Slot finder / validations | Respect them; timezone change affects future only | F | P1 |
| SET-013 | Cache invalidation | Setting cached | Change value | New value effective < 5 s across instances | E | P1 |
| SET-014 | Settings change audited and event emitted | Change | Check audit and `settings.changed` | Both present | F | P1 |

## Retention
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| RET-001 | Candidate anonymisation | Decision older than N months | Run retention job | Name/contact removed, resume deleted, history retained | F | P1 |
| RET-002 | Legal hold | Candidate on hold | Run job | Skipped | E | P1 |
| RET-003 | Anonymised candidate not matched as duplicate | Anonymised record | Import same email | New candidate allowed | E | P2 |

## UI
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| AUD-UI-001 | Diff drawer | Open an audit row | Before/after JSON diff readable | F | P2 |
| SET-UI-001 | Scope badge and impact text | Open settings | Shows source scope, "override for drive" link, impact text on save | F | P2 |
| SET-UI-002 | Accessibility | Keyboard and screen reader | Forms and tables operable | NF | P2 |
