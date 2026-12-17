---
name: sdd-spec-change
description: Use when requirements change after a spec is approved, the client asks for something new, or code reveals the spec is wrong. Runs a change request - impact analysis, spec diff, re-approval, versioned record. Triggers - "change request", "client wants", "requirement changed", "spec is wrong", "scope change".
---
# Spec change (change control)
1. **State the change** in one sentence and who asked (client, user, dev finding).
2. **Impact analysis**: affected modules, spec sections, ACs, test IDs, tasks, design screens, APIs, data, estimate, deadline, risk. List what is already built and must be reworked.
3. **Options**: do now / next phase / reject, with cost of each. Recommend one.
4. **Spec diff**: edit `spec.md`, bump the change log table at its end (`date | change | reason | requested by | approved by`), mark status Draft.
5. **Cascade**: update test-cases (add/modify/retire IDs, never reuse an ID), plan, tasks.
6. **Gate: user re-approves** spec + tests + tasks. Only then code (via `sdd-tdd`).
7. Update `REQUIREMENTS.md` decision log if scope or goals changed.
Rule: no behaviour change in code without this trail; PR links the change entry.
