# Interview Management Platform: Technical & Delivery Plan

Inputs: [req.md](req.md) (original), [REQUIREMENTS.md](REQUIREMENTS.md) (refined), [PAGES.md](PAGES.md), per-module `spec.md` and `test-cases.md`, [design-system/](design-system/). Per-module delivery detail is in `modules/<nn>/plan.md` and `modules/<nn>/tasks.md`; the master task list is [tasks.md](tasks.md).

Status: **Proposal for review.** Items marked **[Proposal]** are my choices and need your confirmation. Library choices were checked against live GitHub/npm data on 2026-12-14 and follow [design-system/LIBRARIES.md](design-system/LIBRARIES.md).

## 1. Goals and scope
Deliver the 15 modules in `modules/` as one product: web app plus installable mobile-friendly PWA for Gatekeeper, Panel and Candidate. Phase 1 covers everything marked P1 in the specs. Phase 2 items (calendar sync, SMS/WhatsApp, auto meeting links, delegation, MFA remember-device, XLSX import) are out of this plan.

Success looks like: a 500-candidate drive day runs end to end with no double-booked panel, candidate or cabin; late candidates are discarded at start + 15 min without manual work; scans respond in under 1 s; every override is audited.

## 2. Key decisions
| # | Decision | Choice | Why | Status |
|---|---|---|---|---|
| D1 | Architecture | Modular monolith: one API process plus one worker process, modules match the 15 docs | Strong consistency for scheduling, cabin booking and discard (one database transaction); much simpler to run than microservices for this scale | Proposal |
| D2 | Backend | Node.js LTS, TypeScript, NestJS | DI, guards and modules map directly to RBAC and module boundaries; 77k stars | Proposal |
| D3 | Database | PostgreSQL 16+ | Exclusion constraints (no overlapping cabin bookings), range types, row locks, partitioning, JSONB, `pg_trgm` search | Proposal |
| D4 | ORM | Drizzle plus hand-written SQL migrations | Constraints and ranges that ORMs do not model are written in SQL; `FOR UPDATE` supported | Proposal |
| D5 | Queue and cache | Redis plus BullMQ | Delayed jobs for the discard rule, retries, rate limits, SSE fan-out. Database table stays the source of truth for discard jobs | Proposal |
| D6 | Frontend | React, TypeScript, Vite, React Router, TanStack Query/Table, React Hook Form, Zod | Vetted; matches design system | Proposal |
| D7 | Styling | Own CSS tokens and components from `design-system/` (no Tailwind, no UI kit) | Brand fidelity, single styling system | Proposal |
| D8 | Mobile | Installable PWA (Workbox, Dexie, html5-qrcode); React Native only if PWA fails the Gate offline tests | One codebase, reuses design system | Proposal |
| D9 | Realtime | Server-Sent Events over Redis pub/sub | Simple, one-way updates are all we need (board, dashboard, notifications) | Proposal |
| D10 | Files | S3-compatible object storage behind a `StorageProvider` interface | Cloud still undecided (Azure or AWS) | Needs your answer |
| D11 | Email/push | Nodemailer (SMTP/SES) and FCM behind provider interfaces | Swappable | Proposal |
| D12 | AI | Claude API from the server only; numbers computed in code | Safety and cost control | Proposal (see spec 10) |
| D13 | Auth | Own JWT (jose) plus opaque rotating refresh tokens; OIDC for SSO | No unvetted passport-style packages | Proposal |
| D14 | Tenancy | Single tenant, `org_id` on every table, repository layer always filters by org | Keeps multi-tenant option open | Confirmed in req |
| D15 | Repo | npm workspaces monorepo: `apps/api`, `apps/web`, `packages/shared`, `packages/ui` | No extra tooling dependency | Proposal |

## 3. Architecture
```
 Browser / PWA (React)          Gatekeeper device (PWA, offline queue in IndexedDB)
        │  HTTPS (REST + SSE)             │
        ▼                                 ▼
 ┌───────────────────────── API process (NestJS) ─────────────────────────┐
 │ Guards: authn (JWT) → authz (permission + scope) → rate limit          │
 │ Modules: auth, rbac, shell/me, settings, audit, jobs/drives, candidates,│
 │ availability, scheduling, cabins, attendance, discard, feedback,       │
 │ summary, reports, notifications                                        │
 └───────┬───────────────────────┬────────────────────────┬──────────────┘
         │ SQL (transactions)    │ enqueue                │ pub/sub
         ▼                       ▼                        ▼
   PostgreSQL ◄─────────── Worker process (BullMQ) ──► Redis
   (data, outbox, audit,    jobs: discard, sweeper, notifications,        SSE fan-out,
    discard_jobs table)     summary generation, imports, exports,         rate limits,
                            retention, reminders, projections             permission cache
         ▲
         └── Object storage (resumes, exports)   External: SMTP/SES, FCM, Claude API, IdP (Google/Microsoft)
```
- **Transactional outbox:** every state change writes domain events to an `outbox` table in the same transaction; a relay publishes them to BullMQ. Notifications, projections (reports) and AI summaries consume events. Nothing calls email or push directly.
- **Discard correctness:** `discard_jobs` table is authoritative; BullMQ delayed jobs only trigger it; a sweeper (every minute and on startup) re-checks overdue interviews; interview updates use `version` compare-and-set so check-in and discard cannot both win.
- **Cabin correctness:** PostgreSQL exclusion constraint on `(cabin_id, tstzrange)`; interview creation is one transaction that locks panel, candidate and cabin rows.
- **Authorization:** one `PermissionGuard` plus `@RequirePermission()` decorators; scope resolvers for ownership (own interview, own data, drive/job scope). Deny by default, a test enumerates all routes to prove each has a policy.
- **Time:** UTC in storage, timezone conversion at the edge only.

