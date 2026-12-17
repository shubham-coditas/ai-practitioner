---
name: sdd-code-standards
description: Use whenever writing, reviewing or refactoring code in any project - enforces config and env handling, no hard-coding, constants, secrets hygiene, layering, typing, error handling, logging and tooling per CODE-STANDARDS.md. Triggers - "write code", "implement", "config", "env", "constant", "secret", "hardcode", "clean code", "refactor", "review".
---
# Code standards gate
Source of truth: root `CODE-STANDARDS.md` (read it; it overrides habit). Project stack details come from the project's `CONSTITUTION.md`.
## While writing code
1. Before using a literal (URL, key, number, string, flag), ask: is it config, a constant, or a message? Put it there.
2. Reading an env var anywhere except the config module is a defect. New key: add to the config module with validation, to `.env.example` with a placeholder, and to the plan if it changes deployment.
3. Never write a real secret, even in tests, docs or examples; use placeholders like `<MAPS_API_KEY>`.
4. Keep rules in services, wrap third parties, inject dependencies, type everything, keep functions small.
5. Add timeouts, retries/backoff, pagination and typed errors on every external call and list.
## Before declaring a task done
Run formatter, linter, type check, secret scan (`gitleaks` or pre-commit) and tests; walk the **Review checklist** at the end of `CODE-STANDARDS.md`; list any deviation and why in the PR. A deviation without a written reason is a defect.
