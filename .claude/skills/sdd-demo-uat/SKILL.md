---
name: sdd-demo-uat
description: Use to prepare client demos, run user acceptance testing, collect sign-off, hand over, and write status updates and runbooks. Triggers - "demo", "UAT", "client sign-off", "handover", "status report", "show the client", "runbook".
---
# Demo, UAT and handover (forward deployed engineer)
1. **Demo prep**: local run with seeded realistic data (no hosted staging); script = the module's acceptance criteria as a story, happy path then one failure path; rehearse; list known limitations honestly.
2. **UAT**: turn ACs into a plain-language checklist (`docs/uat/<module>.md` from `_templates/docs/uat-template.md`: step, expected, pass/fail, comment, tester). Client runs it; log defects through `sdd-debug` and scope requests through `sdd-spec-change`.
3. **Sign-off**: record who accepted, date, version, open items, in `REQUIREMENTS.md` decision log. No sign-off, not done.
4. **Status update** (weekly, `docs/status/YYYY-MM-DD.md` from `_templates/docs/status-report-template.md`): done, next, risks/blockers, decisions needed from the client, metrics vs goals. Short and honest.
5. **Handover**: README quick start, architecture one-pager, environments and access list, runbook (how to deploy, rollback, common alerts and fixes, who to call), known issues, backlog.
6. **Post-launch**: feedback channel, triage cadence, metrics review against `REQUIREMENTS.md` goals, feed learnings into the next spec.
