# 15 Platform Shell: Detailed Spec
Conventions: [SPEC-CONVENTIONS.md](../../SPEC-CONVENTIONS.md). Requirements: [README.md](README.md).

## 1. Scope
In (P1): web app frame, navigation, route guards, profile, notification centre UI, global search, error pages, shared UI components, mobile app shell. Out: module-specific screens.

## 2. Actors & permissions
All authenticated users. Nav items and search results filtered by permissions from `/me`.

## 3. Data model
Mostly client-side. Server: **user_preferences** (user_id, timezone, locale, theme, notification_prefs jsonb, quiet_hours jsonb, landing_override). **search_index** view/queries over candidates, interviews, users (no separate store in P1).

## 4. API
| Method & path | Permission | Notes |
|---|---|---|
| GET /me | auth | profile, roles, permissions, scopes, preferences |
| PATCH /me | auth | name, phone, photo, timezone, locale |
| PUT /me/preferences | auth | notification channels per event, quiet hours |
| GET /search?q= | auth | returns grouped results: candidates, interviews, users; only entities the caller may read; min 2 chars, max 20 per group |
| GET /app/config | anon | version, feature flags, support contact |
| GET /health | anon | liveness/readiness for ops |

## 5. Rules & validation
- Route guard: no token → /login with `returnTo`; missing permission → 403 page; role landing per table below.
- Landing by role: Super Admin/Admin → /dashboard; Scheduler → /dashboard (ops view); Panel → /me/schedule; Gatekeeper → /gate; Cabin Manager → /cabins/board; Hiring Manager → /review (pending decisions); Candidate → /candidate/interview. Multi-role: highest-priority role or user's `landing_override`.
- Global search: phone/email matches shown masked for roles without `candidate.read` PII.
- Timezone from profile, defaults to org; all timestamps rendered with tz abbreviation.
- Session expiry during form entry preserves form state locally and prompts re-login.

## 6. Screens
- **Layout:** header (logo, org name, search, bell with unread count, avatar menu), left nav (collapsible, role-based), content, toast area; mobile: bottom/hamburger nav.
- **Profile:** tabs Details, Security (change password, MFA, sessions), Preferences (timezone, channels, quiet hours).
- **Notification centre:** list with unread filter, mark read/all read, deep links to entity.
- **Search results:** grouped lists, keyboard navigable (⌘K palette).
- **Error pages:** 401 (re-login), 403, 404, 500 with request_id, offline/maintenance banner.
- **Shared components:** data table (server paging, filters, saved column set), form fields with inline validation, confirm dialog with optional required reason, date-time pickers (tz aware), status chip palette, empty states, skeleton loaders.
- **Mobile app shell:** role-based home (Gatekeeper scan, Panel my day, Candidate my interview), offline indicator with pending-sync count, biometric unlock (P2).

## 7. Workflows
Boot: load config → refresh token → GET /me → build nav/routes → render landing. On 401 from any call: one refresh attempt, else redirect login keeping `returnTo`.

## 8. Events
Client analytics (P2). Server: none beyond audit of preference changes (not audited in P1).

## 9. Edge cases & errors
Permission revoked mid-session → 403 triggers `/me` refetch and nav update. Offline: banner, read cached data where safe, block mutations except queued scans. Unsupported browser notice. Very long names truncate with tooltip.

## 10. Non-functional
WCAG 2.1 AA, keyboard-only operable, responsive from 360 px, first load < 3 s on 4G (code-split by module), i18n-ready (strings externalised), supports last 2 versions of Chrome, Edge, Safari, Firefox.

## 11. Test scenarios
1 each role lands on its page; 2 nav hides unauthorised items; 3 direct URL to forbidden page shows 403; 4 expired session returns to the same route after login; 5 search never returns unreadable entities; 6 360 px layout usable; 7 offline banner and queue count on mobile.
