# 09 Feedback: Delivery Plan
Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md) · Tasks: [tasks.md](tasks.md) · Master plan: [../../plan.md](../../plan.md)
**Milestone:** M4 (weeks 16–18) · **Depends on:** 05, 07, 02 (round templates), 12, 13 · **Blocks:** 10, 11

## Approach
- **Versioned form definitions:** forms are JSON documents validated by a Zod schema in `packages/shared` (sections, questions, types rating/text/choice/recommendation, required, skill tag, weight). Publishing creates an immutable version; interviews pin a version at creation. The renderer and the server validator both derive from the same schema.
- **Submission validation** is generated from the pinned version (required answers, rating ranges, text limits, HTML sanitised by escaping on output rather than accepting markup).
- **Blind rule at the data-access layer:** the repository method that lists feedback for an interview takes the requester and returns only their own record unless the requester has submitted or holds `feedback.view`/`feedback.view_all`; there is no code path that returns others' feedback without that check, and direct-id access goes through the same method (tests FB-030/033).
- **Completion tracking:** a counter of submitted-or-waived panel members per interview; when it equals panel size the interview transitions `feedback_pending → feedback_done` and emits `feedback.all_done` (consumed by module 10 and dashboards).
- **Edit window and revisions:** edits within the window store a revision row; after lock only Admin with reason.
- **Gate integration:** module 09 exposes `hasPendingFeedback(userId)` used by module 07 at checkout and next start.
- **Decisions:** `round_decisions` with majority comparison computed from recommendations; note required when overriding; decision updates application status and, for next round, marks the application ready for scheduling.
- **Reminders:** delayed jobs at +15 min, +1 h, +1 day after interview end, cancelled on submit.

## Frontend
Feedback form (autosave, rating controls, recommendation), pending list, form builder (sections/questions, preview, versions, publish), decision panel (shared with the review screen in module 10).

## Data and migrations
`feedback_forms`, `feedback_form_versions`, `feedbacks`, `feedback_revisions`, `feedback_ratings`, `round_decisions`.

## Risks
| Risk | Mitigation |
|---|---|
| Blind rule bypass | Single repository path, authorization tests incl. id guessing |
| Form schema changes break old data | Immutable versions and answer storage keyed by question key and version |
| Feedback delays block workflow | Reminders, Admin waive with reason, dashboard of pending items |

## Definition of done
FB P0/P1 cases automated; blind rule proven by tests; gate and completion events verified with modules 07 and 10; audit coverage for submit/edit/waive/decide.
