# 09 Feedback: Tasks
Plan: [plan.md](plan.md) · Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md).

## Forms
- [ ] T-FB-01 (M) Migrations: feedback_forms, feedback_form_versions, feedbacks, feedback_revisions, feedback_ratings, round_decisions
- [ ] T-FB-02 (M) Form definition Zod schema in `packages/shared`; builder API (create/edit draft, publish new version, list versions) — tests FB-001..005
- [ ] T-FB-03 (S) Pin form version on interview creation (hook into module 05 snapshot) — tests FB-003
## Submission
- [ ] T-FB-04 (M) Draft save (autosave) and submit with validation generated from the pinned version — tests FB-010..019
- [ ] T-FB-05 (M) Edit window, revisions, Admin edit after lock with reason — tests FB-020..024
- [ ] T-FB-06 (M) Blind-rule repository and list/detail endpoints; id-guess protection — tests FB-030..034
- [ ] T-FB-07 (M) Completion tracking, `feedback_pending → feedback_done`, `feedback.all_done` event, waive endpoint — tests FB-040..044
- [ ] T-FB-08 (S) Gate service `hasPendingFeedback` for module 07 and next-start check — tests FB-045
- [ ] T-FB-09 (S) Reminder jobs (+15 min, +1 h, +1 day) with cancel on submit — tests FB-047
## Decision
- [ ] T-FB-10 (M) Decision API (select/reject/hold/next round), readiness check, majority comparison and note rule, application status updates — tests FB-050..056
- [ ] T-FB-11 (S) Pending reviews list for Hiring Managers — tests FB-056
## Frontend
- [ ] T-FB-12 (L) Feedback form UI (autosave indicator, ratings, recommendation, post-submit view of others) — tests FB-060/061
- [ ] T-FB-13 (S) My feedback pending list with age badges
- [ ] T-FB-14 (L) Form builder UI (sections and questions, drag and keyboard reorder, preview, version history, publish)
- [ ] T-FB-15 (M) Decision panel component (shared with module 10 review screen)
## Quality
- [ ] T-FB-16 (M) Integration tests for P0/P1 cases; authorization tests for blind rule
- [ ] T-FB-17 (S) Audit and events (`feedback.*`, `decision.made`) — tests FB-063
