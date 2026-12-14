# Master Task List

How to use: milestones follow [plan.md](plan.md). Each module's detailed, checkable tasks live in `modules/<nn>/tasks.md`; this file holds cross-cutting tasks and the milestone view. Sizes: S ≤ 1 day, M 2–3 days, L 4–5 days, XL needs splitting. Tick boxes as work completes.

## M0 Foundations (weeks 1–4)
### Project and platform kernel
- [ ] T-PLAT-01 (M) Create npm-workspaces monorepo (`apps/api`, `apps/web`, `packages/shared`, `packages/ui`, `db`, `infra`), TypeScript configs, ESLint, Prettier, editorconfig
- [ ] T-PLAT-02 (M) docker-compose for local Postgres, Redis, mail sandbox, object-store emulator; `.env.example`; seed script
- [ ] T-PLAT-03 (M) CI pipeline: lint, typecheck, unit, integration (Postgres+Redis service containers), migration up/down check, licence and `npm audit` gate, bundle budget
- [ ] T-PLAT-04 (M) API kernel: config, pino logging with request id, error envelope and code registry, Zod validation pipe, pagination/filter helpers, `Idempotency-Key` middleware, `version` conflict helper
- [ ] T-PLAT-05 (M) Org-scoped repository base (always filters by `org_id`), clock abstraction, UUID v7 generator
- [ ] T-PLAT-06 (L) Outbox table, relay worker, event envelope, consumer registry, dead-letter queue
- [ ] T-PLAT-07 (M) BullMQ setup: queues, retry/backoff policy, worker entrypoint, graceful shutdown, queue dashboard (read-only) or admin endpoint
- [ ] T-PLAT-08 (M) `StorageProvider` interface plus local/S3 implementation, signed URLs
- [ ] T-PLAT-09 (S) OpenAPI generation (`@nestjs/swagger`) and published schema; shared Zod schemas in `packages/shared`
- [ ] T-PLAT-10 (M) Test kernel: DB harness (migrate, seed, rollback), factories, fake clock, mail/push sandboxes, MSW handlers
- [ ] T-PLAT-11 (M) Route-policy test: every route has a permission or is explicitly public
- [ ] T-PLAT-12 (M) Environments (dev, staging), container images, deployment pipeline, secrets management, TLS
- [ ] T-PLAT-13 (S) Sentry, health/readiness endpoints, basic alert rules
- [ ] T-PLAT-14 (S) Design-system package: build copies `design-system/*.css` into `packages/ui`; Storybook-free pattern gallery check (layout.html) with accessibility lint
### Foundation modules (see module task files)
- [ ] Module 01 Authentication: `modules/01-authentication/tasks.md`
- [ ] Module 14 Users, Roles & Authorization: `modules/14-users-roles-authorization/tasks.md`
- [ ] Module 15 Platform Shell: `modules/15-platform-shell/tasks.md`
- [ ] Module 13 Audit & Settings (core): `modules/13-audit-settings/tasks.md`
**Exit:** AUTH, RBAC, SHELL, AUD and SET P0 test cases pass in staging.

## M1 Master data (weeks 5–7)
- [ ] Module 06 Cabin Management: `modules/06-cabin-management/tasks.md`
- [ ] Module 02 Jobs, Drives & Rounds: `modules/02-jobs-drives-rounds/tasks.md`
- [ ] Module 03 Candidates: `modules/03-candidates/tasks.md`
**Exit:** drive configurable; import 2,000 rows < 30 s; cabin overlap impossible at DB level.

## M2 Scheduling (weeks 8–11)
- [ ] Module 04 Availability: `modules/04-availability/tasks.md`
- [ ] Module 05 Scheduling: `modules/05-scheduling/tasks.md`
- [ ] Module 12 Notifications (email, in-app, ICS in M2; push in M3): `modules/12-notifications/tasks.md`
- [ ] T-X-01 (M) E2E test: workflow A (availability link → slot finder → interview → invites → discard job queued)
- [ ] T-X-02 (M) Concurrency test: parallel scheduling of the same panel, candidate and cabin
**Exit:** SCH, AV, NTF P0 cases pass; no double booking in concurrency test.

## M3 Drive day (weeks 12–15)
- [ ] Module 07 Check-in / Check-out incl. offline PWA: `modules/07-checkin-checkout/tasks.md`
- [ ] Module 08 Auto-Discard: `modules/08-auto-discard/tasks.md`
- [ ] T-X-03 (L) E2E tests: workflow B (interview day) and C (late/no-show with override)
- [ ] T-X-04 (M) Chaos tests: kill worker, flush Redis, clock boundaries (+14:59, +15:00, +15:01)
- [ ] T-X-05 (M) Gate device rehearsal on real phones (camera, low bandwidth, offline sync)
**Exit:** CHK and DIS P0 cases pass; scan p95 < 1 s under load.

## M4 Evaluation and insight (weeks 16–18)
- [ ] Module 09 Feedback: `modules/09-feedback/tasks.md`
- [ ] Module 11 Dashboards & Reports: `modules/11-dashboards-reports/tasks.md`
**Exit:** FB, DSH, RPT P0 cases pass; dashboards ≤ 5 s latency.

## M5 AI and hardening (weeks 19–23)
- [ ] Module 10 Interview Summary (AI): `modules/10-interview-summary-ai/tasks.md`
- [ ] T-HARD-01 (L) Security review: authz matrix tests, OWASP ASVS checklist, secrets scan, dependency audit, pen-test fixes
- [ ] T-HARD-02 (L) Load tests: 500-candidate simulated drive (scan, booking, dashboard, SSE fan-out)
- [ ] T-HARD-03 (M) Accessibility audit (keyboard, screen reader, contrast) across all pages in PAGES.md
- [ ] T-HARD-04 (M) Data protection: retention job verified, PII access logging, DPA/AI data policy sign-off
- [ ] T-HARD-05 (M) Backup and restore drill; runbooks (drive-day checklist, worker restart, provider outage)
- [ ] T-HARD-06 (M) UAT with Scheduler, Gatekeeper, Panel, Cabin Manager, Hiring Manager, Admin; defect triage
- [ ] T-HARD-07 (M) Pilot drive rehearsal and go/no-go checklist
**Exit:** zero P0/P1 defects; sign-off.

## Requirement coverage map
| Requirement (req.md) | Module(s) | Milestone |
|---|---|---|
| Schedule via panel + candidate availability | 04, 05 | M2 |
| Cabin booking | 06, 05 | M1–M2 |
| Check-in / check-out tracking | 07 | M3 |
| Auto-discard after 15 min | 08 (+07) | M3 |
| Feedback | 09 | M4 |
| Interview summary | 10 | M5 |
| RBAC | 14 (+01) | M0 |
| Dashboards and reports | 11 | M4 |
| Notifications | 12 | M2–M3 |
| Audit and settings | 13 | M0 |
| Jobs, drives, rounds | 02 | M1 |
| Candidates | 03 | M1 |
| Authentication | 01 | M0 |
| Pages and shell | 15 | M0 |
