---
name: sdd-test-design
description: Use after a project in this monorepo spec is approved to write test-cases.md. Maps every acceptance criterion to a test ID, level (unit/integration/E2E), priority and Given/When/Then, including negative and edge paths. Triggers - "write test cases", "test plan", "map acceptance criteria", /testcases.
---
# Test case design
Input: approved `spec.md`. Output: `modules/<nn>/test-cases.md`.

## Steps
1. List every acceptance criterion (AC), rule (R), error code and edge case in the spec.
2. Assign each at least one test ID `XXX-nnn` (001-049 unit, 050-099 integration, 100+ E2E).
3. Choose level by what is being proved:
   - **U**: business rules, ranking/filter/sort logic, validators, formatters, component behaviour.
   - **I**: endpoints, permissions, DB constraints, pagination, error envelope, third-party adapters (mocked at the boundary, plus a contract check).
   - **E**: main user journeys of the module through the real UI, per role where flows differ.
4. Write each case as Given / When / Then with **concrete data** (e.g. "Given 3 seeded items, 2 tagged A; When user filters by A; Then 2 results shown").
5. Add negative and edge cases: empty results, invalid input, no location permission, offline, slow third party, unauthorised, boundary values, duplicates.
6. Set priority P0/P1/P2 and status `todo`. Add the planned test file path.
7. **Coverage check**: a table at the bottom listing AC > test IDs; no AC without a test.

## Rules
- A test with no AC is either a missing AC (fix spec) or waste (remove).
- Any vague expected result is a spec defect; send it back.
- E2E count stays small: journeys, not every rule. Rules belong in U/I.
- Submit for Gate B together with tasks.
