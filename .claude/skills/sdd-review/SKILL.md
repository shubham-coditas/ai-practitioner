---
name: sdd-review
description: Use to review a diff or PR against its spec, tests and constitution, and to refactor safely. Triggers - "review this", "code review", "refactor", "clean up", "is this ready to merge".
---
# Review and refactor
Review in this order, citing file:line:
1. **Spec fit**: every changed behaviour traces to an AC/rule; nothing extra; nothing missing.
2. **Tests**: each AC has a named test; tests would fail if the code were wrong (no assertion-free or mock-everything tests); negative paths covered; no fixed sleeps in E2E.
3. **Correctness**: edge cases, error handling, concurrency, time zones, pagination bounds, null/empty.
4. **Security and privacy**: authz, validation, secrets, PII in logs (`sdd-security-privacy`).
5. **Design and standards**: walk the checklist in `CODE-STANDARDS.md` (config/env, constants, no hard-coding, secrets); rules in services, thin controllers, naming, duplication, dead code, migrations safe.
6. **UI**: only design-system tokens/components, states covered, accessibility.
7. **Ops**: logging, config via env, docs and changelog updated.
Output: blocking issues, suggestions, nits; verdict approve / changes requested.
**Refactor rules**: only with green tests; no behaviour change (else `sdd-spec-change`); small commits; run the full suite after each step.
