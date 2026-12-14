# 01 Authentication: Delivery Plan
Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md) · Tasks: [tasks.md](tasks.md) · Master plan: [../../plan.md](../../plan.md)
**Milestone:** M0 (weeks 1–4) · **Depends on:** platform kernel, Redis, outbox · **Blocks:** everything

## Approach
- NestJS `AuthModule` with guards, no passport-style packages. Access tokens are signed JWTs (`jose`, ES256, `kid` header, key rotation support). Refresh tokens are 32-byte random values stored hashed, rotated on every use, grouped in token families for reuse detection.
- Password hashing with `node:crypto` (argon2id if the chosen Node LTS has `crypto.argon2`, otherwise scrypt with OWASP parameters). Breached-password check against a bundled top-N list (no external call).
- SSO through `openid-client` (library exception, see LIBRARIES.md) with state, nonce and PKCE; only pre-invited users can sign in.
- Candidate access uses hashed one-time codes and links with a narrow scope claim (`availability`, `checkin`, `interview_view`) and a 2 h session; they never reach staff endpoints.
- TOTP implemented in-house on `node:crypto` HMAC and verified against RFC 6238 test vectors.
- Rate limiting and lockout use Redis counters (ioredis) behind a small throttle service; per-account lock state lives in the database.
- Email is sent through the notification module's mandatory-template path (module 12 provides the minimum email sender in M0).

## Design points
- Cookies: refresh token in httpOnly, Secure, SameSite cookie scoped to `/auth`; access token in memory only (web). Mobile PWA uses the same flow.
- Token claims: `sub`, `org`, `roles` version (`rv`), `scope` (staff or candidate), `exp`. Permissions are not embedded; guards read them from a cache keyed by `(user, rv)` (module 14).
- Constant-time responses for unknown users; identical error body for locked and invalid credentials.
- Refresh grace window (10 s) handled with a `rotated_at` plus `replaced_by` pointer to tolerate parallel tabs.
- Kiosk devices get long-lived revocable device tokens with a `kiosk` scope.

## Data and migrations
`credentials`, `sso_identities`, `refresh_tokens`, `password_reset_tokens`, `invites` (shared with module 14), `candidate_access`, `login_attempts`, `mfa_secrets`, `kiosk_devices`. Indexes on token hashes, `user_id`, `family_id`.

## Frontend
Login, candidate access (email → OTP or link), accept invite, forgot/reset password, MFA setup/verify, session-expired modal, My sessions (in profile). All use `layout.html` public variant and form pattern.

## Risks
| Risk | Mitigation |
|---|---|
| Token theft | Short access token, rotating refresh with reuse detection, httpOnly cookie, CSRF protection |
| User enumeration | Identical responses and timing, tests AUTH-003/041/081 |
| SSO misconfiguration | Domain allow-list, verified email claim required, no auto-provisioning |
| Email delivery delay breaks login | OTP resend after 60 s, delivery status visible to admins |

## Definition of done
All P0 and P1 cases in `test-cases.md` automated and green; security checklist (cookies, CSRF, rate limits, audit events) verified; OpenAPI published; runbook for key rotation written.
