---
name: sdd-nfr-testing
description: Use to plan and run non-functional tests - accessibility, performance and load, visual regression, cross-browser and responsive, resilience to third-party failure. Triggers - "accessibility test", "performance", "load test", "lighthouse", "visual regression", "cross browser", "axe".
---
# Non-functional testing
Add NFR test IDs to `test-cases.md` (range 200+) from the spec's non-functional section; every budget must be a number.
- **Accessibility**: automated axe via Playwright on each key page and state (empty, error); keyboard-only journey test; manual screen-reader smoke before release. WCAG 2.2 AA.
- **Performance**: budgets (e.g. LCP, API p95, bundle size) in the spec; measure with Lighthouse CI and an API load test (k6 or similar, vetted first) against staging-like data volume; fail CI on regression.
- **Visual regression**: Playwright screenshots of design-system components and key screens, stable fixtures, reviewed diffs.
- **Cross-browser/responsive**: Playwright projects for chromium, firefox, webkit and mobile viewports on the main journeys only.
- **Resilience**: tests where third-party APIs time out, return errors or rate-limit; app shows fallback and recovers.
New tools need `sdd-library-vetting` first.
