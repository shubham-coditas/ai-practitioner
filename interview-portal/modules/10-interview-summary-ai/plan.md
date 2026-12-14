# 10 Interview Summary (AI): Delivery Plan
Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md) · Tasks: [tasks.md](tasks.md) · Master plan: [../../plan.md](../../plan.md)
**Milestone:** M5 (weeks 19–23) · **Depends on:** 09, 07 (timeline), 12, 13 · **Blocks:** none (decision flow must work without it)

## Approach
- **Pipeline (worker job):** consumes `feedback.all_done` → loads feedback, ratings and attendance timeline → **stats builder** computes every number in code (averages, min/max, per-skill and per-panelist values, recommendation distribution, disagreement flags where spread ≥ 2, late minutes) → **prompt builder** pseudonymises panelists (A/B/C), strips contact details, redacts phone/email patterns in free text, and passes feedback as quoted data → **Claude call** through the official SDK server-side → **validator** (Zod) accepts only the narrative fields in the schema → **merger** combines code-computed numbers with model narrative → store as `ready`.
- **Failure policy:** one schema retry, then up to 3 transport retries with backoff, then a deterministic fallback summary generated locally (ratings table plus the panel's own strengths and concerns) so the Hiring Manager is never blocked. A later retry can replace the fallback (version kept).
- **Model configuration:** model id, max tokens and temperature in settings; default a current Sonnet-class model; prompt text versioned (`prompt_version`) in the repository. The `claude-api` skill must be consulted when writing the integration to get current model ids, parameters and caching right.
- **Cost control:** per-org monthly token budget tracked in `summary_runs`; over budget → fallback plus Admin alert; token usage, latency and cost estimate logged.
- **Staleness and versions:** `input_hash` of source feedback; edits to feedback mark the summary `stale`; regenerate creates a new version; manual edits stored as overlay with the AI original preserved.
- **Candidate-level summary:** built from round-level data (not from the round summaries' text) plus decisions; regenerated when a round completes.
- **Security:** API key in secret store, never sent to the browser; output rendered as text (no HTML, no links); prompt-injection tests with hostile feedback; access limited by `summary.view` and job scoping.
- Provider agreement, data residency and no-training terms must be confirmed before production use (open decision).

## Frontend
Round review screen (ratings matrix, narrative with per-section edit, timeline, versions, stale/failed banners, regenerate with reason) combined with the decision panel from module 09; candidate summary screen.

## Data and migrations
`interview_summaries`, `summary_runs`, settings keys for model and budget.

## Risks
| Risk | Mitigation |
|---|---|
| Hallucinated numbers or claims | Numbers from code only; narrative validated; "AI-generated" label; editable |
| PII leakage to provider | Minimisation, redaction tests SUM-030/031, provider terms signed off |
| Prompt injection via feedback text | Quoted data, schema-only output, no tool use, tests SUM-033 |
| Cost overrun or outage | Budget cap, fallback, retries |
| Bias concerns | Neutral prompt, no protected-attribute inference, human decision, periodic review sample |

## Definition of done
SUM P0/P1 cases automated (model mocked) plus a nightly real-API sample; fallback path verified; privacy review passed; cost dashboard available to Admin.
