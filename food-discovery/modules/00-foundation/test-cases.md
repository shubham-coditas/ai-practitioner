# 00 Foundation: Test cases
Status: todo · Spec: [spec.md](spec.md) · Levels: U unit (001-049), I integration (050-099), E Playwright (100+)
Each P0/P1 ID must have an automated test with the ID in its name. Status per test: todo | red | green.

| ID | Level | Priority | Maps to | Given / When / Then | Status |
|---|---|---|---|---|---|
| FND-001 | U | P0 | R9 | Given env without DB_NAME, when config loads, then it raises an error naming DB_NAME | todo |
| FND-002 | U | P0 | R9 | Given .env.example keys, when compared with settings reads, then every key in settings is listed in .env.example | todo |
| FND-003 | U | P0 | R1 | Given `Asha@Example.COM`, when normalised, then `asha@example.com` | todo |
| FND-004 | U | P0 | R1 | Given an email over 254 chars, when validated, then VALIDATION_FAILED | todo |
| FND-005 | U | P0 | R2 | Given password `short`, when validated, then details `{password: min_length_10}` | todo |
| FND-006 | U | P0 | R2 | Given password of 129 chars, when validated, then VALIDATION_FAILED | todo |
| FND-007 | U | P0 | R5 | Given 5 failures in 15 min, when a 6th attempt is made, then TOO_MANY_ATTEMPTS | todo |
| FND-008 | U | P0 | R5 | Given block of 15 min passed, when attempt is made, then allowed | todo |
| FND-009 | U | P0 | R10 | Given any error, when rendered, then body has keys error.code, error.message, error.details | todo |
| FND-010 | U | P0 | R6 | Given signup body with role ops, when validated, then VALIDATION_FAILED | todo |
| FND-011 | U | P1 | E5 | Given malformed JSON, when parsed, then 400 VALIDATION_FAILED | todo |
| FND-012 | U | P0 | R11 | Given a datetime, when stored, then it is UTC aware | todo |
| FND-013 | U | P0 | R3 | Given a password, when saved, then stored value is not the plain text and verifies | todo |
| FND-014 | U | P1 | R5 | Given login errors, when logged, then no password or body text appears in log output | todo |
| FND-015 | U | P1 | R8 | Given a view without explicit permission_classes, when checked, then the test fails | todo |
| FND-016 | U | P1 | FE R1/R2 | Given zod schemas, when given the same inputs as FND-003 and FND-005, then the same results | todo |
| FND-050 | I | P0 | AC1 | Given fresh test DB, when migrate runs, then no error | todo |
| FND-051 | I | P0 | AC3 | Given seed run twice, when users counted, then exactly 10 with fixed UUIDs | todo |
| FND-052 | I | P0 | AC4 | Given signup `Asha@Example.COM`, when POST, then 201 and stored email lower-cased | todo |
| FND-053 | I | P0 | AC4, E1 | Given existing `asha@example.com`, when signup with `ASHA@example.com`, then 409 EMAIL_TAKEN | todo |
| FND-054 | I | P0 | R4 | Given `nobody@example.com`, wrong password, when login, then 401 INVALID_CREDENTIALS | todo |
| FND-055 | I | P0 | AC5 | Given seeded customer, when login then /auth/me, then id and role customer | todo |
| FND-056 | I | P0 | E2 | Given inactive user with right password, when login, then 403 ACCOUNT_INACTIVE | todo |
| FND-057 | I | P0 | R12 | Given session idle 61 min (time mocked), when /auth/me, then 401 NOT_AUTHENTICATED | todo |
| FND-058 | I | P0 | R12 | Given activity every 30 min, when 2 hours, then session still valid | todo |
| FND-059 | I | P0 | AC6 | Given customer, when GET /users, then 403 NOT_AUTHORIZED | todo |
| FND-060 | I | P0 | AC7 | Given ops, when GET /users?page_size=500, then 200 and page_size capped at 100 | todo |
| FND-061 | I | P0 | R7 | Given no session, when GET /auth/me, then 401 NOT_AUTHENTICATED | todo |
| FND-062 | I | P0 | R8 | Given all URL patterns, when walked, then each has an explicit permission class | todo |
| FND-063 | I | P0 | AC8 | Given unknown URL, when GET, then 404 with error envelope | todo |
| FND-064 | I | P0 | AC9, E3 | Given DB stopped (mocked), when GET /health, then 503 DB_UNAVAILABLE | todo |
| FND-065 | I | P0 | R5 | Given 5 wrong logins, when 6th, then 429 TOO_MANY_ATTEMPTS | todo |
| FND-066 | I | P1 | security | Given login success, when Set-Cookie read, then HttpOnly and SameSite=Lax | todo |
| FND-067 | I | P1 | AC3 | Given DJANGO_DEBUG=False, when seed runs, then it refuses | todo |
| FND-068 | I | P1 | AC7 | Given 2,000 seeded users, when GET /users, then responds under 300 ms | todo |
| FND-100 | E | P0 | AC10 | Given no session, when visiting /, then sign-in screen shows with labels | todo |
| FND-101 | E | P0 | AC11 | Given seeded customer, when signing in, then /home shows customer role | todo |
| FND-102 | E | P0 | AC11 | Given seeded cook, rider and ops, when each signs in, then each reaches /home with its role | todo |
| FND-103 | E | P0 | AC4 | Given sign-up form valid, when submitted, then account created and /home shown | todo |
| FND-104 | E | P0 | AC10 | Given wrong password, when submitted, then single alert message with no field hint | todo |
| FND-105 | E | P1 | AC10 | Given server down, when submitted, then error message with Retry | todo |
| FND-106 | E | P1 | AC10 | Given offline, when page loads, then offline banner and disabled button | todo |
| FND-107 | E | P1 | AC10 | Given invalid email in sign-up, when tabbing, then focus moves to first invalid field | todo |
| FND-108 | E | P1 | a11y | Given sign-in, when axe scan runs, then zero serious or critical violations | todo |
