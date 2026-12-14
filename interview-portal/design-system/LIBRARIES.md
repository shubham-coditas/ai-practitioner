# Library Policy and Approved List

**Rule:** no dependency is added unless it passes the vetting below and is recorded here. Prefer the platform (HTML, CSS, native `<dialog>`, `Intl`, `fetch`) over a library. Prefer one well-known library over several niche ones.

## 1. Vetting criteria (all must pass)
| # | Criterion | Threshold |
|---|---|---|
| 1 | Popularity | ≥ 5,000 GitHub stars **and** ≥ 500,000 weekly npm downloads (scoped packages inherit the parent repo's stars if the same org publishes them) |
| 2 | Maintenance | Latest release within the last 12 months; repository not archived; recent commits; more than one maintainer or organisational backing |
| 3 | License | MIT, Apache-2.0, ISC or BSD. No GPL/AGPL/unknown licences |
| 4 | Compatibility | Supports the project's runtime versions (React 19, Vite, current Node LTS, TypeScript types included); no peer-dependency overrides needed |
| 5 | Security | `npm audit` shows no high or critical issues; no unexplained postinstall scripts; no known unpatched CVEs |
| 6 | Size and cost | Bundle impact reviewed (tree-shakeable, within budget); no heavy transitive tree |
| 7 | Fit | Solves a real need that the platform or an already-approved library cannot |

**Exception classes (each needs a written entry and user sign-off):** (a) *mature-stable*: feature-complete, no open security issues, ≥ 10M weekly downloads, older release allowed; (b) *official vendor SDK*: published by the service vendor (Anthropic, AWS, Azure, Firebase) where no better route exists, star count waived; (c) *security-critical reference implementation*: actively released, ≥ 10M weekly downloads, where a hand-rolled version would be riskier (e.g. OpenID client).

**Mature-stable exception (detail):** a library that is feature-complete and has ≥ 10 million weekly downloads may have an older last release if there are no open security issues. The exception must be written in the table below with the reason.

**Look it up, don't guess.** Check live numbers before adding anything:
```
gh api repos/<owner>/<repo> --jq '[.stargazers_count,.pushed_at,.archived,.license.spdx_id]'
npm view <pkg> version time.modified license peerDependencies
curl -s https://api.npmjs.org/downloads/point/last-week/<pkg>
npm audit
```
If a library fails, find an alternative that passes; do not lower the bar. If none exists, build the small piece in-house or ask the team.

## 2. Approved list (verified 2026-12-14)
Stack assumption (pending the technical plan): **React + TypeScript + Vite**, styled with our own CSS tokens (no Tailwind needed). If the team prefers Tailwind, it is approved, but use one styling approach, not both.

| Need | Library | Stars | Weekly downloads | Latest release | License | Status |
|---|---|---|---|---|---|---|
| UI framework | react / react-dom 19 | very high (facebook/react) | 293M | 2026-10 | MIT | Approved |
| Build tool | vite | 84.6k | 315M | 2026-12 | MIT | Approved |
| Language | typescript | 112k | 485M | 2026-07 | Apache-2.0 | Approved |
| Routing | react-router-dom 7 | 56.7k | 61M | 2026-11 | MIT | Approved |
| Server state | @tanstack/react-query 5 | 50.8k | 98M | 2026-12 | MIT | Approved |
| Tables | @tanstack/react-table | 28.8k | 41M | 2026-10 | MIT | Approved |
| Forms | react-hook-form | 44.9k | 70M | 2026-12 | MIT | Approved |
| Validation | zod | 44.6k | 481M | 2026-10 | MIT | Approved |
| Accessible primitives (menu, popover, tabs, tooltip, select) | @radix-ui/react-* | 19.8k | 105M (dialog) | 2026-12 | MIT | Approved (dialogs can use native `<dialog>`) |
| Icons | lucide-react | 26.5k | 151M | 2026-12 | ISC | Approved (shell uses an inline SVG sprite) |
| Dates | date-fns 4 | 36.7k | 131M | 2026-05 | MIT | Approved |
| Charts | recharts | 27.9k | 72M | 2026-11 | MIT | Approved |
| Calendar views | @fullcalendar/react | 20.8k | 3.1M | 2026-11 | MIT | Approved |
| QR scanning (camera) | html5-qrcode | 6.3k | 2.1M | 2026-12 | Apache-2.0 | Approved |
| QR generation | qrcode | 8.2k | 45M | 2024-08 | MIT | **Approved by mature-stable exception** (45M weekly downloads, feature-complete, no open security issues). Prefer generating QR images server-side where possible |
| Client state (only if needed) | zustand | 59.2k | 102M | 2026-11 | MIT | Approved |
| i18n | i18next | 8.7k | 41M | 2026-12 | MIT | Approved |
| Unit tests | vitest | 17.7k | 207M | 2026-11 | MIT | Approved |
| Component tests | @testing-library/react | 19.7k | not checked | 2026-08 | MIT | Approved (check downloads at install) |
| API mocking | msw | 18.4k | 39M | 2026-12 | MIT | Approved |
| E2E tests | @playwright/test | 102k | 148M | 2026-12 | Apache-2.0 | Approved |
| Component docs (optional) | storybook | 91.9k | not checked | 2026-12 | MIT | Approved if used |
| Alternative styling | tailwindcss 4 | 99.2k | 200M | 2026-11 | MIT | Approved alternative |
| HTTP | native `fetch` | n/a | n/a | n/a | n/a | Default. `axios` (109k stars) is approved only if interceptors are really needed |

**Must still be vetted at install time:** any date-picker, any PDF or XLSX library, a virus-scan client (ClamAV is called over its socket protocol), a metrics library, and any package not listed here.

### 2b. Backend and tooling list (verified 2026-12-14)
Stack proposal: **Node.js LTS + TypeScript, NestJS, PostgreSQL, Redis, BullMQ**. Org inheritance applies to first-party add-ons (e.g. `@nestjs/*` inherits nestjs/nest, `@hookform/resolvers` inherits react-hook-form).

| Need | Library | Stars | Weekly downloads | Latest release | License | Status |
|---|---|---|---|---|---|---|
| API framework | @nestjs/core (+ @nestjs/config, jwt, swagger, throttler, terminus, bullmq) | 77.2k | 26.5M | 2026-11 | MIT | Approved |
| Alt. HTTP engine | fastify (Nest adapter) | 37.5k | 25.3M | 2026-12 | MIT | Approved |
| ORM / SQL | drizzle-orm + drizzle-kit | 36.6k | 54.4M | 2026-10 | Apache-2.0 / MIT | Approved (raw SQL migrations for exclusion constraints, ranges, partitions) |
| DB driver | pg | 13.3k | 115M | 2026-09 | MIT | Approved |
| Job queue | bullmq | 9.7k | 15.3M | 2026-12 | MIT | Approved |
| Redis client | ioredis | 15.4k | 48M | 2026-12 | MIT | Approved |
| Logging | pino | 18.3k | 87.7M | 2026-10 | MIT | Approved |
| JWT/JOSE | jose | 7.9k | 266M | 2026-12 | MIT | Approved |
| Email | nodemailer | 17.7k | 44.4M | 2026-12 | MIT-0 | Approved |
| HTTP hardening | helmet | 10.8k | 26M | 2026-12 | MIT | Approved |
| CSV parsing | papaparse | 13.6k | 29M | 2026-11 | MIT | Approved |
| Error monitoring | @sentry/node | 8.8k | 62M | 2026-12 | MIT | Approved |
| API tests | supertest | 14.4k | 29.4M | 2026-11 | MIT | Approved |
| Offline storage (PWA) | dexie | 14.7k | 3.9M | 2026-10 | Apache-2.0 | Approved |
| Service worker | workbox-build / workbox-window | 13.1k | 13.4M | 2026-05 | MIT | Approved |
| Lint/format/dev | eslint, prettier, tsx | 27.7k / 52.8k / 12.4k | very high | 2026-12 | MIT | Approved |
| Anthropic API | @anthropic-ai/sdk | 2.2k | 84.5M | 2026-12 | Apache-2.0 | **Exception (b): official vendor SDK** |
| Object storage | @aws-sdk/client-s3 or @azure/storage-blob behind a `StorageProvider` interface | 3.7k / 2.3k | 84M / 17.9M | 2026-12 / 2026-09 | Apache-2.0 / MIT | **Exception (b)**; cloud not chosen yet |
| Push (FCM) | firebase-admin | 1.7k | 16.6M | 2026-12 | Apache-2.0 | **Exception (b)** |
| SSO (OIDC) | openid-client | 2.5k | 29M | 2026-11 | MIT | **Exception (c)** |

**Replaced by platform or in-house code (so no dependency):** password hashing via `node:crypto` (argon2id if the Node LTS provides `crypto.argon2`, otherwise scrypt); TOTP via `node:crypto` HMAC checked against RFC 6238 test vectors; `.ics` generation with a small tested RFC 5545 function; Zod validation pipe for Nest (about 15 lines); git hooks through `core.hooksPath`; integration-test database from CI service containers or docker-compose; workspaces through npm workspaces.

## 3. Rejected or not allowed
| Library | Reason |
|---|---|
| qr-scanner | Last release 2022-11; 2.9k stars |
| jsqr | Last release 2021-04; 4.1k stars |
| @zxing/browser, zxing-js/library | 2.95k stars (below threshold), pre-1.0 |
| qrcode-generator | 2.4k stars (below threshold) |
| paulmillr/qr | 395 stars |
| argon2 | 2.2k stars (below threshold); use node:crypto instead |
| bcrypt | Last release 2025-05 (older than 12 months), 8.8M downloads (below exception bar) |
| otplib, otpauth | 2.3k and 1.5k stars; TOTP done in-house on node:crypto |
| pg-boss | 4.2k stars; BullMQ chosen instead |
| ical-generator | 859 stars; small in-house `.ics` writer |
| exceljs | Last release 2023-10 and a heavy dependency tree. XLSX import is deferred; CSV only (papaparse) until an XLSX library is vetted |
| nestjs-zod | 1.1k stars; in-house Zod pipe |
| vite-plugin-pwa | 4.3k stars; use Workbox directly |
| prom-client | Last release 2024-06, 3.5k stars; logs plus Sentry in phase 1, metrics library vetted later |
| husky | Last release 2024-11; native git hooks |
| testcontainers | 2.7k stars; CI service containers |
| Any UI kit that brings its own theme (Material UI, Ant Design, Bootstrap) | Conflicts with the Coditas design tokens and doubles styling systems |
| Any library with < 5k stars or < 500k weekly downloads | Fails criterion 1 unless a written exception is approved |

## 4. Open decisions (need the technical plan)
- **Mobile apps** (Gatekeeper offline scanning, panel, candidate): proposal is an installable PWA reusing this design system (Workbox + Dexie + html5-qrcode, all vetted above). React Native with Expo (54k stars) is the alternative if native camera or background sync proves insufficient.
- **Realtime** transport (SSE vs WebSocket library) and **job queue** libraries are backend choices and need their own vetting.

## 5. Decision log (append, newest first)
| Date | Library | Decision | Evidence | By |
|---|---|---|---|---|
| 2026-12-14 | initial list above | Approved/rejected as shown | GitHub API and npm registry queried on this date | Claude, pending team review |
