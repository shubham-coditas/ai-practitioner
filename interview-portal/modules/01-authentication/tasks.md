# 01 Authentication: Tasks
Plan: [plan.md](plan.md) · Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md). Sizes: S ≤ 1 d, M 2–3 d, L 4–5 d.

## Database
- [ ] T-AUTH-01 (M) Migrations: credentials, sso_identities, refresh_tokens, password_reset_tokens, candidate_access, login_attempts, mfa_secrets, kiosk_devices with indexes (deps: T-PLAT-04/05)
## Core services
- [ ] T-AUTH-02 (M) Password service: hash/verify with node:crypto, policy validator, breached list, history of last 5 — tests AUTH-045
- [ ] T-AUTH-03 (M) Token service: JWT sign/verify with jose, key rotation (`kid`), refresh issue/rotate/revoke, family reuse detection, 10 s grace — tests AUTH-020..025
- [ ] T-AUTH-04 (M) Throttle and lockout service (Redis counters per IP and account, 5 attempts → 15 min), generic errors — tests AUTH-004/005/009
- [ ] T-AUTH-05 (M) `AuthGuard` (staff JWT), candidate-scope guard, kiosk-scope guard, partial-token (MFA pending) handling — tests AUTH-074/087/088/093
## Endpoints
- [ ] T-AUTH-06 (M) POST /auth/login, /auth/refresh, /auth/logout, /auth/logout-all, GET/DELETE /me/sessions — tests AUTH-001..003, 026..029
- [ ] T-AUTH-07 (M) Forgot/reset/change password with single-use tokens and session revocation — tests AUTH-040..046
- [ ] T-AUTH-08 (M) Invite acceptance endpoints (shares `invites` with module 14) — tests AUTH-050..054
- [ ] T-AUTH-09 (L) SSO (Google, Microsoft) with openid-client: state, nonce, PKCE, domain allow-list, subject matching — tests AUTH-060..065 (deps: library exception approved)
- [ ] T-AUTH-10 (M) TOTP in-house (RFC 6238 vectors), setup/confirm/verify, recovery codes, MFA-required roles — tests AUTH-070..074
- [ ] T-AUTH-11 (M) Candidate access: request/verify OTP and magic link, scopes, burn-after-5-attempts, enumeration-safe — tests AUTH-080..088
- [ ] T-AUTH-12 (S) Kiosk device registration, login, revoke — tests AUTH-090..093
## Cross-cutting
- [ ] T-AUTH-13 (S) CSRF protection and cookie flags (httpOnly, Secure, SameSite), CORS allow-list, helmet headers — tests AUTH-030/103
- [ ] T-AUTH-14 (S) Emit and audit events (`auth.*`) and security alert on refresh reuse — tests AUTH-104
- [ ] T-AUTH-15 (S) Mandatory email templates (invite, reset, OTP, lock notice) via module 12 minimal sender
## Frontend (design-system forms)
- [ ] T-AUTH-16 (M) Login page, forgot/reset, accept-invite pages with strength meter — tests AUTH-100
- [ ] T-AUTH-17 (M) Candidate access pages (email → OTP boxes → link landing, resend timer)
- [ ] T-AUTH-18 (M) MFA setup and verify pages, recovery codes download
- [ ] T-AUTH-19 (S) Session-expired modal with return-to-route; sessions list in profile — tests AUTH-101
## Quality
- [ ] T-AUTH-20 (M) Integration tests for all P0/P1 cases; timing-equality test for unknown user
- [ ] T-AUTH-21 (S) Load test login p95 < 400 ms — tests AUTH-102
- [ ] T-AUTH-22 (S) Key-rotation runbook and secrets handling doc
