---
name: sdd-playwright
description: Use to write, run and debug Playwright end-to-end journeys for a project in this monorepo. Covers script structure, locators, seeding, negative paths, geolocation/offline mocks, and running locally and in CI. Triggers - "write e2e", "playwright", "browser test", "journey test".
---
# Playwright E2E
Playwright is a new dependency: run `sdd-library-vetting` and get approval before installing.

## Layout
`e2e/<nn-module>/<id>.spec.ts`, one file per journey. Shared helpers in `e2e/support/` (seed via API, auth state, fixtures). Config `playwright.config.ts` at repo root or `frontend/`.

## Writing rules
- Title starts with test IDs: `test('XXX-100 user completes the main journey', ...)`.
- Locators: `getByRole`, `getByLabel`, `getByText`, `getByTestId` as last resort. No CSS/XPath, no fixed `waitForTimeout`; rely on auto-waiting and `expect(...).toBeVisible()`.
- Each test is independent: seeds its own data through the API or fixtures, no order dependence.
- Cover happy path **and** negative paths: empty results, denied geolocation, offline, server error, invalid input.
- Project specifics: set `geolocation`, `permissions`, locale or viewport in the context when the journey needs it; mock third-party routes with `page.route`; test mobile and desktop widths.
- Add an accessibility check on key pages (axe, only if vetted).

## Run
- Red first: script must fail because the feature is missing, not because of a bad locator. Show output.
- `npx playwright test e2e/<module>` locally against a seeded local stack; `--ui` or `--trace on` to debug; attach trace on failure.
- CI: run on every PR, upload report and traces as artifacts.
- Flaky test: fix the cause (wait on state, isolate data); never add retries to hide it.

## Done
Each E2E ID in test-cases.md is green, status updated, report attached to the PR.
