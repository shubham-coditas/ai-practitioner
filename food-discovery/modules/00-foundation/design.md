# 00 Foundation: Design (UI/UX)
Status: Draft · Spec: [spec.md](spec.md) · Uses: ../../design-system/DESIGN-SYSTEM.md
Scope: the minimal screens to prove sign-in works for each role. The customer-facing design comes in module 01.

## 1 Users and journeys
- Visitor opens `/`. No session → sign-in screen.
- New customer taps "Create account" → sign-up → lands on the customer placeholder home.
- Seeded user signs in → lands on the home route for their role (customer, cook, rider, ops).
- Failure paths: wrong password, locked-out email, server down (shows error with retry).

## 2 Screens
| Screen | Route | Purpose | Primary action | Spec AC |
|---|---|---|---|---|
| Sign in | /sign-in | Sign in with email and password | Sign in | AC5, AC10, AC11 |
| Sign up | /sign-up | Create a customer account | Create account | AC4, AC10 |
| Home placeholder | /home | Shows the signed-in user's role and name only | Sign out | AC5 |

## 3 Per-screen detail
Sign in and sign up: single column, centred, max width 360 px on mobile, 420 px on desktop. Fields: email, password (sign up also name). Labels above fields, not placeholders. Error text sits below the field and is linked with aria-describedby. Primary button full width. Copy comes from message keys (`auth.signin.title`, `auth.error.invalid_credentials`), not inline strings.
Home placeholder: role name, display name, sign-out button. No other content in this module.

## 4 States
- Default: form empty, button enabled.
- Loading: button shows a spinner and is disabled; fields stay readable.
- Empty: not applicable to forms; home placeholder shows "No content yet" text.
- Error (validation): inline text under the field; focus moves to the first invalid field.
- Error (`INVALID_CREDENTIALS`): one message above the form, no hint which field was wrong.
- Error (`TOO_MANY_ATTEMPTS`): message with the time to wait.
- Error (server or `DB_UNAVAILABLE`): message plus a Retry button.
- Offline: banner "You are offline. Sign in needs a connection to this computer's server." Button disabled.
- No-permission: visiting /home without a session redirects to /sign-in.
- Success: redirect to the role home route.

## 5 Accessibility
- Tab order follows the visual order: fields, then primary button, then secondary link.
- Visible focus ring on every interactive element, at least 2 px, contrast 3:1 against the background.
- Form fields have visible labels; errors are announced (role="alert" for the top message).
- Text contrast at least 4.5:1 for body text.
- No motion beyond the spinner; respects prefers-reduced-motion.

## 6 Responsive and performance
- Breakpoints: 360 px (mobile, first), 768 px and up (desktop).
- No images on these screens.
- Budget: first meaningful paint under 1.5 s on localhost; JS bundle for these routes under 150 kB gzipped.

## 7 Analytics events
None in this module.

## Open design questions
- [ ] Q-FND-3 Copy language for the sign-in and sign-up screens: English only (per Q-7). Confirm no Hindi text at module 00.
