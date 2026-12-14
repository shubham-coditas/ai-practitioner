# 09 Feedback: Detailed Spec
Conventions: [SPEC-CONVENTIONS.md](../../SPEC-CONVENTIONS.md). Requirements: [README.md](README.md).

## 1. Scope
In (P1): configurable versioned feedback forms, panel submission, blind visibility, enforcement gates, waivers, round decision. Out: audio capture/transcription, candidate surveys (P2).

## 2. Actors & permissions
`feedback.submit` (Panel, own interview), `feedback.view` (Hiring Manager of the job, Reviewer), `feedback.view_all` (Admin), `feedback.manage_forms` (Admin), `decision.make` (Hiring Manager, Admin).

## 3. Data model
**feedback_forms**: id, name, description, active. **feedback_form_versions**: id, form_id, version, schema jsonb (sections, questions), created_by, published_at. Question types: rating (1–5 with anchors), text, single/multi choice, recommendation. Each question has key, label, required, weight?, skill tag.
**feedbacks**: id, interview_id, panel_user_id, form_version_id, status enum(draft, submitted, waived), submitted_at, locked_at, recommendation enum(strong_yes, yes, no, strong_no), overall_rating (computed), strengths, concerns, comments, answers jsonb, version.
**feedback_revisions**: feedback_id, revision, answers jsonb, changed_at, changed_by.
**feedback_ratings**: feedback_id, question_key, skill, score.
**round_decisions**: id, interview_id, application_id, decision enum(select, reject, hold, next_round), reason, decided_by, decided_at, next_round_seq?, overrides_majority bool.

## 4. API
| Method & path | Permission |
|---|---|
| GET /me/feedback?status=pending | feedback.submit: pending and drafts |
| GET /interviews/:id/feedback-form | panel on that interview: pinned form version |
| PUT /interviews/:id/feedback | feedback.submit: save draft (autosave) |
| POST /interviews/:id/feedback/submit | feedback.submit: validates required fields |
| PATCH /interviews/:id/feedback | within edit window; revision kept |
| GET /interviews/:id/feedbacks | feedback.view; a panelist sees others only after submitting |
| POST /interviews/:id/feedback/:panelId/waive | Admin: {reason} |
| GET/POST/PUT /feedback-forms, POST /feedback-forms/:id/publish | feedback.manage_forms: publish creates new version |
| POST /interviews/:id/decision | decision.make: {decision, reason, next_round?} |
| GET /reviews/pending | Hiring Manager: rounds with feedback done awaiting decision |

## 5. Rules & validation
- Form version is pinned at interview creation from the round template; republishing never changes submitted feedback.
- Required questions enforced on submit; ratings are integers 1–5; recommendation required; text max 4,000 chars; HTML sanitised.
- Blind rule enforced on the server: other panelists' feedback and aggregates are hidden until the requester has `submitted`. Admin and Hiring Manager are not restricted. A panelist always sees their own.
- Edit after submit: within `feedback_edit_window_min` (30) or until decision, creating a revision. After that only Admin with a reason.
- State: interview `completed` → `feedback_pending`; when every panel member has submitted or been waived → `feedback_done` and an event for the summary (module 10); decision → `decided`.
- Gate (if enabled): pending feedback blocks panel checkout and starting another interview (`FEEDBACK_PENDING`). Admin can waive.
- Decision only after `feedback_done` (Admin may decide earlier with a reason). `next_round` marks the application ready for scheduling the next round; select/reject/hold update application status. Deciding against the panel majority requires a note (`overrides_majority`).
- Reminders at +15 min, +1 h and +1 day after interview end.
- Discarded, cancelled and no-show interviews need no feedback.

## 6. Screens
- **Feedback form:** header with candidate, round, resume link, interview times; sections with rating controls, strengths/concerns text, recommendation; autosave indicator; submit with confirmation; after submit shows others' feedback and a consensus indicator.
- **Pending list:** cards with candidate and age badge, "Continue".
- **Form builder (Admin):** sections and questions with drag-and-drop, preview, version history, publish.
- **Decision panel** (part of the review screen in module 10): Select/Reject/Hold/Next round, reason, ratings table by skill and panelist.

## 7. Workflows
Interview ends → `feedback_pending` and reminders → panelists submit → all done → `feedback_done` → AI summary → Hiring Manager decision → application status or next round.

## 8. Events
`feedback.pending|submitted|waived`, `feedback.all_done`, `decision.made`.

## 9. Edge cases & errors
`FEEDBACK_ALREADY_SUBMITTED` 409, `FEEDBACK_LOCKED` 422, `BLIND_RULE` 403, `FORM_INVALID` 400, `DECISION_NOT_READY` 422. Panelist leaves before submitting → Admin waives. Panel member added late must also submit. Offline draft sync is P2.

## 10. Non-functional
Form load < 500 ms; autosave every 10 s; feedback visible only to authorised roles; Admin/Hiring Manager reads of feedback are audited (P2).

## 11. Test scenarios
1 panelist B requesting feedbacks before submitting sees only their own; 2 missing required rating blocks submit; 3 last submission triggers `feedback_done`; 4 edit after window blocked; 5 checkout blocked while feedback pending; 6 waive unblocks and is audited; 7 decision against majority needs a note; 8 form version pinned after republish.
