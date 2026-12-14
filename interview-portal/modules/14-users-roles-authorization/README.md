# 14 Users, Roles & Authorization (RBAC)

**Purpose:** who exists, which roles they hold, and what each role may do. Enforced server-side on every request.

## Roles
| Role | Key permissions (examples) |
|---|---|
| Super Admin | all, `org.settings`, `role.manage`, `audit.view` |
| Admin / HR Manager | `drive.manage`, `job.manage`, `user.manage`, `report.view`, `discard.override`, `feedback.view_all` |
| Scheduler | `candidate.manage`, `availability.request`, `interview.create/reschedule/cancel`, `cabin.request`, `discard.override` |
| Interview Panel | `availability.own`, `interview.view_own`, `checkin.self`, `interview.start/end`, `feedback.submit` |
| Candidate | `availability.submit`, `interview.view_own`, `checkin.self` |
| Gatekeeper | `checkin.mark`, `arrivals.view`, `noshow.mark` |
| Cabin Manager | `cabin.manage`, `booking.approve`, `cabin.block` |
| Hiring Manager / Reviewer | `feedback.view`, `summary.view`, `decision.make` |

## Functional requirements
- FR1 User management: invite by email, resend/revoke invite, activate/deactivate (soft), edit profile, assign multiple roles, search/filter.
- FR2 Permission-based RBAC: permission = `resource.action`; role = bundle; custom roles allowed; system roles locked.
- FR3 Permission matrix screen: view/edit a role's permissions (Super Admin), with change diff and confirm.
- FR4 Ownership scoping: panel sees own interviews; candidate own data; Scheduler limited to assigned drives (optional); Hiring Manager limited to assigned jobs.
- FR5 Central policy check: one authorization layer used by every API route (deny by default); UI hides actions but is never the control.
- FR6 Frontend gets the user's permission list at login to drive menus and route guards.
- FR7 Role/permission changes apply on next token refresh; Super Admin can force-revoke sessions.
- FR8 Candidate "users" are created from candidates (module 03) and hold only the Candidate role.
- FR9 Guard rails: cannot remove the last Super Admin; cannot self-escalate; deactivating a panel member flags their future interviews (`PanelUnavailable`).
- FR10 Delegation (phase 2): temporary role grant with end date.

## Data
User, Role, Permission, UserRole, RolePermission, Invite, ScopeGrant(user, drive/job).

## Events
`user.invited`, `user.deactivated`, `role.changed`, `permission.changed` (all audited).

## Pages
Users list, User detail/edit, Invite user, Roles list, Role editor (permission matrix), Access denied (403).

## Acceptance criteria
- Direct API call without the permission returns 403 regardless of UI.
- A panel member cannot fetch another panel member's interview by id.
- Role change is visible in the audit log with before/after.

## Open questions
- Is scoping by drive/job needed in phase 1? Approval workflow for role changes?

**Detailed spec:** [spec.md](spec.md)
**Test cases:** [test-cases.md](test-cases.md)
**Plan:** [plan.md](plan.md) · **Tasks:** [tasks.md](tasks.md)
