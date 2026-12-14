# 09 Feedback

**Purpose:** structured evaluation by each panel member.

## Functional requirements
- FR1 Configurable form per round: skill ratings 1–5, strengths, concerns, recommendation (Strong Yes/Yes/No/Strong No), free text.
- FR2 Form versioning: submitted feedback keeps the version it was filled on.
- FR3 Draft save and submit; edit after submit within a window (default 30 min) with audit.
- FR4 Blind rule: a panel member cannot see others' feedback until they submit their own.
- FR5 Enforcement (configurable): feedback required before check-out or before starting the next interview. Online rounds: enforced at next-interview start only.
- FR6 Round decision by Hiring Manager: Select / Reject / Hold / Next round (see 10).
- FR7 Reminders for pending feedback.

## Data
FeedbackForm, FeedbackFormVersion, Feedback, FeedbackRating, RoundDecision.

## Rules
- Interview moves to `FeedbackPending` on completion, `FeedbackDone` when all panel members submitted (or the Admin waives one).
- Discarded/cancelled interviews need no feedback.
- Pipeline status updates on decision.

## Acceptance criteria
- Another panelist's feedback API call before own submission returns 403.
- Admin waiver unblocks the summary and is audited.

## Open questions
- Weighted ratings? Can the decision go against majority recommendation without a note?

## Pages
Feedback form, Feedback pending list, Feedback form builder, Round decision panel.

Routes and roles: see [PAGES.md](../../PAGES.md).

**Detailed spec:** [spec.md](spec.md)
**Test cases:** [test-cases.md](test-cases.md)
**Plan:** [plan.md](plan.md) · **Tasks:** [tasks.md](tasks.md)