## 4. Repository layout [Proposal]
```
interview-portal/
  apps/api/        NestJS app + worker entrypoint, src/modules/<module>/{controller,service,repo,dto,events}
  apps/web/        React app, src/modules/<module>/{pages,components,api,hooks}
  packages/shared/ permission catalog, status enums/state machine, zod schemas, error codes (used by api and web)
  packages/ui/     tokens.css, components.css (copied from design-system/ at build)
  db/migrations/   ordered SQL migrations (drizzle-kit generated + hand-written)
  design-system/   source of truth for tokens, layout.html, docs
  modules/         requirements, specs, test cases, plans, tasks (this documentation)
  infra/           docker-compose, Dockerfiles, deployment manifests
```

## 5. Cross-cutting building blocks (built in M0, used by all)
1. **Platform kernel:** config, logging (pino, request id), error format and codes, Zod validation pipe, pagination helper, idempotency-key middleware, optimistic `version` helper, clock abstraction (for tests), org-scoped repository base.
2. **Outbox and events:** outbox table, relay, event envelope, consumer registration, dead-letter handling.
3. **Audit writer:** transactional audit service (module 13), DB role with insert/select only.
4. **Settings resolver:** round > drive > org > default with cache (module 13).
5. **Authn/Authz:** modules 01 and 14.
6. **Job framework:** BullMQ queues, retry/backoff policy, job metrics, sweeper scaffolding.
7. **File service:** `StorageProvider`, signed URLs, virus-scan hook.
8. **Web kernel:** app shell from `layout.html`, auth provider, permission hook, API client with refresh, query client, error boundary, i18n, offline banner (module 15).
9. **Test kernel:** DB test harness (migrate, seed, truncate), factories, fake clock, mail/push sandboxes, MSW handlers.

## 6. Delivery phases and milestones
Team assumption for estimates: 2 backend, 2 frontend, 1 QA, 0.5 designer/BA, 0.5 DevOps. Weeks are indicative and should be re-estimated after M0.

| Milestone | Weeks | Modules | Exit criteria |
|---|---|---|---|
| **M0 Foundations** | 1–4 | Repo, CI/CD, environments, kernel; 01 Authentication, 14 Users/Roles, 15 Shell, 13 Audit/Settings (core) | Login (staff, SSO, candidate OTP), RBAC enforced on every route, audit and settings working, shell deployed to staging, test cases AUTH/RBAC/SHELL/AUD/SET P0 pass |
| **M1 Master data** | 5–7 | 02 Jobs/Drives/Rounds, 03 Candidates (incl. CSV import), 06 Cabins | Drive can be configured with jobs, rounds, cabins; 2,000-row import < 30 s; cabin double-booking impossible |
| **M2 Scheduling** | 8–11 | 04 Availability, 05 Scheduling, 12 Notifications (email, in-app, ICS) | End-to-end: availability link → slot finder → interview created with cabin, QR, invites, discard job queued; no double booking under concurrency test |
| **M3 Drive day** | 12–15 | 07 Check-in/out (incl. offline PWA), 08 Auto-discard, cabin live board, push notifications | Scan p95 < 1 s; discard within 60 s of deadline; restart and queue-wipe tests pass; offline sync scenarios pass |
| **M4 Evaluation & insight** | 16–18 | 09 Feedback, 11 Dashboards/Reports | Blind feedback rule, gates, decisions; dashboards update ≤ 5 s; reports reconcile with lists |
| **M5 AI & hardening** | 19–23 | 10 AI summary; security review, performance and load tests, accessibility audit, UAT, pilot drive rehearsal, runbooks | 500-candidate simulated drive passes; zero P0/P1 defects; sign-off |

Dependency order: 01 → 14 → 15 → 13 → (06, 02) → 03 → 04 → 05 → 12 → 07 → 08 → 09 → 11 → 10. Module 12 basic email must exist before 05 completes; module 13 audit before any state-changing module.

