# 15 Platform Shell: Test Cases
Spec: [spec.md](spec.md). Type: F=functional, N=negative, S=security, E=edge, NF=non-functional. Priority: P0/P1/P2.

| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| SHELL-001 | Landing page per role | One user per role | Login | Admin/Scheduler → /dashboard; Panel → /me/schedule; Gatekeeper → /gate; Cabin Manager → /cabins/board; HM → /review; Candidate → /candidate/interview | F | P0 |
| SHELL-002 | Multi-role landing | User with Panel+Scheduler | Login | Highest-priority role landing, or `landing_override` if set | F | P1 |
| SHELL-003 | Nav shows permitted items only | Scheduler | Open app | No Users/Roles/Audit/Settings entries | F | P0 |
| SHELL-004 | Direct URL to forbidden page | Scheduler | Open /admin/roles | 403 page with home link | S | P0 |
| SHELL-005 | Unauthenticated route | No session | Open /dashboard | Redirect to /login?returnTo=/dashboard; after login returns there | F | P0 |
| SHELL-006 | Session expiry mid-form | Editing a form | Let token+refresh expire, submit | Re-login prompt, form values preserved, returns to route | E | P1 |
| SHELL-007 | Permission revoked mid-session | Logged in | Admin removes permission, user acts | 403 → `/me` refetch → nav updated | E | P1 |
| SHELL-008 | Profile update | Logged in | Change name, phone, timezone | Saved; times re-render in new tz | F | P1 |
| SHELL-009 | Profile security tab | Logged in | Change password, view sessions, revoke | Works as per module 01 | F | P1 |
| SHELL-010 | Notification preferences | Logged in | Toggle channels, quiet hours | Saved; honoured by module 12 | F | P1 |
| SHELL-011 | Notification centre | Unread items | Open bell, mark read, mark all read | Count updates; deep links open entities | F | P1 |
| SHELL-012 | Global search permission filtering | Panel user | Search a candidate name not on their interviews | No result; Scheduler sees it | S | P0 |
| SHELL-013 | Search PII masking | Role without `candidate.pii.read` | Search by phone | Masked values in results | S | P1 |
| SHELL-014 | Search input limits | Any | Query of 1 char, 200 chars | <2 chars: hint; long: truncated safely, no error | E | P2 |
| SHELL-015 | Command palette | Keyboard | Press ⌘/Ctrl+K, type, Enter | Opens result | F | P2 |
| SHELL-016 | Error pages | Trigger 401/403/404/500 | Navigate | Correct page; 500 shows request id; no stack trace | F | P1 |
| SHELL-017 | Offline banner (web) | Network off | Use app | Banner shown; mutations blocked with message | E | P1 |
| SHELL-018 | Maintenance mode | Flag on | Open app | Maintenance page, health endpoint reflects | E | P2 |
| SHELL-019 | Data table behaviours | List with 200 rows | Page, sort, filter, change columns, export | Server-side, state kept in URL, export permission-checked | F | P1 |
| SHELL-020 | Confirm dialog with required reason | Destructive action needing reason | Confirm empty / filled | Empty blocked; filled proceeds | F | P1 |
| SHELL-021 | Form inline validation | Any form | Invalid then valid input | Errors per field, announced to screen readers | F | P1 |
| SHELL-022 | Responsive 360 px | Mobile viewport | Use main pages | No horizontal scroll, nav collapses, tap targets ≥ 44 px | NF | P0 |
| SHELL-023 | Keyboard-only | Keyboard | Tab through nav, tables, dialogs | Logical focus, focus trap in dialogs, visible focus | NF | P0 |
| SHELL-024 | Screen reader basics | NVDA/VoiceOver | Open dashboard | Landmarks, headings, status chips have text alternatives | NF | P1 |
| SHELL-025 | Colour contrast | Audit tool | Check themes | WCAG AA contrast met | NF | P1 |
| SHELL-026 | Initial load | 4G throttle | Cold load | < 3 s to interactive; module code split | NF | P2 |
| SHELL-027 | Browser support | Chrome, Edge, Safari, Firefox (last 2) | Smoke test | All pass | NF | P1 |
| SHELL-028 | i18n readiness | Pseudo-locale | Switch | No hard-coded strings; layout holds with +30% text | NF | P2 |
| SHELL-029 | Timezone display | User tz ≠ org tz | View interview times | Shown in user tz with tz abbreviation | F | P1 |
| SHELL-030 | Mobile app shell by role | Gatekeeper/Panel/Candidate apps | Login | Correct home; offline indicator and pending-sync count visible | F | P1 |
| SHELL-031 | App config and health | Anonymous | GET /app/config, /health | Version and flags returned; health OK | F | P2 |
| SHELL-032 | Help/About | Any | Open | Version, support contact, privacy notice shown | F | P2 |
