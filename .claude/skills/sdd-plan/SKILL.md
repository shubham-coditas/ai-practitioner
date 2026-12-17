---
name: sdd-plan
description: Use after a spec is approved to write plan.md - architecture, data model, API contract, third-party integrations, test strategy, risks. Triggers - "write the plan", "design the API", "data model", "architecture", "plan the module".
---
# Plan (how)
Paths relative to the project folder. Input: approved `spec.md` + `CONSTITUTION.md`. Output: `modules/<nn>/plan.md`.
1. **Approach** in 5-10 lines: components touched, new vs reused.
2. **Data model**: tables/fields/constraints/indexes, migrations (forward-only in shared envs), seed data needed.
3. **API contract**: method, path, auth, request, response, error codes (per SPEC-CONVENTIONS). Contract is what tests assert.
4. **Integrations**: for each third party record purpose, licence/terms, rate limit, cost, caching rules, failure fallback, how it is faked in tests.
0. **Tech check**: the project stack must be CONFIRMED in its CONSTITUTION; if not, stop and run `sdd-requirements` step 8. Any technology choice the plan needs beyond the confirmed stack (queue, cache, map provider, etc.) is asked, not assumed.
5. **Libraries**: any new one goes through `sdd-library-vetting`.
6. **Test strategy**: what is U, I, E and why; test data (see `sdd-test-data`).
7. **NFRs**: performance budget, security (`sdd-security-privacy`), accessibility, observability (logs, metrics, alerts).
8. **Decisions**: each non-obvious choice as an ADR row (`docs/adr/NNNN-title.md` from `_templates/docs/adr-template.md` if big): options, choice, why, consequences.
9. **Risks**: likelihood, impact, mitigation; add to the project risk register.
Rules: plan implements the spec, never extends it; a needed behaviour not in the spec goes back through `sdd-spec-change`. No gate of its own; it is approved together with tasks at Gate B.
