# 15 Platform Shell: Delivery Plan
Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md) · Tasks: [tasks.md](tasks.md) · Master plan: [../../plan.md](../../plan.md)
**Milestone:** M0 (weeks 2–4, continues as a living module) · **Depends on:** 01, 14, design-system · **Blocks:** every UI

## Approach
- `apps/web` React + Vite app. `design-system/layout.html` is converted into React layout components (`AppShell`, `Sidebar`, `Topbar`, `PageHeader`, `Breadcrumbs`, `DataTable`, `Field`, `Dialog`, `Toast`, `StatusChip`) that emit exactly the same markup and classes, so the pattern gallery stays the visual reference. No UI kit; Radix primitives only where native elements are not enough (menus, popovers, tabs).
- **Routing:** React Router with a route table generated from `PAGES.md` data (path, permission, landing roles). Route guard reads permissions from `/me`.
- **Data layer:** `fetch` wrapper with refresh-on-401 (single flight), request id propagation, error envelope parsing; TanStack Query for server state; React Hook Form + Zod (shared schemas) for forms.
- **Status vocabulary:** `StatusChip` takes a status enum from `packages/shared` and maps it to chip variant and label per DESIGN-SYSTEM.md section 6, so no screen invents its own.
- **Realtime:** one SSE client hook (reconnect with backoff, resync on reconnect) used by notifications, dashboard and cabin board.
- **PWA:** manifest, service worker (Workbox) with app-shell caching and an update prompt; offline banner and queue-status component used by gate and panel screens. Offline queue itself is built in module 07.
- **i18n/timezone:** string catalogue ready for i18next, timezone from user profile, `<time>` formatting helpers.
- **Search:** `/search` endpoint plus command palette component.

## Data
Server side minimal: `user_preferences`, `/me`, `/search`, `/app/config`, `/health`.

## Frontend deliverables
Shell, role landing redirects, profile (details, security, preferences), notification centre, global search, error pages, help/about, shared component library, mobile shell variants (gate/panel/candidate homes), accessibility and responsive test pages.

## Risks
| Risk | Mitigation |
|---|---|
| Components drift from the design system | Gallery page rendering React components next to `layout.html`; visual and a11y checks in CI |
| Permission-driven UI leaks actions | UI hides, API enforces; E2E tests per role |
| Bundle growth | Route-level code splitting, bundle budget in CI |

## Definition of done
Every role lands on the correct page; SHELL P0/P1 cases automated; axe-style accessibility checks green on the gallery; 360 px and 1280 px screenshots reviewed; Lighthouse performance budget met.
