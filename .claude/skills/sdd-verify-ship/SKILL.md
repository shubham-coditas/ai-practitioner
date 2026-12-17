---
name: sdd-verify-ship
description: Use when a project in this monorepo task or module is implemented and needs verification, review, commit, push and PR. Runs all checks, maps acceptance criteria to green tests, closes tasks, and prepares the PR. Triggers - "verify", "ship", "push", "open PR", "is it done", /verify, /ship.
---
# Verify and ship
Evidence before claims. Show real command output.

## Verify
1. Run, in order, and paste output: the commands listed in the project CONSTITUTION (unit, integration, lint, typecheck) and Playwright `npx playwright test e2e/<module>`.
2. **AC map**: table of every acceptance criterion > test ID > pass. Any gap blocks done.
3. Start the app with seeded data and exercise the feature once by hand in the browser (desktop and mobile width, including an error and an empty state).
4. Confirm spec, test-cases and tasks match the code; tick tasks, set test statuses to green.

## Review
5. Request code review against the spec (`superpowers:requesting-code-review` if available). Fix findings; re-run checks.

## Ship (ask before each outward action)
6. Create a branch (never commit to main directly), commit per task with IDs in the message.
7. Push the current branch (allowed; never force). Then push and open a PR using `.github/pull_request_template.md`: module, task IDs, test IDs, spec changes, test output, screenshots/trace for UI.
8. Watch CI; fix real failures. Never merge; the user merges.
