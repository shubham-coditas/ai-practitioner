# 14 Users, Roles & Authorization: Delivery Plan
Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md) · Tasks: [tasks.md](tasks.md) · Master plan: [../../plan.md](../../plan.md)
**Milestone:** M0 (weeks 2–4) · **Depends on:** 01 (tokens), kernel, audit writer · **Blocks:** every module's authorization

## Approach
- The **permission catalog lives in `packages/shared`** (single source for API guards, frontend menus and tests). A migration seeds the `permissions` table from it; a CI check fails if the catalog and the database seed diverge.
- `PermissionGuard` with `@RequirePermission('interview.create')` and optional `@Scope(resolver)` for ownership and drive/job scoping. Deny by default: a route without a decorator or an explicit `@Public()` fails the route-policy test (T-PLAT-11).
- Effective permissions are the union of the user's roles, cached in Redis keyed by `(user_id, role_version)`; any role or assignment change bumps the version, so the cache invalidates itself. Tokens carry `rv`; a mismatch forces a lightweight refresh.
- Seed the 8 system roles with their permission sets in a migration (idempotent, re-runnable on upgrades without overwriting custom roles).
- Guard rails live in the service layer, not the controller (last Super Admin, self-escalation, privilege ceiling, candidate users limited to the candidate role).
- Deactivation orchestrates: revoke sessions (module 01), flag future interviews `panel_unavailable` through an event consumed by scheduling (module 05), notify Schedulers (module 12).

## Frontend
Users list, invite dialog, user detail with role editor, roles list, role editor (permission matrix with diff dialog), 403 page. Menu and route guards read permissions from `/me`.

## Data and migrations
`users`, `roles`, `permissions`, `role_permissions`, `user_roles`, `scope_grants`, role-version counter; shared `invites` table with module 01.

## Risks
| Risk | Mitigation |
|---|---|
| A route forgets a permission | Route-policy CI test; deny-by-default guard |
| Permission catalog drift between code and DB | Seed-from-catalog migration and CI diff check |
| Stale permissions after change | Role version in cache key and token claim |
| Over-broad custom roles | Permission descriptions, diff-before-save, audit |

## Definition of done
All P0/P1 test cases automated; authorization matrix test (role × endpoint) generated from the catalog passes; audit entries for every role/user change; documentation of the catalog for admins.
