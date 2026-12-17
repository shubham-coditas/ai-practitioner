# 00 Foundation: Tasks
Status: todo · Spec: [spec.md](spec.md) · Plan: [plan.md](plan.md) · Tests: [test-cases.md](test-cases.md)
Each task ends with its listed tests green and its box ticked. Gate B: user approves spec, test cases and tasks before T-FND-01 starts.

| Task | Size | Depends | Tests | Done |
|---|---|---|---|---|
| T-FND-01 Repo setup: .gitattributes, .gitignore for .env, folder skeleton, commands table in CONSTITUTION | S | - | - | [ ] |
| T-FND-02 Vet and record libraries (backend and frontend) in design-system/LIBRARIES.md | S | 01 | - | [ ] |
| T-FND-03 Config loader and .env.example, fail-fast on missing keys | S | 02 | FND-001, FND-002 | [ ] |
| T-FND-04 Email and password rules (service layer) | S | 03 | FND-003 to 006, 010, 013 | [ ] |
| T-FND-05 Error envelope and exception handler | S | 03 | FND-009, FND-011, FND-063 | [ ] |
| T-FND-06 User model and first migration | S | 04 | FND-050, FND-012 | [ ] |
| T-FND-07 Login throttle service (cache-based) | M | 04 | FND-007, 008, FND-014 | [ ] |
| T-FND-08 Signup, login, logout, me endpoints with explicit permissions | M | 05, 06, 07 | FND-052 to 057, FND-061, FND-065, FND-066 | [ ] |
| T-FND-09 Users list endpoint (ops, paginated, capped) | S | 08 | FND-059, FND-060, FND-068 | [ ] |
| T-FND-10 Health endpoint | S | 05 | FND-064 | [ ] |
| T-FND-11 Permission walk test and undeclared-permission guard | S | 08, 09 | FND-015, FND-062 | [ ] |
| T-FND-12 Seed command, idempotent, refuses in production mode | S | 06 | FND-051, FND-067 | [ ] |
| T-FND-13 Frontend scaffold (Vite, TS, eslint, prettier, Vitest) and API client | M | 02 | FND-016 | [ ] |
| T-FND-14 Sign-in and sign-up screens with states | M | 13, 08 | FND-100, FND-103, FND-104, FND-105, FND-107 | [ ] |
| T-FND-15 Session guard and role home placeholder | S | 14 | FND-101, FND-102 | [ ] |
| T-FND-16 Offline banner and states | S | 15 | FND-106 | [ ] |
| T-FND-17 Playwright wiring and accessibility scan | S | 15 | FND-108 | [ ] |
| T-FND-18 Commands table, README run steps, demo data note | S | 17 | - | [ ] |

Notes: unit tests (T-03 to T-07) come before endpoints. Red first for every task (sdd-tdd). Each task is one commit (sdd-git).
