# 01 Authentication: Detailed Spec
Conventions: [SPEC-CONVENTIONS.md](../../SPEC-CONVENTIONS.md). Requirements: [README.md](README.md).

## 1. Scope
In (P1): staff password login, SSO (Google/Microsoft), candidate OTP/magic link, invite acceptance, password reset/change, token refresh, logout, lockout, session management, admin MFA (TOTP), kiosk device login. Out: authorization rules (module 14), SMS OTP (P2), passkeys (P2).

## 2. Actors & permissions
Anonymous (login/reset/access endpoints), any authenticated user (own sessions/profile security), Admin with `device.manage` (kiosk devices).

## 3. Data model
**credentials**: user_id (PK/FK), password_hash (argon2id), password_changed_at, failed_attempts int, locked_until ts, must_change bool.
**sso_identities**: id, user_id, provider enum(google, microsoft), subject, email, unique(provider, subject).
**refresh_tokens**: id, user_id, family_id, token_hash, device_label, ip, user_agent, issued_at, expires_at, rotated_at, revoked_at, replaced_by. Index (user_id), (family_id).
**password_reset_tokens**: id, user_id, token_hash, expires_at, used_at.
**invites**: id, email, role_ids[], token_hash, invited_by, expires_at (7 d), accepted_at, revoked_at.
**candidate_access**: id, candidate_id, kind enum(magic_link, otp), token_or_code_hash, expires_at, attempts, consumed_at, scope enum(availability, checkin, interview_view).
**login_attempts**: id, identifier, ip, success bool, reason, at.
**mfa_secrets**: user_id, secret_enc, confirmed_at, recovery_codes_hash[].
**kiosk_devices**: id, name, token_hash, location, last_seen_at, revoked_at, created_by.

## 4. API
| Method & path | Auth | Purpose |
|---|---|---|
| POST /auth/login | anon | body {email, password} → {access_token, expires_in, user, permissions, mfa_required?} + refresh cookie |
| POST /auth/mfa/verify | partial token | {code} or {recovery_code} |
| POST /auth/mfa/setup, /auth/mfa/confirm | user | returns otpauth URI; confirm with first code |
| GET /auth/sso/:provider/start, /callback | anon | OIDC code flow with state + PKCE; rejects non-allowed domains and unknown users (no auto-create) |
| POST /auth/refresh | cookie/body | rotate refresh token; reuse → revoke family, 401 |
| POST /auth/logout, /auth/logout-all | user | revoke current / all |
| POST /auth/forgot-password | anon | {email}; always 202 |
| POST /auth/reset-password | anon | {token, new_password} |
| POST /auth/change-password | user | {current_password, new_password} |
| GET /invites/:token, POST /invites/:token/accept | anon | show email/roles; set password or link SSO |
| POST /candidate-access/request | anon | {email, purpose}; always 202; sends link/OTP only if candidate exists |
| POST /candidate-access/verify | anon | {token} or {email, otp} → candidate session (access token, scope-limited, 2 h) |
| GET /me/sessions, DELETE /me/sessions/:id | user | list/revoke |
| POST/GET/DELETE /kiosk-devices, POST /kiosk-devices/login | `device.manage` / device | register (returns token once), revoke, device login |

## 5. Rules & validation
- Password: ≥10 chars, not in breached list, not equal to email/name; argon2id; history of last 5 not reusable.
- Lockout: 5 consecutive failures per account → locked 15 min; also throttle 10/min per IP; locked response identical to bad credentials (but sends an email to user once).
- Access token 15 min; refresh 7 d sliding to max 30 d; refresh rotated each use with 10 s grace for parallel tabs.
- Reset token: 32 bytes random, stored hashed, 30 min, single use, invalidates all refresh tokens.
- OTP: 6 digits, 10 min, 5 attempts then code burned; magic link: 32 bytes, 30 min, single use for login, session scope limited to that candidate.
- SSO: only pre-invited active users; email verified claim required.
- MFA: required for roles flagged `mfa_required` (Super Admin, Admin); 30 days remembered device optional (P2). Recovery codes: 10, one-time.
- Deactivated user: all login and refresh fail with generic 401; tokens revoked at deactivation.

## 6. Screens
- **Staff login:** email, password, "Sign in with Google/Microsoft", forgot link. Errors inline, generic. Disabled button while submitting.
- **Candidate access:** email field → "We sent a code/link"; code entry (6 boxes), resend after 60 s.
- **Accept invite:** shows email (read-only), roles, password + confirm with strength meter, or SSO button.
- **Forgot / Reset password:** email only; new password + confirm.
- **MFA setup:** QR, manual key, code box, recovery codes download. **MFA verify:** code box, "use recovery code".
- **Session expired:** modal returning to prior route after re-login.
- **My sessions:** device, IP, last active, "this device" tag, revoke button.

## 7. Workflows
Login: credentials → (lock check) → password verify → (MFA if required) → issue tokens → return permissions. Refresh: validate hash → mark rotated → issue new pair; if `rotated_at` set and beyond grace → revoke family.
Invite: admin creates (module 14) → email → accept → user active → login.

## 8. Events
`auth.login.success|failed`, `auth.account.locked`, `auth.password.reset`, `auth.mfa.enabled`, `auth.session.revoked`, `auth.refresh.reuse_detected` (security alert to admin).

## 9. Edge cases & errors
`INVALID_CREDENTIALS` 401, `ACCOUNT_LOCKED` 401 (same shape), `MFA_REQUIRED` 401 partial, `TOKEN_EXPIRED` 401, `TOKEN_REUSED` 401, `PASSWORD_POLICY` 422, `RATE_LIMITED` 429. Clock skew ±60 s on JWT. User deactivated mid-session: next refresh fails; access token remains valid ≤15 min (acceptable, documented). Two tabs refreshing: grace window. SSO email changed at provider: match on subject, not email.

## 10. Non-functional
Login p95 < 400 ms. Passwords never logged; tokens only hashed in DB. Cookies: httpOnly, Secure, SameSite=Lax (Strict for refresh path). CSRF protection on cookie-authenticated endpoints. TLS only.

## 11. Test scenarios
1 correct login returns permissions; 2 wrong password ×5 locks; 3 same message for unknown email; 4 refresh reuse revokes family; 5 reset invalidates sessions; 6 expired/used magic link rejected; 7 OTP 6th attempt blocked; 8 SSO unknown user denied; 9 admin without MFA cannot reach app; 10 deactivated user cannot refresh.
