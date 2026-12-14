# 01 Authentication: Test Cases
Spec: [spec.md](spec.md). Type: F=functional, N=negative, S=security, E=edge, NF=non-functional. Priority: P0 blocker, P1 high, P2 medium.

## Staff login
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| AUTH-001 | Login with valid credentials | Active staff user | POST /auth/login with correct email/password | 200, access token (15 min), refresh cookie httpOnly+Secure, permissions list returned | F | P0 |
| AUTH-002 | Wrong password | Active user | Login with wrong password | 401 `INVALID_CREDENTIALS`, failed_attempts +1 | N | P0 |
| AUTH-003 | Unknown email gives same response | No such user | Login with unknown email | Same status, message and similar timing as AUTH-002 | S | P0 |
| AUTH-004 | Lockout after 5 failures | Active user | 5 wrong passwords, then the correct one | 6th attempt rejected with same generic error, lock 15 min, email sent to user once | S | P0 |
| AUTH-005 | Lock expires | Locked user | Wait 15 min, login correctly | Login succeeds, counter reset | E | P1 |
| AUTH-006 | Deactivated user cannot login | Deactivated user | Login with correct credentials | 401 generic, no token | N | P0 |
| AUTH-007 | Invited-but-not-activated user | Status invited | Login | 401 generic | N | P1 |
| AUTH-008 | Email is case-insensitive | User `a@x.com` | Login as `A@X.com` | Succeeds | E | P2 |
| AUTH-009 | Per-IP rate limit | None | 11 login requests in 1 min from one IP | 429 `RATE_LIMITED` after 10 | S | P1 |
| AUTH-010 | Password never logged | Logging on | Login, inspect logs | No password or token values in logs | S | P0 |

## Tokens and sessions
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| AUTH-020 | Refresh rotates token | Logged in | POST /auth/refresh | New access and refresh tokens; old refresh marked rotated | F | P0 |
| AUTH-021 | Refresh reuse revokes family | Rotated old token | Reuse old refresh token after grace | 401 `TOKEN_REUSED`, entire family revoked, admin alert event | S | P0 |
| AUTH-022 | Parallel tab refresh within grace | Two tabs | Both refresh within 10 s with same token | Both succeed, no family revocation | E | P1 |
| AUTH-023 | Expired access token | Token older than 15 min | Call API | 401 `TOKEN_EXPIRED` | N | P0 |
| AUTH-024 | Tampered JWT | Valid JWT | Alter payload, call API | 401 | S | P0 |
| AUTH-025 | Clock skew tolerance | Server clock +45 s | Use fresh token | Accepted (skew ±60 s) | E | P2 |
| AUTH-026 | Logout current device | Two sessions | Logout on session A | A's refresh revoked, B still valid | F | P1 |
| AUTH-027 | Logout all devices | Two sessions | POST /auth/logout-all | Both refresh tokens revoked | F | P1 |
| AUTH-028 | Session list and revoke | Two sessions | GET /me/sessions, DELETE other | Other session cannot refresh; current marked "this device" | F | P1 |
| AUTH-029 | Deactivation revokes sessions | Active session | Admin deactivates user, user refreshes | 401; access token works until expiry only | E | P0 |
| AUTH-030 | CSRF protection on cookie endpoints | Browser | Cross-site POST /auth/refresh | Rejected | S | P1 |

## Password reset and change
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| AUTH-040 | Forgot password known email | Active user | POST /auth/forgot-password | 202; email with single-use token (30 min) | F | P0 |
| AUTH-041 | Forgot password unknown email | None | Same call | 202 same body, no email sent | S | P0 |
| AUTH-042 | Reset with valid token | Token issued | POST /auth/reset-password | Password changed, all sessions revoked, token consumed | F | P0 |
| AUTH-043 | Reset token reuse | Used token | Reuse | 400/410 invalid token | N | P0 |
| AUTH-044 | Reset token expired | Token > 30 min old | Use it | Rejected, request-new-link page | N | P1 |
| AUTH-045 | Password policy | Reset flow | Try 9-char, breached, equal-to-email, last-5 reused passwords | Each rejected with `PASSWORD_POLICY` and reason | N | P0 |
| AUTH-046 | Change password | Logged in | Provide wrong current password / correct | Wrong → 401/422; correct → success, other sessions revoked | F | P1 |

