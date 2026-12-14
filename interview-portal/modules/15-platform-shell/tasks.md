# 15 Platform Shell: Tasks
Plan: [plan.md](plan.md) · Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md).

## Foundations
- [ ] T-SHELL-01 (M) Scaffold `apps/web` (Vite, React, TS), import `packages/ui` CSS, fonts self-hosting plan, path aliases
- [ ] T-SHELL-02 (L) React layout components matching `layout.html`: AppShell, Sidebar, Topbar, Breadcrumbs, PageHeader, mobile drawer — tests SHELL-003/022/023
- [ ] T-SHELL-03 (M) Core components: Button, Field/inputs, Card, StatTile, StatusChip (from shared enums), Alert, Toast, Dialog (native `<dialog>`), Menu, Tabs, EmptyState, Skeleton
- [ ] T-SHELL-04 (L) DataTable (TanStack Table): server paging, sort, filters in URL, column chooser, CSV export hook — tests SHELL-019
- [ ] T-SHELL-05 (S) ConfirmDialog with optional required reason — tests SHELL-020
- [ ] T-SHELL-06 (S) Form helpers (RHF + Zod resolver, inline error pattern, focus first invalid) — tests SHELL-021
## Data and auth plumbing
- [ ] T-SHELL-07 (M) API client: fetch wrapper, single-flight refresh, error envelope, request id — deps: T-AUTH-06
- [ ] T-SHELL-08 (M) Auth provider, `/me` loading, permission hook, route guard, returnTo handling — tests SHELL-005/006/007
- [ ] T-SHELL-09 (S) Route table from PAGES.md; role landing logic incl. multi-role and override — tests SHELL-001/002
- [ ] T-SHELL-10 (M) SSE client hook with reconnect/resync; offline banner; `useOnline`
## Pages
- [ ] T-SHELL-11 (M) Profile page (details, security tab: password, MFA, sessions; preferences: timezone, channels, quiet hours) + API `PATCH /me`, `PUT /me/preferences` — tests SHELL-008..010, 029
- [ ] T-SHELL-12 (M) Notification centre and bell dropdown (consumes module 12 APIs) — tests SHELL-011
- [ ] T-SHELL-13 (M) Global search API (`/search`) with permission filtering and PII masking, results page, command palette — tests SHELL-012..015
- [ ] T-SHELL-14 (S) Error pages 401/403/404/500, maintenance page; Help/About; `/app/config`, `/health` — tests SHELL-016/018/031/032
## PWA and quality
- [ ] T-SHELL-15 (M) PWA manifest, Workbox service worker (app shell cache, update prompt), install prompt
- [ ] T-SHELL-16 (S) i18n scaffold (i18next), timezone and `<time>` helpers — tests SHELL-028
- [ ] T-SHELL-17 (M) Pattern gallery page with accessibility lint; visual snapshots at 360 and 1280 — tests SHELL-024/025
- [ ] T-SHELL-18 (S) Performance budget and route-level code splitting — tests SHELL-026
- [ ] T-SHELL-19 (S) Browser matrix smoke tests (Chrome, Edge, Safari, Firefox) — tests SHELL-027
- [ ] T-SHELL-20 (S) Mobile shell variants: gate, panel, candidate homes with offline indicator — tests SHELL-030
