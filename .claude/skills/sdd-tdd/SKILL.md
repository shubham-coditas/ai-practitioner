---
name: sdd-tdd
description: Use when writing code for a task in a project in this monorepo - backend or frontend. Enforces red-green-refactor, unit and integration tests named with IDs, thin controllers with rules in services, and nothing beyond the spec. Triggers - "implement T-", "write the code", "make tests pass", /red, /green.
---
# Test-driven implementation
Precondition: approved spec, test-cases and task exist (Gate B). If not, stop and use `sdd-workflow`.

## Red
1. Take one task. Open its test IDs.
2. Write unit and integration tests first, named with the ID: naming per the project stack, e.g. `test_XXX_012_rule_name` (Python) or `it('XXX-010 shows empty state')`.
3. Run them. Confirm they **fail for the right reason** (missing behaviour, not import errors or typos). Show the output. Set status `red`.

## Green
4. Apply `sdd-code-standards` (config, constants, no secrets). Write the minimum code to pass. Follow the project CONSTITUTION for stack and folders (business rules in services, controllers thin, validation at the boundary).
5. Run the task's tests until green; then the module suite.

## Refactor
6. Clean duplication and naming with tests green. No new behaviour.

## Rules
- One task at a time; commit per task, message references `T-XXX-nn` and test IDs.
- No behaviour not in the spec. Extra idea: log it as an open question.
- Bug fix: reproduce with a failing test first.
- Mock only at boundaries (third-party APIs, clock, network). Use the real DB for integration tests.
- Security: validate input, enforce permissions in every endpoint, never log secrets or precise user location without need.
- Before done: run lint, typecheck and the full unit/integration suite; paste output.