## Invite
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| AUTH-050 | Accept invite with password | Valid invite | GET then POST accept | User active with invited roles, can login | F | P0 |
| AUTH-051 | Invite expired (7 d) | Old invite | Open link | 410 `INVITE_EXPIRED` | N | P1 |
| AUTH-052 | Invite revoked | Admin revoked | Open link | Rejected | N | P1 |
| AUTH-053 | Invite already accepted | Accepted | Reopen link | Rejected | N | P1 |
| AUTH-054 | Invite via SSO | Valid invite | Accept using Google with same email | SSO identity linked, active | F | P1 |

## SSO
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| AUTH-060 | SSO login existing user | User with matching identity/email | Complete Google flow | Logged in; subject stored | F | P0 |
| AUTH-061 | SSO unknown user | No user | Complete flow | Denied, no account auto-created | S | P0 |
| AUTH-062 | SSO disallowed domain | Domain not allowed | Complete flow | Denied | S | P0 |
| AUTH-063 | SSO email unverified | Provider claim false | Complete flow | Denied | S | P1 |
| AUTH-064 | SSO state/PKCE tampering | Flow started | Alter state | Rejected | S | P0 |
| AUTH-065 | Provider email changed | Linked subject | User changes email at provider, login | Matched by subject, succeeds | E | P2 |

## MFA
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| AUTH-070 | Admin without MFA forced to set up | Admin role, MFA not set | Login | Partial token, only MFA setup endpoints usable | S | P0 |
| AUTH-071 | MFA setup and verify | Admin | Setup, scan, confirm code | Enabled, recovery codes shown once | F | P0 |
| AUTH-072 | Wrong MFA code | MFA enabled | Verify with wrong code ×5 | Rejected; lockout rules apply | N | P1 |
| AUTH-073 | Recovery code single use | Recovery codes | Use one twice | Second use rejected | S | P1 |
| AUTH-074 | Partial token cannot access API | After password step | Call business API | 401 `MFA_REQUIRED` | S | P0 |

## Candidate access
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| AUTH-080 | Request OTP for known candidate | Candidate exists | POST /candidate-access/request | 202; 6-digit OTP emailed (10 min) | F | P0 |
| AUTH-081 | Request for unknown email | None | Same | 202, nothing sent | S | P0 |
| AUTH-082 | Verify OTP | OTP issued | Submit correct code | Candidate session (2 h, scope-limited) | F | P0 |
| AUTH-083 | OTP 6th attempt | OTP issued | 5 wrong then correct | Code burned, correct rejected, request new | S | P0 |
| AUTH-084 | OTP expired | >10 min | Verify | Rejected | N | P1 |
| AUTH-085 | Magic link single use | Link issued | Open twice | Second rejected with request-new-link page | S | P0 |
| AUTH-086 | Magic link expired | >30 min | Open | Rejected | N | P1 |
| AUTH-087 | Candidate session scope | Candidate session | Call staff endpoint or another candidate's data | 403 | S | P0 |
| AUTH-088 | Availability link token scope | Availability token | Use it on check-in endpoint | 403 | S | P1 |

## Kiosk devices
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| AUTH-090 | Register device | Admin with `device.manage` | POST /kiosk-devices | Token returned once; only hash stored | F | P1 |
| AUTH-091 | Device login | Registered | POST /kiosk-devices/login | Device-scoped token, only kiosk endpoints | F | P1 |
| AUTH-092 | Revoked device | Revoked | Use token | 401 | S | P0 |
| AUTH-093 | Device token on staff API | Device token | Call /users | 403 | S | P0 |

## UI and non-functional
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| AUTH-100 | Login form accessibility | Keyboard only, screen reader | Labels, focus order, errors announced | NF | P1 |
| AUTH-101 | Session-expired modal returns to route | Expire token mid-form | Re-login returns to same route, form kept | F | P1 |
| AUTH-102 | Login latency | 50 concurrent logins | p95 < 400 ms | NF | P2 |
| AUTH-103 | Cookie flags | Inspect cookies | httpOnly, Secure, SameSite set | S | P0 |
| AUTH-104 | Audit events written | Login success/failure, lock, reset | Corresponding audit/auth events exist | F | P1 |
