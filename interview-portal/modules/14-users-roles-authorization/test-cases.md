# 14 Users, Roles & Authorization: Test Cases
Spec: [spec.md](spec.md). Type: F=functional, N=negative, S=security, E=edge, NF=non-functional. Priority: P0/P1/P2.

## User management
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| RBAC-001 | Invite user | Admin | POST /users/invite with email, name, roles | 201, status invited, email sent | F | P0 |
| RBAC-002 | Duplicate email | Existing user | Invite same email (any case) | 409 `EMAIL_EXISTS` | N | P0 |
| RBAC-003 | Resend and revoke invite | Pending invite | Resend, then revoke | New token works; revoked link rejected | F | P1 |
| RBAC-004 | Edit profile | Admin | PATCH name/phone/timezone | Saved, audited | F | P2 |
| RBAC-005 | Assign multiple roles | User | PUT roles [scheduler, panel] | Effective permissions are the union | F | P0 |
| RBAC-006 | Deactivate with reason | Active user | POST deactivate without reason / with | Without → 422; with → deactivated, sessions revoked | F | P0 |
| RBAC-007 | Deactivate self | Admin | Deactivate own account | Rejected | N | P0 |
| RBAC-008 | Reactivate user | Deactivated | POST activate | Active; can login | F | P1 |
| RBAC-009 | Deactivate panel member with future interviews | Panelist with 3 interviews | Deactivate (confirm dialog shows count 3) | Interviews flagged `panel_unavailable`, Schedulers notified | F | P0 |
| RBAC-010 | List filters and search | 50 users | Filter by role/status/q | Correct subset, paging works | F | P2 |

## Roles and permissions
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| RBAC-020 | Seeded roles exist | Fresh install | GET /roles | 8 system roles with expected permissions | F | P0 |
| RBAC-021 | Create custom role | Super Admin | POST role, PUT permissions | Role created, diff returned | F | P0 |
| RBAC-022 | System role locked | Super Admin | Edit/delete `scheduler` | 422 `SYSTEM_ROLE_LOCKED` | N | P0 |
| RBAC-023 | Delete role in use | Role assigned | DELETE | 422 `ROLE_IN_USE` | N | P1 |
| RBAC-024 | Admin cannot manage roles | Admin | PUT role permissions | 403 | S | P0 |
| RBAC-025 | Permission catalog | Any role.read | GET /permissions | Grouped list matches catalog | F | P2 |
| RBAC-026 | Concurrent role edits | Two editors | Save with stale version | 409 `VERSION_CONFLICT` | E | P1 |
| RBAC-027 | Permission matrix diff dialog | UI | Change 3 checkboxes, Save | Diff lists additions/removals before confirm | F | P2 |

## Guard rails
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| RBAC-030 | Last Super Admin protected | Remove role or deactivate the only Super Admin | 422 `LAST_SUPER_ADMIN` | N | P0 |
| RBAC-031 | Admin cannot grant Super Admin | Admin assigns super_admin | 403 `PRIVILEGE_ESCALATION` | S | P0 |
| RBAC-032 | User cannot edit own roles | User updates own roles | 403 | S | P0 |
| RBAC-033 | Admin cannot edit higher-privilege user | Admin edits a Super Admin | 403 | S | P0 |
| RBAC-034 | Candidate user cannot get staff role | Assign scheduler to candidate user | Rejected | N | P1 |

## Enforcement (API)
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| RBAC-040 | Deny by default | Call every route with a token holding zero permissions | All business routes 403 (except /me) | S | P0 |
| RBAC-041 | UI hidden but API protected | Scheduler calls POST /roles directly | 403 | S | P0 |
| RBAC-042 | Panel own-interview scope | Panel A requests Panel B's interview by id | 403 or 404 (no data leak) | S | P0 |
| RBAC-043 | Candidate own-data scope | Candidate requests another candidate's data | 403 | S | P0 |
| RBAC-044 | Custom role with `report.view` only | Login | Only reports reachable; others 403 | F | P1 |
| RBAC-045 | Scope grants | Scheduler scoped to drive D1 | List interviews / open drive D2 interview | Only D1 data returned; D2 403 | S | P1 |
| RBAC-046 | Hiring Manager job scope | HM of job J1 | Open feedback of J2 | 403 | S | P0 |
| RBAC-047 | Denied attempts logged | Trigger 403 | Audit/security log entry (rate-limited) | S | P2 |
| RBAC-048 | Unauthenticated | No token | Any endpoint | 401 | S | P0 |

## Propagation
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| RBAC-050 | Permission removal takes effect on refresh | Remove permission, user refreshes | New token lacks it; call returns 403 | F | P0 |
| RBAC-051 | Force revoke sessions | Super Admin revokes sessions | User forced to login; new roles applied | F | P1 |
| RBAC-052 | Frontend refetches /me on 403 | Permission revoked mid-session | Nav updates, no crash | E | P2 |
| RBAC-053 | /me returns effective permissions and scopes | Login | Payload correct for multi-role user | F | P0 |

## Non-functional and audit
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| RBAC-060 | Role change audited with before/after | Edit a role | Audit entry with diff and actor | F | P0 |
| RBAC-061 | Permission check latency | 1,000 req/s sample | < 5 ms overhead (cached) | NF | P2 |
| RBAC-062 | User list at scale | 10k users | p95 < 300 ms | NF | P2 |
| RBAC-063 | Accessibility of permission matrix | Keyboard and screen reader | Checkbox groups labelled and operable | NF | P2 |
