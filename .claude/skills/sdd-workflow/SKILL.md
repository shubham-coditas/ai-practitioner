---
name: sdd-workflow
description: Use for ANY change to a project in this monorepo that touches behaviour - new module, feature, endpoint, screen, bug fix with behaviour impact, or starting a task. Orchestrates the whole spec-driven, test-driven lifecycle with approval gates. Triggers - "start module", "implement T-", "add feature", "fix bug", "change a rule", /spec, /tasks.
---
# Spec-Driven + Test-Driven workflow
Works inside ONE project folder (e.g. `food-discovery/`): all paths below are relative to it. Specs are the source of truth. Rules: root `CONSTITUTION.md` + the project's `CONSTITUTION.md`; conventions: root `SPEC-CONVENTIONS.md`. Stop at each gate.

## Phases
1. **Locate.** Find `modules/<nn>-<name>/` (normally already scaffolded by `sdd-requirements`; if missing, copy `_templates/module/` from the monorepo root and add it to `ROADMAP.md`). Read REQUIREMENTS.md and the module files.
2. **Specify and design** (`spec.md`, and `design.md` via `sdd-design-system` for modules with UI): scope, actors, stories, data, API, rules with example in/out, acceptance criteria (Given/When/Then), screens and states, edge cases, non-functional, open questions. Behaviour only, not implementation. **Gate A: user approves spec and design.**
3. **Plan** (use `sdd-plan`; security via `sdd-security-privacy`; `plan.md`): architecture, data model, endpoints, third-party data (licence, rate limit, fallback), libraries (run `sdd-library-vetting` for any new one), test strategy, risks.
4. **Test design**: use `sdd-test-design` to fill `test-cases.md`, every AC mapped to ID + level (U/I/E) + negative paths.
5. **Tasks** (`tasks.md`): small ordered tasks with size, deps, tests proved; separate tasks for unit, integration, E2E. **Gate B: user approves spec + test cases + tasks before any code.**
6. **Red**: use `sdd-tdd` and `sdd-playwright` to write failing tests; confirm each fails for the right reason.
7. **Green**: implement one task at a time; refactor with tests green. UI work follows `sdd-design-system`.
8. **Verify and ship**: use `sdd-verify-ship` (full test run, AC-to-test mapping, manual check, review, commit, push, PR).
9. **Close**: commit at every checkpoint per `sdd-git` (spec, plan+tests+tasks, red, each green task, close); tick tasks, set test statuses, confirm spec matches code.

## Rules
- Doubt means ask: unclear scope, behaviour, data or tech gets a question (AskUserQuestion, recommendation first), never a silent assumption. Technology is always chosen by the user (see `sdd-requirements` step 8).
- Spec and code disagree: spec wins; change the spec first.
- Spec silent: ask and log an open question.
- Behaviour change later: spec change first, same PR.
- Existing code without a spec: write a short spec of current behaviour first and get it reviewed.

## Related skills (use when the situation arises)
`sdd-plan` plan.md · `sdd-test-data` fixtures and seeds · `sdd-nfr-testing` a11y/perf/visual · `sdd-security-privacy` threats and personal data · `sdd-spec-change` any change after approval · `sdd-debug` bugs and hotfixes · `sdd-review` code review and refactor · `sdd-git` branches and commits · `sdd-deploy` CI/CD and release · `sdd-demo-uat` demo, sign-off, handover.
Definition of Ready: `DEFINITION-OF-READY.md` must hold before tasks start.
