# Food Discovery Constitution (project-specific)
Common rules and code standards: [../CODE-STANDARDS.md](../CODE-STANDARDS.md), [../CONSTITUTION.md](../CONSTITUTION.md) and [../SPEC-CONVENTIONS.md](../SPEC-CONVENTIONS.md) apply in full. This file holds only what is specific to this project.

## 1. Stack (NOT CONFIRMED: Claude must ask the user; the lines below are only a suggestion)
- Backend: Python >= 3.12, Django + DRF, PostgreSQL. Lint: ruff. Tests: pytest + pytest-django. Code: `backend/apps/<module>/`, tests beside the app.
- Frontend: React + TypeScript + Vite, TanStack Query, react-hook-form + zod, react-router. Lint: eslint + prettier. Tests: Vitest + Testing Library. Code: `frontend/src/features/<module>/`.
- E2E: Playwright in `e2e/<nn-module>/` (vet first).

## 2. Commands (fill in at module 00)
| Purpose | Command |
|---|---|
| Backend tests / lint | `pytest` / `ruff check` |
| Frontend tests / lint / types | `npm test` / `npm run lint` / `npm run typecheck` |
| E2E | `npx playwright test e2e/<module>` |
| Run locally / seed demo | TBD |

## 3. UI / UX (project-specific)
Design system lives in `design-system/` (tokens, components, states). Discovery-product patterns to define there: search, filters, result cards, map/list toggle, ratings, price and dietary tags, open-now. Brand and look are decided with the client.

## 4. Product-specific rules
- Location: use only with explicit consent; offer manual location entry when denied.
- Third-party data (maps, places, menus, reviews): licence, rate limit, caching terms and fallback recorded in each module plan.
- Approved libraries: `design-system/LIBRARIES.md`.
