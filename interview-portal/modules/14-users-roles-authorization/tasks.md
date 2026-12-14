# 14 Users, Roles & Authorization: Tasks
Plan: [plan.md](plan.md) · Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md).

## Catalog and database
- [ ] T-RBAC-01 (M) Permission catalog in `packages/shared` (all keys from spec section 3) with descriptions and grouping; export types
- [ ] T-RBAC-02 (M) Migrations: users, roles, permissions, role_permissions, user_roles, scope_grants, role_version; seed permissions from catalog; seed 8 system roles — tests RBAC-020
- [ ] T-RBAC-03 (S) CI check: catalog equals seeded permissions
## Enforcement
- [ ] T-RBAC-04 (L) `PermissionGuard`, `@RequirePermission`, `@Public`, scope resolvers (own interview, own candidate, drive, job); denied-attempt logging — tests RBAC-040..048
- [ ] T-RBAC-05 (M) Permission cache (Redis, keyed by user and role version) plus invalidation; `/me` endpoint with effective permissions and scopes — tests RBAC-050..053
- [ ] T-RBAC-06 (M) Generate role × endpoint authorization matrix test from the catalog and route metadata (deps: T-PLAT-11)
## User management
- [ ] T-RBAC-07 (M) Users API: list/filter, invite/resend/revoke, get/patch, activate/deactivate with reason — tests RBAC-001..010
- [ ] T-RBAC-08 (M) Role assignment API with guard rails (last Super Admin, no self-escalation, privilege ceiling, candidate-only role) — tests RBAC-030..034
- [ ] T-RBAC-09 (M) Deactivation orchestration: revoke sessions, emit `user.deactivated`, consumer in scheduling flags interviews `panel_unavailable` (deps: module 05) — tests RBAC-009
- [ ] T-RBAC-10 (S) Force revoke sessions endpoint (`session.revoke`) — tests RBAC-051
## Roles
- [ ] T-RBAC-11 (M) Roles API: create/patch/delete custom roles, permission set replace with diff, system roles locked, in-use check, version conflict — tests RBAC-020..027
- [ ] T-RBAC-12 (S) Audit entries for user/role/permission changes with before/after — tests RBAC-060
## Frontend
- [ ] T-RBAC-13 (M) Users list and invite dialog; user detail with role editor and status actions
- [ ] T-RBAC-14 (M) Roles list and role editor (permission matrix grouped by resource, search, diff dialog) — tests RBAC-027/063
- [ ] T-RBAC-15 (S) Permission hook, route guard component, menu filtering, 403 page, refetch `/me` on 403 — tests RBAC-052
## Quality
- [ ] T-RBAC-16 (M) Integration tests for P0/P1 cases; ownership-scope tests for panel/candidate/HM — tests RBAC-042/043/046
- [ ] T-RBAC-17 (S) Performance check: permission lookup < 5 ms cached, users list at 10k — tests RBAC-061/062
