# Approved Libraries
Status column: Recommended (vetted, awaiting user approval) · Approved (user yes, pinned) · Rejected.
Versions are pinned only at install (T-FND-02). Vetting used maintainer-known licences and release history; re-check live versions, licences and `pip-audit` / `npm audit` output at install time.

## Backend (Python 3.12)
| Library | Version | Purpose | Licence | Vetted on | Status | Notes |
|---|---|---|---|---|---|---|
| django | to pin at install (5.x LTS line) | web framework, ORM, sessions, auth hashing | BSD-3-Clause | 2026-12-17 | Recommended | Mature, long-term support releases, no account or telemetry needed, few transitive deps (asgiref, sqlparse). |
| djangorestframework | to pin at install (3.15+) | JSON API, permissions, pagination | BSD-3-Clause | 2026-12-17 | Recommended | Widely used; explicit permission classes match R8. |
| psycopg[binary] | to pin at install (3.x) | PostgreSQL driver | LGPL-3.0 | 2026-12-17 | Recommended, licence needs user decision | LGPL is not in the auto-OK list (MIT, Apache, BSD). Dynamic use as a driver is normal, but the owner must accept it. Alternative with a permissive licence: none mature for Django. |
| python-dotenv | to pin at install | read .env file | BSD-3-Clause | 2026-12-17 | Candidate, may drop | Step 1 of vetting: about 30 lines of stdlib code can read a simple .env, so the dependency may not be needed. Recommendation: drop it and use a small loader in core/config.py. Needs user decision. |
| pytest | to pin at install (8.x) | test runner | MIT | 2026-12-17 | Recommended (chosen by user) | Used with pytest-django. |
| pytest-django | to pin at install | Django fixtures for pytest | MIT | 2026-12-17 | Recommended | Needed for DB tests against dabba_test. |
| ruff | to pin at install | lint and format | MIT | 2026-12-17 | Recommended | Named in CONSTITUTION commands. |
| mypy | to pin at install | strict type check | MIT | 2026-12-17 | Recommended | Named in plan for strict types; django-stubs needed for typed Django (new vetting when added). |

## Frontend (Node 24, not yet vetted)
Frontend libraries from plan section 7 (react, react-router, @tanstack/react-query, react-hook-form, zod, vite, vitest, eslint, prettier, @playwright/test) are not vetted yet. Vetting starts after the backend list is decided.

## Rejected
None yet.
