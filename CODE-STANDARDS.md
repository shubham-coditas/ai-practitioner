# Code Standards (common to every project)
No compromise on quality. Projects may tighten these, never relax them. Reviewers (`sdd-review`) and Claude (`sdd-code-standards`) check every change against this file.

## 1. Configuration, environments, secrets
- **No hard-coded values**: URLs, hosts, ports, credentials, API keys, feature switches, timeouts, limits, region/locale defaults, and environment names all come from configuration.
- **One config module per app** (e.g. `config/settings`, `src/config/env.ts`) is the only place that reads `process.env` / `os.environ`. Everything else imports typed config. Validate at startup (schema: pydantic/django-environ/zod) and **fail fast** with a clear message when a required value is missing.
- **Layered environments**: `local`, `test`, `staging`, `production`. Same code, different config. No `if env == "prod"` branching in business code; use config flags.
- **Secrets**: never in git, logs, error messages, URLs, client bundles, test fixtures or screenshots. Local: `.env` (git-ignored). CI/prod: platform secret store. `.env.example` lists every key with a safe placeholder and a comment; it is updated in the same PR that adds a key. Frontend env vars are public by definition: only `VITE_`/`NEXT_PUBLIC_` non-secret values, never keys that grant access.
- **Secret hygiene**: least-privilege keys, separate per environment, restricted by origin/IP where supported, rotated on exposure. Secret scanning runs in the editor hook, pre-commit and CI; a leaked secret means rotate first, then clean history.
- Config naming: `UPPER_SNAKE`, prefixed per concern (`DB_`, `MAPS_`, `AUTH_`), units in the name (`TIMEOUT_MS`, `MAX_UPLOAD_MB`).

## 2. Constants, no magic values
- No magic numbers or strings. Named constants in a `constants` module (or enum) per domain: status values, roles, error codes, route paths, pagination defaults, cache TTLs, regexes, storage keys, event names.
- Shared contract values (error codes, enums, statuses) are defined once and reused by backend, frontend and tests; they match the spec.
- User-facing text lives in a messages/i18n file, not inline in components or services.
- Business thresholds (radius, rating cut-offs, page size) are config or constants with a comment pointing to the spec rule (`R7`).

## 3. Structure and design
- Layers: transport (views/routes/controllers) > services (business rules) > repositories/data access > models. Dependencies point inward; no business logic in controllers, serializers, components or models' save hooks.
- **SOLID, DRY, KISS, YAGNI**: small single-purpose functions (aim < 40 lines, cyclomatic complexity <= 10, <= 4 params, nesting <= 3); extract on the third repeat, not the first; no speculative abstraction.
- Dependency injection for clients (HTTP, maps API, clock, storage) so they can be faked in tests; one wrapper per third party, never called directly from many places.
- Immutability by default; no global mutable state; no side effects at import time.
- Explicit over implicit: typed signatures everywhere (Python type hints + mypy/pyright, TypeScript `strict`, no `any` without a reason comment).
- Naming: intention-revealing, domain language from the glossary, consistent casing per language (snake_case py, camelCase/PascalCase ts), booleans as `is/has/can`, no abbreviations or `data/tmp/util` dumping grounds.
- Dead code, commented-out code, TODOs without a ticket ID: not allowed in merged code.

## 4. Errors, logging, resilience
- Errors are typed and mapped to the API error envelope; never swallow exceptions; never expose stack traces or internals to clients.
- Validate at every boundary (request, env, third-party responses); trust nothing external.
- Structured logging (JSON), levels used correctly, correlation/request ID on every log; **never log secrets, tokens, passwords or precise personal data**.
- Third-party calls: timeout, bounded retry with backoff and jitter, circuit-breaker or fallback, idempotency where writes retry. Pagination and limits on every list endpoint.

## 5. Data
- Migrations versioned, reviewed, reversible locally; no manual schema edits. Constraints and indexes in the DB, not only in code. Money in minor units/decimal, time in UTC, IDs opaque. Soft-delete/retention per spec. Seed and demo data are separate from migrations.

## 6. Security (see `sdd-security-privacy`)
Deny by default, authz on every endpoint, parameterised queries, output encoding, CSRF/CORS/CSP configured from config, rate limits, dependency audit clean of high/critical, no `eval`/shell string building, file uploads validated.

## 7. Frontend specifics
Server state via the data layer (no ad hoc fetch in components); forms validated with a schema; no inline styles or raw colours (design tokens only); no business rules in components; a11y labels and roles; lazy-load routes and images; no `console.log`, no secrets in the bundle; error boundaries and empty/loading/error states.

## 8. Tests as code quality
Deterministic, isolated, fast, one reason to fail, named with the test ID, assert behaviour not implementation, no sleeps, no real network or real third parties, no secrets in fixtures, coverage targets set per project (default: >= 80% lines on services, 100% of ACs mapped).

## 9. Tooling that enforces this
`.editorconfig`; formatter + linter + type checker per stack (ruff, mypy/pyright, eslint, prettier, tsc strict); pre-commit (`_templates/ci/pre-commit-config.yaml`) with secret scan, format, lint; CI repeats every check and adds dependency audit and secret scan; editor hook `secret-scan.sh` blocks writes that contain obvious secrets; dependencies pinned (lockfiles committed), updated via reviewed PRs, vetted via `sdd-library-vetting`.

## 10. Documentation
Public functions/modules get a one-line docstring on *why*, not what; non-obvious decisions get an ADR; README quick start per project stays runnable; every config key documented in `.env.example`.

## Review checklist (used by sdd-review and sdd-verify-ship)
- [ ] No hard-coded URLs, credentials, limits, env names, user-facing strings
- [ ] New config keys in config module (validated) and `.env.example`
- [ ] Constants/enums used; no magic numbers
- [ ] Business logic in services; third parties behind wrappers; DI for testability
- [ ] Types strict; complexity and size within limits; no dead code
- [ ] Errors typed; no swallowed exceptions; no sensitive data in logs
- [ ] Timeouts/retries/pagination on external calls and lists
- [ ] Linters, formatter, type check, secret scan, dependency audit clean
