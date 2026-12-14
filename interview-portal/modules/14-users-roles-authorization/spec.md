# 14 Users, Roles & Authorization: Detailed Spec
Conventions: [SPEC-CONVENTIONS.md](../../SPEC-CONVENTIONS.md). Requirements: [README.md](README.md).

## 1. Scope
In (P1): users, invites, roles, permissions, user-role assignment, ownership scoping, authorization middleware, permission catalog, session force-revoke. Out (P2): delegation with expiry, approval workflow for role changes.

## 2. Actors & permissions
`user.read`, `user.manage` (Admin, Super Admin), `role.read`, `role.manage` (Super Admin only), `session.revoke` (Super Admin).

## 3. Data model
**users**: id, org_id, email (unique per org, citext), full_name, phone, status enum(invited, active, deactivated), timezone, photo_url, last_login_at, deactivated_at, deactivated_by, candidate_id? (links candidate users).
**roles**: id, org_id, key (unique), name, description, is_system bool, mfa_required bool.
**permissions**: key pk (e.g. `interview.create`), resource, action, description (seeded, code-owned).
**role_permissions**: role_id, permission_key.
**user_roles**: user_id, role_id, granted_by, granted_at.
**scope_grants** (optional P1): user_id, scope_type enum(drive, job), scope_id.
**Seeded roles:** super_admin, admin, scheduler, panel, candidate, gatekeeper, cabin_manager, hiring_manager.
**Permission catalog (initial):** user.read/manage, role.read/manage, job.read/manage, drive.read/manage, candidate.read/manage/import, availability.own/request/read, interview.read/read_own/create/reschedule/cancel/start/end, cabin.read/manage/block/request, booking.approve, checkin.mark/self, arrivals.view, noshow.mark, discard.override/view, feedback.submit/view/view_all/manage_forms, summary.view/regenerate, decision.make, report.view/export, audit.view, settings.read/manage, notification.template.manage, device.manage.

## 4. API
| Method & path | Permission | Notes |
|---|---|---|
| GET /users | user.read | filters: status, role, q |
| POST /users/invite | user.manage | {email, full_name, role_ids[]} → 201; duplicate email 409 |
| POST /users/:id/resend-invite, DELETE /invites/:id | user.manage | |
| GET/PATCH /users/:id | user.read / user.manage | PATCH name, phone, timezone |
| PUT /users/:id/roles | user.manage | full replacement list; guard rails apply |
| POST /users/:id/deactivate, /activate | user.manage | deactivate requires reason; revokes sessions |
| POST /users/:id/revoke-sessions | session.revoke | |
| GET /roles, GET /roles/:id | role.read | includes permissions |
| POST /roles, PATCH /roles/:id, DELETE /roles/:id | role.manage | system roles not editable/deletable; delete blocked if assigned |
| PUT /roles/:id/permissions | role.manage | {permission_keys[]} returns diff |
| GET /permissions | role.read | catalog grouped by resource |
| GET /me | auth | profile + roles + effective permissions + scopes |

## 5. Rules & validation
- Effective permissions = union of all role permissions; deny by default.
- Authorization layer: decorator/middleware `requires(permission, scope?)`; resource-level checks (e.g. interview.read_own verifies the user is on the panel); returns 403 `FORBIDDEN` and logs denied attempts (rate-limited).
- Guard rails: cannot deactivate self; cannot remove last active super_admin (422 `LAST_SUPER_ADMIN`); only super_admin can grant super_admin or role.manage; Admin cannot edit users with higher privilege.
- Email lowercased, unique per org; invite valid 7 days.
- Deactivating a panel member: list future interviews → mark `PanelUnavailable` and alert Schedulers (module 05); confirm dialog shows count.
- Candidate users are auto-created (module 03) with role candidate only; cannot be given staff roles.
- Role change applies on next refresh (≤15 min), or immediately if `revoke-sessions` is used.

## 6. Screens
- **Users list:** columns name, email, roles (chips), status, last login; filters; "Invite user".
- **Invite dialog:** email, name, roles multi-select; shows pending invites with resend/revoke.
- **User detail:** profile, roles editor, status actions, recent activity (from audit), sessions.
- **Roles list:** name, #permissions, #users, system badge.
- **Role editor:** permission matrix grouped by resource with checkboxes, search, "unsaved changes" diff dialog before save.
- **Access denied (403):** message and link to home.

## 7. Workflows
Invite → email token (module 01) → accept → status active. Role edit → diff preview → confirm → saved + audit (before/after) → event. Deactivate → reason → revoke tokens → flag future interviews.

## 8. Events
`user.invited|activated|deactivated`, `role.created|updated|deleted`, `user.roles_changed`, `permission.denied` (sampled).

## 9. Edge cases & errors
`EMAIL_EXISTS` 409, `ROLE_IN_USE` 422, `SYSTEM_ROLE_LOCKED` 422, `LAST_SUPER_ADMIN` 422, `PRIVILEGE_ESCALATION` 403, `INVITE_EXPIRED` 410. Concurrent role edits use `version`. Removing a permission from a role used by the current user takes effect on refresh, UI handles 403 by refetching `/me`.

## 10. Non-functional
Permission check < 5 ms (cached per token/version, invalidated on role change). Role/permission change audited. List users p95 < 300 ms at 10k users.

## 11. Test scenarios
1 panel cannot read another panel's interview (403 even by id); 2 custom role with only `report.view` sees only reports; 3 last super_admin cannot be removed; 4 admin cannot grant super_admin; 5 deactivate panel member flags future interviews; 6 UI hides menu but API still 403; 7 role edit diff recorded in audit; 8 candidate user cannot get staff role.
