# 15 Platform Shell (common pages & UX foundation)

**Purpose:** the minimum shared app frame every module needs.

## Functional requirements
- FR1 App layout: top bar (org, global search, notifications bell, user menu), role-based side navigation, breadcrumbs, responsive (mobile web usable).
- FR2 Role-based landing page after login (see PAGES.md).
- FR3 My Profile: name, phone, photo, password change, MFA, active sessions, notification preferences, timezone.
- FR4 Global search (candidate, interview, user) limited by permission.
- FR5 Standard states: loading, empty, error, offline banner, toast messages, confirm dialogs (destructive actions ask for a reason where required).
- FR6 Error pages: 401 session expired, 403 access denied, 404 not found, 500, maintenance.
- FR7 Standard data table: server paging, sort, filter, column chooser, CSV export (permission-checked).
- FR8 Accessibility (WCAG 2.1 AA), keyboard navigation, i18n-ready strings, date/time shown in the user's timezone.
- FR9 Notification centre page (in-app list, mark read).
- FR10 Help/About: version, support contact, privacy notice, terms.
- FR11 Mobile app shell: Gatekeeper scan home, panel "my day", candidate "my interview"; offline indicator and queue status.

## Pages
Home/landing (by role), My Profile, Notification centre, Global search results, Error pages, Help/About.

## Acceptance criteria
- Every page works at 360 px width and with keyboard only.
- Navigation items appear only for permissions the user holds.

**Detailed spec:** [spec.md](spec.md)
**Test cases:** [test-cases.md](test-cases.md)
**Plan:** [plan.md](plan.md) · **Tasks:** [tasks.md](tasks.md)
