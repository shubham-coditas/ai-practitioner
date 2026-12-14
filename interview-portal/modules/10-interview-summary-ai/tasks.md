# 10 Interview Summary (AI): Tasks
Plan: [plan.md](plan.md) · Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md).

## Preparation
- [ ] T-SUM-01 (S) Decision: confirm provider terms, no-training policy, data residency, monthly budget (needs user/legal input)
- [ ] T-SUM-02 (M) Migrations: interview_summaries, summary_runs; settings keys (model, max tokens, budget)
## Pipeline
- [ ] T-SUM-03 (M) Stats builder (all numbers in code: averages, per-skill/panelist, distribution, disagreements, timeline, lateness) with unit tests — tests SUM-003..006
- [ ] T-SUM-04 (M) Prompt builder: pseudonymisation, contact-data stripping, PII redaction regex, quoted-data wrapping, versioned prompt files — tests SUM-030..034
- [ ] T-SUM-05 (L) Claude integration via the official SDK (consult `claude-api` skill for model ids/params): call, timeouts, token accounting, server-side only — tests SUM-035/036
- [ ] T-SUM-06 (M) Output schema validation, one schema retry, merge with code-computed numbers — tests SUM-004/007
- [ ] T-SUM-07 (M) Fallback summary generator and transport retries with backoff, later replacement — tests SUM-020/021
- [ ] T-SUM-08 (S) Budget tracking, cap enforcement, Admin alert — tests SUM-022
- [ ] T-SUM-09 (M) Triggers and states: on `feedback.all_done`, stale on feedback edit, candidate-level regeneration — tests SUM-001/002/009/010/054
## API
- [ ] T-SUM-10 (M) Summary endpoints: get, regenerate, edit (overlay, original kept), versions; permissions and job scoping — tests SUM-040..043, SUM-050..055
- [ ] T-SUM-11 (S) Notification `summary.ready` to Hiring Manager (module 12)
## Frontend
- [ ] T-SUM-12 (L) Round review screen: ratings matrix, narrative sections with edit, timeline, versions, banners, "AI-generated/Edited by" labels, decision panel — tests SUM-050..053, 060..062
- [ ] T-SUM-13 (M) Candidate summary screen (round cards, rating trend)
## Quality
- [ ] T-SUM-14 (M) Mocked-model integration tests for all P0/P1 cases; prompt-injection fixture set — tests SUM-033
- [ ] T-SUM-15 (S) Nightly real-API sample test (non-blocking) and latency check — tests SUM-024
- [ ] T-SUM-16 (S) Privacy review checklist and sign-off (links T-HARD-04)