## 7. Testing strategy
- **Pyramid:** unit (Vitest) for rules (state machine, slot finder, lateness, ranking, permission resolution); integration (API with real PostgreSQL and Redis through supertest) for transactions, constraints and RBAC; contract tests on the shared Zod schemas; component tests (Testing Library + MSW); E2E (Playwright) for the three core workflows A/B/C; load tests for scan and booking concurrency.
- Each module's `test-cases.md` IDs are the acceptance suite. P0 cases must be automated before a module is marked done; P1 automated or scripted by M5.
- **Gates in CI:** lint, typecheck, unit, integration, migration check (up and down on a clean database), route-policy check (every route has a permission), accessibility check on the pattern gallery, dependency audit and licence check, bundle size budget.
- **Specials:** fake clock for discard and lateness boundaries; chaos test killing the worker; offline PWA tests with network throttling; concurrency tests with parallel bookings; AI tests with mocked model plus a nightly real-API sample.

## 8. Non-functional plan
| Requirement | How it is met | Verified by |
|---|---|---|
| Scan < 1 s p95 | Single indexed lookup, small transaction, no synchronous notification work | Load test CHK-090 |
| 500-candidate drive day | Indexed queries, event-driven projections, SSE not polling | CHK-092, DSH-041 |
| Discard exactly once, survives restart | DB-authoritative job table, version compare-and-set, sweeper | DIS-016/017/030/031 |
| Security | Deny-by-default authz, hashed tokens, rate limits, helmet, audit, encryption at rest (database, storage, secrets in a vault), dependency scanning | Security review in M5, AUTH/RBAC tests |
| Accessibility | Design-system rules, automated checks, manual audit | SHELL-022 to 025 |
| Offline gate | PWA with IndexedDB queue and idempotent sync | CHK-070 to 080 |
| Data protection | PII masking, retention job, access logging, minimal data to AI | CAN-063/065, SUM-030 |

## 9. Environments, CI/CD, operations
- Environments: local (docker-compose: Postgres, Redis, mail sandbox, object-store emulator), dev, staging (production-like, anonymised data), production. [Cloud choice open: portable containers, managed Postgres and Redis, object storage.]
- CI: GitHub Actions [Proposal, assumes GitHub]: build, test, scan, publish images; deploy staging on main, production on tag with approval. Database migrations run as a separate step with a rollback plan; backward-compatible (expand/contract) changes only.
- Observability: structured logs (pino) with request ids, Sentry for errors, health/readiness endpoints, alerts on discard job failures, queue lag, error rate, scan latency, notification failures. A metrics library is not approved yet (see LIBRARIES.md); use logs and Sentry first.
- Backups: daily database backup with point-in-time recovery, restore drill before pilot. Runbooks: drive-day checklist, worker restart, queue flush and sweeper, provider outage.

## 10. Risks and mitigations
| Risk | Impact | Mitigation |
|---|---|---|
| Offline sync conflicts at the gate | Wrong discards, angry candidates | Idempotent events with scan time, conflict queue (module 08), rehearsal with real devices |
| Double booking under concurrency | Core promise broken | DB constraints plus transactional locks plus concurrency tests from M1 |
| Discard job lost or doubled | Wrong outcomes | Source-of-truth table, sweeper, idempotent execute, chaos tests |
| AI summary quality, privacy or cost | Trust, compliance | Numbers from code, PII minimisation, budget cap, fallback, human edit |
| Scope creep from P2 items | Schedule slip | Phase 2 list frozen; changes through a change log |
| Candidate data protection obligations | Legal | Retention job, masking, access audit, DPA with providers, confirm policy |
| Cloud or provider undecided | Rework | Provider interfaces from day one |
| Unvetted dependency creep | Security and maintenance | Vetting skill and policy, CI licence/audit gate |
| Camera scanning on low-end phones | Slower check-in | Device test matrix, manual search fallback, native BarcodeDetector enhancement later |

## 11. Definition of done (per task and module)
Code reviewed and merged; unit and integration tests for the module's P0 cases automated and green; API matches the spec and is documented (OpenAPI); permissions enforced and covered by tests; audit events written; UI follows the design system and passes its checklist; migrations reversible; docs and runbook updated; no new dependency without vetting.

## 12. Open decisions needed from you
1. Cloud: Azure or AWS (affects storage, email, push, managed services). Default plan stays portable.
2. Confirm the stack proposals D2, D3, D8 (NestJS, PostgreSQL, PWA).
3. Online-round lateness rule (15 minutes from join time?) and whether Schedulers may override discards.
4. MFA mandatory for Admin and Super Admin in phase 1?
5. Retention periods (candidates, audit) and AI data policy.
6. Library exceptions: official vendor SDKs (Anthropic, cloud storage, FCM), `openid-client`, `qrcode` (see LIBRARIES.md).
7. Team size and start date so weeks can be turned into dates.
