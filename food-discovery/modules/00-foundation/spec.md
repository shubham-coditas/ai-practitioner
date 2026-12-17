# 00 Foundation: Spec
Status: Draft · Phase: P0 · Owner: TBD · Code: FND · Stack: docs/adr/0001-stack.md
Local runtime (checked 2026-12-17): Python 3.12.2, Node 24.10.0, npm 11.6.1. PostgreSQL: not found on PATH (psql missing); to be confirmed before the plan.

## 1 Scope
In: repo layout for backend (Django + DRF) and frontend (React + TS + Vite); one typed config module read from environment; local PostgreSQL connection; local accounts with roles (customer, cook, rider, ops) and hashed passwords; deny-by-default permission check; error envelope; health endpoint; seed command with a small fixed demo dataset; Playwright wiring; lint, typecheck and test commands.
Out: any business feature (modules 01 to 08); hosted services, cloud accounts, real payments (local-only rule, D-1, D-3); email or SMS sending; social login.
Why: every later module needs the same config, login, roles, errors and test setup. Building it once avoids drift.

## 2 Actors and permissions
| Actor | Permission | Scope |
|---|---|---|
| Anonymous visitor | Read health endpoint; sign up and sign in | Public routes only |
| Customer | Own profile only | Own user record |
| Cook | Own profile only | Own user record |
| Rider | Own profile only | Own user record |
| Ops | Read all user records (no edit) | All users |
| Developer | Run seed and migrations locally | Local machine only |

Rule: deny by default. Every endpoint declares its permission in code; an endpoint without a declared permission fails the test suite.

## 3 User stories
- As a developer, I want one config module and one `.env.example`, so that no value is hard-coded and a new machine sets up in one step.
- As a developer, I want `seed` to load the same demo data every time, so that tests and demos are repeatable.
- As a customer, I want to sign up and sign in with email and password, so that I can subscribe later.
- As ops, I want to see who has which role, so that I can support users without changing their data.
- As a developer, I want every API error to use one shape, so that the frontend handles errors in one place.

## 4 Data model
- **User**: id (UUID), email (unique, lower-cased), password_hash, role (customer | cook | rider | ops), display_name, is_active (bool), created_at, updated_at (UTC).
- **Demo data** (seed only, fixed IDs): 3 cooks, 5 customers, 1 rider, 1 ops user. Passwords are set from config, never stored in code.
- No other tables in this module.

## 5 API
Base path `/api/v1/`. JSON. Timestamps ISO-8601 UTC.
| Method | Path | Permission | Request | Response | Errors |
|---|---|---|---|---|---|
| GET | /api/v1/health | Anonymous | none | `{ "status": "ok", "database": "ok" }` | `DB_UNAVAILABLE` (503) |
| POST | /api/v1/auth/signup | Anonymous | `{ email, password, display_name, role: customer }` | 201 `{ id, email, role }` | `VALIDATION_FAILED` (400), `EMAIL_TAKEN` (409) |
| POST | /api/v1/auth/login | Anonymous | `{ email, password }` | 200 `{ id, email, role }` and session cookie | `INVALID_CREDENTIALS` (401), `ACCOUNT_INACTIVE` (403) |
| POST | /api/v1/auth/logout | Authenticated | none | 204 | `NOT_AUTHENTICATED` (401) |
| GET | /api/v1/auth/me | Authenticated | none | 200 `{ id, email, role, display_name }` | `NOT_AUTHENTICATED` (401) |
| GET | /api/v1/users | Ops | query: page, page_size | 200 paginated list of `{ id, email, role, is_active }` | `NOT_AUTHORIZED` (403) |

Signup creates customers only. Cook, rider and ops accounts are created by seed or by ops in a later module.
Pagination: `?page=&page_size=`; page_size default 20, max 100.

