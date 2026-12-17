---
name: sdd-debug
description: Use for any bug, failing test, regression or production incident in a project. Reproduce with a failing test first, find root cause, fix minimally, decide if the spec was wrong. Includes hotfix path. Triggers - "bug", "broken", "failing", "regression", "hotfix", "incident", "why does".
---
# Debug and bug fix
1. **Reproduce**: exact steps, input, environment, expected vs actual. If not reproducible, say so; do not guess-fix.
2. **Classify**: (a) code wrong, spec right; (b) spec wrong or silent; (c) test wrong; (d) environment/data. For (b) stop and use `sdd-spec-change`.
3. **Failing test first** at the lowest level that shows the bug (unit > integration > E2E). Name it with a test ID and tag `regression`. Show it red.
4. **Root cause**: trace evidence (logs, debugger, bisect). State the cause in one sentence before editing. No shotgun changes.
5. **Fix minimally**; test green; run the module suite; check for the same defect elsewhere.
6. **Record**: add test to `test-cases.md`; note cause in the PR.
## Hotfix path (production down or data/security risk)
Branch `hotfix/<id>` from the release tag; minimal fix + regression test; fast review; deploy per `sdd-deploy` (rollback ready); backport to main; write a short post-incident note (timeline, cause, prevention) in `docs/incidents/`. Spec catch-up in the next PR at the latest.
