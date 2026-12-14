# 10 Interview Summary (AI)

**Purpose:** consolidate panel feedback into a decision-ready summary.

## Functional requirements
- FR1 Round summary generated once all feedback is in: overall verdict, strengths, gaps, combined ratings, disagreements, timeline (scheduled, arrived, started, ended).
- FR2 Candidate summary across rounds for the Hiring Manager.
- FR3 Summary editable, labelled "AI-generated", shows who edited and when; regenerate keeps previous versions.
- FR4 Generated via Claude API from structured feedback only (no audio/transcripts in phase 1).
- FR5 Visible only to Hiring Manager/Admin roles with `summary.view`.

## Data
InterviewSummary(scope[round|candidate], source_feedback_ids, model, prompt_version, text, edited_by, version).

## Rules
- Ratings are computed in code, not by the model; the model writes narrative only, so numbers can't be hallucinated.
- Send minimal PII to the model (no contact details), log token use.
- Failure falls back to a rule-based template summary and a retry job.
- Candidate-level summary is stale when new feedback arrives and is marked for regeneration.

## Acceptance criteria
- Summary numbers equal the stored ratings.
- Model outage never blocks the decision flow.

## Open questions
- Data-residency/consent for sending feedback to an external model? Which model tier/cost cap per month?

## Pages
Round review with AI summary and decision, Candidate summary across rounds.

Routes and roles: see [PAGES.md](../../PAGES.md).

**Detailed spec:** [spec.md](spec.md)
**Test cases:** [test-cases.md](test-cases.md)
**Plan:** [plan.md](plan.md) · **Tasks:** [tasks.md](tasks.md)
