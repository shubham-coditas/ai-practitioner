# 01 Authentication

**Purpose:** prove who the user is. Authorization (what they may do) is in [module 14](../14-users-roles-authorization/README.md).

## Functional requirements
- FR1 Staff login: email + password, and SSO (Google/Microsoft); SSO restricted to allowed email domains.
- FR2 Candidate access: magic link or OTP (email, SMS later); no password. Links are scoped to one candidate, short-lived, single-use for login; OTP 6 digits, 10 min, max 5 tries.
- FR3 Invite acceptance: invited staff set a password (or link SSO) from a one-time token.
- FR4 Forgot/reset password by emailed single-use token (expires 30 min); reset revokes all sessions.
- FR5 Change password (needs current password); password policy: min 10 chars, breached-list check.
- FR6 JWT access token (15 min) + rotating refresh token (7 days, revocable, reuse detection). Web: refresh in httpOnly secure cookie. Mobile: secure storage.
- FR7 Lockout: 5 failed attempts → 15 min lock; rate limit by IP and account; generic error messages (no user enumeration).
- FR8 Logout (this device) and logout all devices; session list with revoke.
- FR9 MFA (TOTP) for Super Admin/Admin: required; optional for others (phase 1 optional, confirm).
- FR10 Kiosk/Gatekeeper device login: long-lived device token bound to a device, revocable by Admin.

## Data
Credential, RefreshToken(device, ip, revoked_at), PasswordResetToken, Invite, MagicLink/Otp, LoginAttempt, SsoIdentity, MfaSecret, DeviceToken.

## Events
`login.success`, `login.failed`, `account.locked`, `password.reset`, `session.revoked`.

## Pages
Login (staff), Candidate access (enter email → OTP / magic link landing), Accept invite / set password, Forgot password, Reset password, MFA setup & verify, Session expired, My sessions (inside Profile, see 15).

## Acceptance criteria
- Wrong email and wrong password give the same message and timing.
- Reused refresh token revokes the whole token family.
- Magic link used twice or after expiry is rejected with a "request a new link" page.

## Open questions
- Mandatory MFA for admins in phase 1? Allowed SSO domains? SMS OTP provider?

**Detailed spec:** [spec.md](spec.md)
**Test cases:** [test-cases.md](test-cases.md)
**Plan:** [plan.md](plan.md) · **Tasks:** [tasks.md](tasks.md)