## 6 Rules and validation
- R1 Email: valid format, max 254 characters, stored lower-cased. Example: input `Asha@Example.COM` → stored `asha@example.com`.
- R2 Password: at least 10 characters, at most 128. Example: `short` → `VALIDATION_FAILED` with details `{ "password": "min_length_10" }`.
- R3 Passwords are hashed with a slow hash (PBKDF2 or Argon2 from Django). Plain text is never stored, logged or returned.
- R4 Login failure returns the same `INVALID_CREDENTIALS` for wrong email and wrong password. Example: `nobody@example.com` and `wrong-pass` → 401 `INVALID_CREDENTIALS`.
- R5 After 5 failed logins for one email within 15 minutes, the next attempt returns 429 `TOO_MANY_ATTEMPTS` for 15 minutes.
- R6 Role is set only by the server. A signup body with `role: ops` is rejected with `VALIDATION_FAILED`.
- R7 Every endpoint except health and auth/login/signup needs an authenticated session; without one → 401 `NOT_AUTHENTICATED`.
- R8 Every endpoint declares its permission; an undeclared endpoint fails the test suite (see test IDs).
- R9 Config: every setting is read from environment variables through one typed config module. Missing required value → startup fails with the variable name in the message. No secret in code.
- R10 Error envelope: `{ "error": { "code", "message", "details" } }` for every error response, including 404 and 500.
- R11 Timestamps are stored and returned in UTC.
- R12 Login session expires after 1 hour without activity; each authenticated request renews it. Expired session → 401 `NOT_AUTHENTICATED`.

## 7 Acceptance criteria
- AC1 Given a fresh machine with PostgreSQL running, when the developer copies `.env.example` to `.env` and runs migrate, then migrate finishes with no error. (maps to FND test IDs)
- AC2 Given an env with `DB_NAME` missing, when the app starts, then it stops with a message naming `DB_NAME`.
- AC3 Given the seed command, when run twice, then the same 10 users exist once each (no duplicates, fixed IDs).
- AC4 Given a customer signs up with `Asha@Example.COM` and a valid password, when the response returns, then status is 201 and email is `asha@example.com`.
- AC5 Given the seeded customer signs in with the right password, when `/auth/me` is called with the session, then it returns that user's id and role `customer`.
- AC6 Given a customer calls `GET /api/v1/users`, then the response is 403 `NOT_AUTHORIZED`.
- AC7 Given an ops user calls `GET /api/v1/users?page_size=500`, then page_size is capped at 100 and the response is 200.
- AC8 Given any unknown URL, when requested, then the response is 404 with the error envelope.
- AC9 Given the database is stopped, when `/api/v1/health` is called, then the response is 503 `DB_UNAVAILABLE` and the envelope is used.
- AC10 Given the frontend loads at `/`, when no session exists, then the user sees the sign-in screen with the empty, loading and error states from design.md.
- AC11 Given the Playwright suite runs, when it signs in as each seeded role, then each role reaches its home route.

## 8 Screens and states
Screens are described in design.md (sign-in, sign-up, signed-in placeholder home per role). Every screen has default, loading, empty, error and offline states.

## 9 Edge cases and errors
- E1 Signup with an email differing only in case from an existing one → `EMAIL_TAKEN`.
- E2 Login for an inactive user → `ACCOUNT_INACTIVE` even with the right password.
- E3 Database unavailable during login → `DB_UNAVAILABLE` (503), not a 500.
- E4 Session cookie missing or expired → `NOT_AUTHENTICATED`.
- E5 Malformed JSON body → 400 `VALIDATION_FAILED`.

## 10 Non-functional
- Security: deny by default (R7, R8); passwords hashed (R3); login throttling (R5); no secret in repo (R9); CSRF protection on all state-changing requests; cookies HttpOnly and SameSite=Lax.
- Privacy: email and password are never logged; access logs carry no request bodies.
- Performance: health responds in under 200 ms locally; list endpoints respond in under 300 ms with 2,000 seeded users.
- Accessibility: sign-in and sign-up follow WCAG 2.2 AA (labels, focus order, error text linked to fields).
- Local only: no network calls outside localhost; no hosted service, cloud account or key needed.

## 11 Test scenarios
Mapped to IDs in test-cases.md (to be written in Phase 4): config (AC1, AC2), seed (AC3), signup and login (AC4, AC5, R2, R4, R5), permissions (AC6, AC7, R7, R8), errors (AC8, AC9), frontend (AC10, AC11).

## Open questions
- [x] Q-FND-1 Session lifetime: 1 hour of inactivity (answered by user 2026-12-17; see R12).
- [ ] Q-FND-2 PostgreSQL: installed locally? psql is not on PATH. Confirm the install location or the version to use. Asked to: user.

## Change log
| Date | Change | Reason | Requested by | Approved by |
|---|---|---|---|---|
| 2026-12-17 | Initial draft | Module 00 spec for Gate A | Shubham | pending |
