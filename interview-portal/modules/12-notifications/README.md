# 12 Notifications

**Purpose:** event-driven delivery of email, in-app and push (mobile) messages.

## Functional requirements
- FR1 Template per event and per channel, with variables and locale.
- FR2 Channels: email, in-app, push (phase 1); SMS/WhatsApp (phase 2).
- FR3 Calendar invites (.ics) for scheduled/rescheduled/cancelled interviews.
- FR4 User preferences and quiet hours; critical events (discard, schedule change) bypass quiet hours.
- FR5 Retry with backoff, delivery status tracking, dedupe key to avoid duplicates.

## Event catalog (initial)
`interview.scheduled/rescheduled/cancelled`, `availability.requested/reminder`, `checkin.done`, `panel.late`, `interview.discarded`, `discard.overridden`, `feedback.pending`, `summary.ready`, `decision.made`, `cabin.blocked`.

## Data
NotificationTemplate, NotificationLog(event, recipient, channel, status, attempts), UserPreference, DeviceToken.

## Rules
- Producers publish events only; they never call channels directly.
- Candidate messages never include other candidates' data.

## Acceptance criteria
- Discard notice reaches panel, Scheduler and candidate within 1 min.
- Provider failure retries and surfaces in a failed-delivery list.

## Open questions
- Email provider choice? Sender domain? Candidate languages?

## Pages
Notification centre (user), Notification templates (admin), delivery failures list.

Routes and roles: see [PAGES.md](../../PAGES.md).

**Detailed spec:** [spec.md](spec.md)
**Test cases:** [test-cases.md](test-cases.md)
**Plan:** [plan.md](plan.md) · **Tasks:** [tasks.md](tasks.md)
