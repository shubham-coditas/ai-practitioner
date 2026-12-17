---
name: sdd-library-vetting
description: Use before adding ANY new dependency to a project in this monorepo (npm or pip), including Playwright, map SDKs, UI kits, test plugins. Checks necessity, licence, maintenance, size and security, then records approval. Triggers - "install", "add library", "npm install", "pip install", "which library".
---
# Library vetting
Never install first. Steps:
1. **Need**: can the stdlib, existing dependency or ~50 lines solve it? If yes, stop.
2. **Candidates**: pick at most 2-3. Check: licence (MIT/Apache/BSD ok; GPL/AGPL/unknown need user decision), last release and commit activity, open critical issues, weekly downloads, bundle size (frontend), TypeScript types, maintainers.
3. **Local-only check**: reject libraries/SDKs that require an account, API key, login, telemetry to a vendor, or a hosted service, unless the owner explicitly approves.
3b. **Security**: check known advisories (`npm audit` / `pip-audit` after install in a scratch step), transitive dependency count, install scripts.
4. **Fit**: works with the Constitution stack and design system; for maps/places APIs also record pricing, rate limits, terms of use on caching, and a fallback.
5. **Recommend** one with the reason, in 5 lines, and **ask the user**.
6. After approval: pin the version, install, and add a row to `design-system/LIBRARIES.md` (library, version, purpose, licence, vetted date, notes).
