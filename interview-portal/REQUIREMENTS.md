# Interview Management Platform: Refined Requirements (v0.2)

Source: [req.md](req.md) (kept unchanged). This file is the cleaned-up, testable version. Each module has its own folder under [modules/](modules/) with detailed scope, rules, data, events, acceptance criteria and open questions.

## 1. Goal
Run interview drives end to end: match panel and candidate availability, book cabins, track check-in/out, auto-discard candidates more than 15 min late, collect feedback, produce an AI interview summary, all under role-based access.

## 2. Decisions & Assumptions (confirm)
| # | Item | Status |
|---|---|---|
| A1 | New greenfield app, nothing to migrate | Confirmed |
| A2 | Single tenant, but every table has `org_id` | Assumption |
| A3 | Rounds are in-person or online | Assumption |
| A4 | "Late" = minutes after scheduled interview start, not building arrival | Assumption |
| A5 | AI summary uses Claude API on structured feedback only (no audio) | Assumption |
| A6 | Web first; mobile app for Gatekeeper/Panel/Candidate, offline queue for Gatekeeper | Assumption |

## 3. Roles
Super Admin, Admin/HR Manager, Scheduler, Interview Panel, Candidate, Gatekeeper, Cabin Manager, Hiring Manager. Permission-based RBAC, multiple roles per user, ownership scoping. Detail in [module 14](modules/14-users-roles-authorization/README.md); login and sessions in [module 01](modules/01-authentication/README.md).

## 4. Module map
| # | Module | Primary roles | Depends on |
|---|---|---|---|
| 01 | [Authentication](modules/01-authentication/) | all | none |
| 02 | [Jobs, Drives & Rounds](modules/02-jobs-drives-rounds/) | Admin, Scheduler | 01 |
| 03 | [Candidates](modules/03-candidates/) | Scheduler | 01, 02 |
| 04 | [Availability](modules/04-availability/) | Panel, Candidate, Scheduler | 01, 03, 06 |
| 05 | [Scheduling](modules/05-scheduling/) | Scheduler | 02, 03, 04, 06 |
| 06 | [Cabin Management](modules/06-cabin-management/) | Cabin Manager | 01 |
| 07 | [Check-in / Check-out](modules/07-checkin-checkout/) | Gatekeeper, Panel, Candidate | 05 |
| 08 | [Auto-Discard (15 min)](modules/08-auto-discard/) | System, Admin | 05, 07, 06 |
| 09 | [Feedback](modules/09-feedback/) | Panel, Reviewer | 05, 07 |
| 10 | [Interview Summary (AI)](modules/10-interview-summary-ai/) | Hiring Manager | 09 |
| 11 | [Dashboards & Reports](modules/11-dashboards-reports/) | Admin, Scheduler | all |
| 12 | [Notifications](modules/12-notifications/) | all | event bus |
| 13 | [Audit & Settings](modules/13-audit-settings/) | Super Admin | all |
| 14 | [Users, Roles & Authorization (RBAC)](modules/14-users-roles-authorization/) | Super Admin, Admin | 01 |
| 15 | [Platform Shell (layout, profile, error pages)](modules/15-platform-shell/) | all | 01, 14 |

Foundation modules (01, 14, 15, 13-settings) are built first; every other module depends on them. Full page list with routes and roles: [PAGES.md](PAGES.md).

Suggested build order: 01 → 14 → 15 → 13(settings core) → 06 → 02 → 03 → 04 → 05 → 12 → 07 → 08 → 09 → 10 → 11.

## 5. Interview state machine (shared by 05, 07, 08, 09)
`Scheduled → CandidateCheckedIn → InProgress → Completed → FeedbackPending → FeedbackDone → Decided`
Side exits: `Cancelled`, `Rescheduled`, `Discarded(Late)`, `NoShow`, `PanelUnavailable`.
Rule: only forward transitions plus the listed side exits; every transition is audited and emits an event. `Discarded` can be reversed only by an override (module 08).

## 6. Cross-cutting rules
- RBAC enforced server-side on every call; data scoped by ownership.
- All timestamps stored UTC, displayed in org timezone. Offline scans keep the scan time.
- Discard job is idempotent, durable across restarts, never runs twice.
- Every state change, override and permission change is audited.
- Check-in scan < 1 s; 500-candidate drive day.

## 6a. Foundation scope (minimum for any release)
- **Authentication:** staff login + SSO, candidate OTP/magic link, invite, reset, refresh tokens, lockout, MFA for admins, device login for kiosks.
- **Authorization:** permission-based RBAC, custom roles, ownership scoping, deny-by-default API layer, 403 page.
- **Minimum pages:** login, candidate access, invite, forgot/reset password, MFA, profile and sessions, notification centre, users, roles, error pages, plus one landing dashboard per role. See [PAGES.md](PAGES.md).

## 7. Gaps found in req.md (now addressed in module docs)
1. No timezone rule: added to cross-cutting rules.
2. Candidate pipeline status and interview state are two things: kept separate (module 03 vs 05).
3. Online-round lateness unspecified (open question Q3): proposed default in module 08.
4. Panel with several members: discard/lateness rules when only some arrive: defined in 07/08.
5. Rescheduling after discard or no-show, re-queue of discard job: defined in 05/08.
6. Data retention/PII deletion for candidates: added to 03 and 13.
7. Feedback "required before checkout" conflicts with online rounds; handled in 09.
8. Hiring decision per round vs final: defined in 09/10.

## 8. Open questions (from req.md, with a proposed default)
1. Internal or product? Default: internal, multi-tenant ready.
2. In-person, online, or both in phase 1? Default: both, online link manual.
3. 15-min rule on online rounds? Default: yes, using join time.
4. Existing ATS to integrate? Default: none; CSV import only.
5. Cloud: Azure or AWS? Default: undecided, keep portable (containers, Postgres, Redis).

## 9. UI foundation
All UI follows the design system in [design-system/](design-system/): [DESIGN-SYSTEM.md](design-system/DESIGN-SYSTEM.md), [layout.html](design-system/layout.html) (reference shell), [tokens.css](design-system/tokens.css), [components.css](design-system/components.css). Dependencies must pass the vetting in [LIBRARIES.md](design-system/LIBRARIES.md). Project skills enforcing both: `.claude/skills/interview-portal-design-system` and `.claude/skills/interview-portal-library-vetting`.

## 10. Delivery
Technical and delivery plan: [plan.md](plan.md). Master task list and milestones: [tasks.md](tasks.md). Every module folder also has `plan.md` and `tasks.md`.
