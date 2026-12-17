# Monorepo Constitution (common to every project)
Non-negotiable engineering rules. Each project's own `CONSTITUTION.md` adds its stack, commands, folder layout and UI rules, and may only tighten these rules, not relax them. Specs say *what*; this says *how we always build*. Spec wins over code until the spec is changed.

## 0. Local-only rule (applies to every project)
This monorepo holds projects that run on the owner's machine only.
- Use only a **local database** (e.g. local PostgreSQL/SQLite) and a **local setup** (local runtime, local dev servers, optionally local containers if already installed).
- **No cloud or hosted accounts**: no Azure, AWS, GCP, Vercel, Heroku, Netlify, managed databases, hosted auth/identity providers, or any service that needs a login, signup, subscription or billing. No cloud CLIs, no cloud deploys, no cloud resource creation.
- Authentication inside a project is built locally (e.g. simple local accounts or none, as the spec says); never wire real SSO, OAuth providers or third-party identity.
- Third-party data or APIs: prefer none; otherwise only free, key-less, public sources, or local fixtures and fakes. Anything needing a key, account or payment is not used without the owner's explicit approval.
- Ask before any network call to an external service, and before installing system-level software.
- Staging/production environments, hosting and public deploys are out of scope unless the owner later asks for them explicitly.

## 1. Spec-driven rule
1. No behaviour change without a spec change, in the same PR as the code.
2. Every PR links a project, module and task/test IDs.
3. A task is done only when its tests pass and its box in `tasks.md` is ticked.
4. Undecided items are open questions in the spec; ask, do not guess.
5. Spec changes after approval go through `sdd-spec-change`.

## 2. Read order
`REQUIREMENTS.md` (why) > root `SPEC-CONVENTIONS.md` > `modules/<nn>/spec.md` (what) > `plan.md` (how) > `tasks.md` (steps) > `test-cases.md` (proof). UI also reads the project's `design-system/`.

## 3. Code rules (full detail in CODE-STANDARDS.md, mandatory)
- Business rules in services; controllers/views stay thin.
- Deny by default; every endpoint declares its permission and scope.
- Errors use the envelope in `SPEC-CONVENTIONS.md`; new codes go in the spec first.
- Time is UTC end to end; convert at display only.
- Follow `CODE-STANDARDS.md` strictly: no hard-coded values or secrets, one typed config module, named constants, layered environments, `.env.example` always current.
- Third-party services: record licence, terms, rate limit, cost and fallback in the module plan; fake them in tests.
- Personal data (e.g. location): minimum collected, explicit consent, never logged (see `sdd-security-privacy`).
- Lint and typecheck clean; no suppressions without a one-line reason.
- Migrations: backward compatible, forward-only in shared environments.

## 4. Testing
Levels: **U** unit, **I** integration/API, **E** Playwright end-to-end, plus NFR tests (`sdd-nfr-testing`). IDs in `test-cases.md` are the acceptance contract; each P0/P1 ID has an automated test with the ID in its name.
- Red, then green, then refactor. Bug fixes start with a failing regression test.
- E2E: role/label locators, no fixed sleeps, seeded independent data, negative paths included; required before a module is done.
- Security-sensitive modules need negative-path tests.
- New dependencies only via `sdd-library-vetting`.

## 5. UI rules (baseline)
Use only the project's design-system tokens/components. WCAG 2.2 AA. Cover empty, loading, error and offline states. Mobile first.

## 6. Delivery
Branches, commits and PRs per `CONTRIBUTING.md`. Definition of Ready: `DEFINITION-OF-READY.md`. CI/CD and release per `sdd-deploy`. Nothing is pushed, merged, deployed or installed without the owner's approval.

## 7. Definition of done
Spec current; unit, integration and Playwright green; lint and typecheck clean; security/privacy and accessibility checked; tasks ticked; demo data seeded; docs and release notes updated; PR links module and IDs with test output attached; client sign-off for client-facing modules (`sdd-demo-uat`).
