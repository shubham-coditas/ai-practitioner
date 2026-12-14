# 10 Interview Summary (AI): Detailed Spec
Conventions: [SPEC-CONVENTIONS.md](../../SPEC-CONVENTIONS.md). Requirements: [README.md](README.md).

## 1. Scope
In (P1): round summary and candidate summary generated from structured feedback and the attendance timeline using the Claude API; editing; versioning; fallback. Out: audio/video analysis; automatic hiring decisions (the summary assists, never decides).

## 2. Actors & permissions
`summary.view` (Hiring Manager, Admin, Reviewer), `summary.regenerate` (Hiring Manager, Admin), system worker. Panelists do not see summaries (org setting may allow after own feedback).

## 3. Data model
**interview_summaries**: id, scope enum(round, candidate), interview_id?, application_id, version, status enum(pending, generating, ready, failed, stale), content jsonb, model, prompt_version, source_feedback_ids uuid[], input_hash, tokens_in, tokens_out, generated_at, edited_by?, edited_at?, is_edited, error.
**content schema:** `{ verdict{label, note}, ratings{overall, by_skill[{skill, avg, min, max, per_panel[]}]}, strengths[], gaps[], disagreements[{topic, positions[]}], recommendation_distribution, timeline{scheduled, arrived, started, ended, late_minutes}, suggested_followups[] }`.
**summary_runs**: id, summary_id, started_at, finished_at, model, latency_ms, cost_estimate, outcome.

## 4. API
| Method & path | Permission |
|---|---|
| GET /interviews/:id/summary | summary.view: latest and version list |
| POST /interviews/:id/summary/regenerate | summary.regenerate |
| PATCH /interviews/:id/summary | summary.view plus edit right: marks `is_edited`, keeps the AI original |
| GET /applications/:id/summary | candidate-level |
| POST /applications/:id/summary/regenerate | summary.regenerate |
| GET /summaries/:id/versions | summary.view |

## 5. Rules & validation
- Trigger: `feedback.all_done` enqueues generation. Candidate-level summary regenerates when a new round completes. A summary becomes `stale` when feedback is edited after generation.
- Numbers (averages, min/max, distribution, timeline, lateness, disagreement flags where rating spread is 2 or more) are computed in code. The model writes only narrative fields (verdict wording, strengths, gaps, disagreement descriptions, follow-ups). Output must be JSON matching the schema; invalid output gets one retry, then the fallback.
- Model: Claude API, model configurable (default `claude-sonnet-5-5`), low temperature, bounded max tokens. System prompt: use only provided data, no speculation, no inference about protected characteristics, neutral tone. Panelists are pseudonymised (Panelist A/B) in the prompt and mapped back in the UI.
- PII minimisation: send first name or id, role, round, ratings and feedback text. Never email, phone, resume contents (P1) or other candidates' data. Feedback text is screened for phone/email patterns before sending.
- Labelling: UI always shows "AI-generated", model and time; edited summaries show "Edited by X".
- Cost cap: per-org monthly token budget; when exceeded, use the fallback and alert Admin.
- Failure: retry with backoff 3 times, then status `failed` with a rule-based summary built locally (ratings table plus the panel's own strengths/concerns). The decision flow is never blocked.
- Access: candidate-level summary visible only to the job's Hiring Manager and Admin.
- Prompt injection: feedback is passed as quoted data, no tool use, output validated, no links rendered.

## 6. Screens
- **Round review:** left, ratings matrix (skills by panelist) and timeline; right, AI narrative sections with per-section edit; recommendation distribution bar; decision panel (module 09); Regenerate with reason; version dropdown; Stale/Failed banners.
- **Candidate summary:** card per round, rating trend across rounds, combined strengths and gaps, final decision control.

## 7. Workflows
`all_done` → compute stats → build prompt → call model → validate → store `ready` → notify Hiring Manager (`summary.ready`) → review/edit → decision. Regenerate keeps previous versions.

## 8. Events
`summary.generated|failed|stale|edited`, `ai.budget_exceeded`.

## 9. Edge cases & errors
`SUMMARY_NOT_READY` 409, `AI_UNAVAILABLE` (fallback served), `BUDGET_EXCEEDED`. Only one panelist's feedback (others waived): the summary says data is limited. Regenerating an edited summary asks whether to keep or replace the edits.

## 10. Non-functional
Generation p95 < 30 s (async). Deterministic numbers. Cost per summary logged. API key stays server-side. Confirm the provider data-processing terms and no-training policy before launch.

## 11. Test scenarios
1 summary numbers equal database averages; 2 outage returns fallback and a retry is queued; 3 panelists cannot read the summary; 4 phone number in feedback text is stripped before the call; 5 editing sets `is_edited` and keeps the original; 6 new feedback marks stale; 7 invalid model JSON retries then falls back; 8 budget exceeded uses fallback.
