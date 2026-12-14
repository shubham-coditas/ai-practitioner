# 12 Notifications: Detailed Spec
Conventions: [SPEC-CONVENTIONS.md](../../SPEC-CONVENTIONS.md). Requirements: [README.md](README.md).

## 1. Scope
In (P1): event-driven email, in-app and mobile push; templates with variables; preferences and quiet hours; .ics invites; delivery tracking and retry. Out (P2): SMS/WhatsApp, digest emails.

## 2. Actors & permissions
Every user manages their own preferences. `notification.template.manage` (Super Admin). `notification.log.view` (Admin).

## 3. Data model
**notification_templates**: id, event_key, channel enum(email, in_app, push), locale, subject, body, variables schema, active, version.
**notification_rules**: event_key, recipient_resolver (`panel`, `candidate`, `scheduler`, `drive_admins`, ...), channels[], critical bool, delay_seconds.
**notifications** (in-app inbox): id, user_id, event_key, title, body, entity_type, entity_id, read_at, created_at.
**notification_deliveries**: id, dedupe_key, recipient (user or candidate), channel, status enum(queued, sent, delivered, failed, bounced, suppressed), attempts, provider_message_id, error, queued_at, sent_at.
**device_tokens**: user_id, platform, token, last_seen_at. Preferences live in `user_preferences` (module 15).

## 4. API
| Method & path | Permission |
|---|---|
| GET /notifications?unread, POST /notifications/read, POST /notifications/:id/read | auth |
| GET /notifications/unread-count, SSE /notifications/stream | auth |
| PUT /me/notification-preferences | auth |
| POST /devices, DELETE /devices/:id | auth: push token |
| GET/PUT /notification-templates/:event/:channel | template.manage; preview with sample data |
| POST /notification-templates/:id/test | send a test to self |
| GET /notification-deliveries?status&event, POST /notification-deliveries/:id/retry | log.view |

## 5. Rules & validation
- Producers write domain events to an outbox. The notification service consumes them, resolves recipients through rules, renders templates and sends. No other module calls email or push directly.
- Dedupe key `event_key:entity_id:recipient:version` prevents duplicates. Retries 3 times with backoff (1 min, 5 min, 30 min). Permanent failures (bounces) suppress the address and appear in the log.
- Quiet hours (default 21:00–08:00 user time) delay non-critical items. Critical events (discard, schedule change, check-in blocked, panel late) are sent immediately.
- Catalog (event → recipients → channels): scheduled/rescheduled/cancelled (candidate, panel, Scheduler → email, in-app, push, ICS); availability requested/reminder/expired (candidate email; Scheduler in-app); candidate checked in (panel in-app, push); panel late (Scheduler push, in-app); discarded (panel, Scheduler, candidate → email and in-app/push); override (same three); feedback pending (panel, with reminders); summary ready (Hiring Manager); decision made (Scheduler, Admin); cabin blocked/overrun (Scheduler, Cabin Manager); invite and password reset (email, mandatory).
- Candidate emails are plain and mobile-friendly, contain only that candidate's data and a secure tokenised link.
- ICS: constant UID per interview, SEQUENCE increments on change, METHOD REQUEST or CANCEL, correct timezone.
- Template variables are validated against the schema on save; an unknown variable blocks publish; HTML is escaped.
- Locale falls back to the org default.

## 6. Screens
- **Bell dropdown** (latest 10, unread count) and **notification centre** (module 15).
- **Preferences:** matrix of events by channel, quiet hours.
- **Templates (admin):** list by event, editor with variable picker, preview, version history, send test.
- **Delivery log:** filters, status chips, retry.

## 7. Workflows
Event → rule match → recipients → per recipient: insert in-app row and queue deliveries → provider send → webhook updates status → failures retried or alerted.

## 8. Events
Consumes all domain events. Emits `notification.failed` (ops alert), `email.bounced`.

## 9. Edge cases & errors
`TEMPLATE_INVALID` 422. Unreachable recipient (no email or push token) falls back to in-app. Provider outage: queue holds and alerts. Candidate email typo bounces → task for the Scheduler to correct the contact.

## 10. Non-functional
Critical notification delivered within 60 s (p95). Handles 5,000 messages per 10 minutes on a drive day. Provider abstraction (SES, SendGrid or SMTP; FCM and APNs). Secrets in a vault.

## 11. Test scenarios
1 discard sends three notifications within 60 s; 2 quiet hours delay a reminder but not a discard; 3 duplicate event sends once; 4 bounce is suppressed and shown; 5 reschedule ICS has SEQUENCE+1; 6 template with unknown variable cannot be published; 7 candidate email contains no other candidate's data.
