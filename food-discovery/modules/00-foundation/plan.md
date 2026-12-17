# 00 Foundation: Plan
Status: Draft · Spec: [spec.md](spec.md) · Design: [design.md](design.md) · Code: FND

## 1 Architecture
- `backend/` Django 5.x project `dabba`, app `accounts` (users, roles, auth, permissions), app `core` (config, error envelope, health, pagination). Layered: views (thin, DRF) → services (rules) → models. Business rules live in services.
- `frontend/` React + TypeScript + Vite SPA. Feature folder `src/features/auth/`. Calls only `/api/v1/` through one API client module.
- Same origin in dev: Vite dev server proxies `/api` to Django on localhost. No CORS needed.
- Nothing leaves localhost. No hosted service.

## 2 Data model
- `accounts.User` extends Django `AbstractUser`-style custom user with `email` as USERNAME_FIELD (unique, lower-cased in save), `role` (choices: customer, cook, rider, ops), `display_name`, `is_active`, timestamps (UTC, `USE_TZ=True`).
- Password hashing: Django default PBKDF2 (R3). Login throttle (R5) uses Django cache keyed by email, 5 failures in 15 min, block 15 min.
- Migrations: one initial migration for `accounts`. Backward compatible (constitution section 3).

## 3 Endpoints
| Endpoint | Permission class | Notes |
|---|---|---|
| GET /api/v1/health | AllowAny | runs `SELECT 1`; 503 on DB error |
| POST /api/v1/auth/signup | AllowAny | creates customer only; throttled per IP lightly |
| POST /api/v1/auth/login | AllowAny | session login; throttle R5 |
| POST /api/v1/auth/logout | IsAuthenticated | flushes session |
| GET /api/v1/auth/me | IsAuthenticated | |
| GET /api/v1/users | HasRole(ops) | read only, paginated |
Default DRF permission is `IsAuthenticated`; each view also declares its class explicitly (R8). A test walks all URL patterns and fails if one lacks an explicit permission.

## 4 Configuration (R9)
- One module `backend/config/settings.py` reads env through `core/config.py` typed loader: required keys fail fast with the key name.
- `.env.example` lists every key: `DJANGO_SECRET_KEY`, `DJANGO_DEBUG`, `DJANGO_ALLOWED_HOSTS`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `SESSION_IDLE_SECONDS` (3600), `SEED_PASSWORD`, `LOGIN_MAX_FAILURES` (5), `LOGIN_WINDOW_SECONDS` (900), `LOGIN_BLOCK_SECONDS` (900).
- Session: `SESSION_COOKIE_AGE=3600` and `SESSION_SAVE_EVERY_REQUEST=True` give a sliding 1-hour idle timeout (R12). Cookies HttpOnly and SameSite=Lax.
- Secrets never committed; `.env` in `.gitignore`.

## 5 Seed command
`python manage.py seed_demo` creates the fixed 10 users with fixed UUIDs (AC3). Idempotent: update-or-create by UUID. Passwords from `SEED_PASSWORD`. Refuses to run when `DJANGO_DEBUG=False`.

## 6 Frontend
- Routes: /sign-in, /sign-up, /home (guard redirects to /sign-in without session).
- Data: TanStack Query for `/auth/me`; react-hook-form + zod for forms (same rules as R1, R2).
- Error envelope mapped to message keys in one place.
- Offline: `navigator.onLine` banner plus failed-request handling.

## 7 Libraries (each via sdd-library-vetting before install; none installed yet)
Backend: `django`, `djangorestframework`, `psycopg[binary]` (v3), `python-dotenv`, `pytest`, `pytest-django`, `ruff`, `mypy` (strict types). Use Django's own test runner only if pytest is rejected.
Frontend: `react`, `react-dom`, `react-router`, `@tanstack/react-query`, `react-hook-form`, `zod`, `@hookform/resolvers`, `vite`, `typescript`, `vitest`, `@testing-library/react`, `eslint`, `prettier`.
E2E: `@playwright/test` (vet first, sdd-playwright).

## 8 Test strategy
- Unit (U, FND-001 to 049): config loader, email normalisation, password rule, throttle logic, error envelope builder, role check.
- Integration (I, FND-050 to 099): API against real local PostgreSQL test DB: signup, login, logout, me, users, health, seed idempotency, permission walk, session expiry.
- E2E (E, FND-100+): Playwright sign-in per role, sign-up, offline and error states.
- Tests run against a dedicated test database name (`dabba_test`), never the dev DB.

## 9 Security and privacy
- Deny by default (R7, R8), hashed passwords (R3), throttle (R5), no logging of passwords or bodies, CSRF on POST, cookies HttpOnly and SameSite=Lax, no secret in repo. Threat model to be recorded with sdd-security-privacy before Gate B.

## 10 Risks
| Risk | Mitigation |
|---|---|
| Windows path and line-ending issues (CRLF warnings seen in git) | Set `.gitattributes` text=auto in FND-001 |
| Session cookie not sent via Vite proxy | Integration + E2E test covers sign-in then /me |
| Throttle state lost on restart (locmem cache) | Accepted for local prototype; documented |
| Node 24 with older tooling | Pin versions in package.json; check in CI-less local run |

## 11 Open items
- Install steps and exact versions to pin: decided at library vetting, recorded in `design-system/LIBRARIES.md`.
