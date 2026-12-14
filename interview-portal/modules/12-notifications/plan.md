# 12 Notifications: Delivery Plan
Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md) · Tasks: [tasks.md](tasks.md) · Master plan: [../../plan.md](../../plan.md)
**Milestone:** minimal email sender in M0 (auth emails); full email, in-app and ICS in M2; push and quiet hours in M3 · **Depends on:** outbox, 13, 15, user preferences · **Consumed by:** every module

## Approach
- **Event-driven:** the notification service is an outbox consumer. A rules table maps `event_key → recipient resolvers → channels → critical flag`. Resolvers (`candidate`, `panel`, `scheduler`, `drive_admins`, `hiring_manager`, `cabin_managers`) are small functions that turn an event payload into recipients using module services, never raw table access.
- **Rendering:** templates stored per event/channel/locale with versions; Handlebars-style variables validated against a per-event schema; HTML escaped by default; publish blocked if a variable is unknown. The templating engine must pass vetting before use (a small safe in-house renderer limited to `{{var}}` and simple loops is the fallback).
- **Delivery:** one BullMQ queue per channel; email through Nodemailer behind a `MailProvider` interface (SMTP in dev, SES or Azure/SMTP in production); push through FCM behind a `PushProvider` interface (official SDK exception); in-app rows written in the same step and pushed over SSE.
- **Reliability:** dedupe key per `(event, entity, recipient, version)`; retries at 1, 5 and 30 minutes; bounce webhooks suppress addresses and raise a Scheduler task; provider outage leaves jobs queued with alerts.
- **Quiet hours and preferences:** evaluated per recipient timezone; critical events bypass; mandatory events (invite, reset, OTP) cannot be turned off.
- **ICS:** a small RFC 5545 writer (in-house, tested against Outlook/Google imports): stable UID per interview, SEQUENCE increments, METHOD REQUEST/CANCEL, UTC times with correct TZID handling.
- **Privacy:** candidate messages are rendered per recipient with only that candidate's data; links carry tokens, never PII.

## Frontend
Bell dropdown and notification centre (module 15), preferences matrix, admin template editor with preview and test send, delivery log with retry.

## Data and migrations
`notification_templates`, `notification_rules`, `notifications`, `notification_deliveries`, `device_tokens`.

## Risks
| Risk | Mitigation |
|---|---|
| Missed critical notifications on drive day | Priority queue for critical events, latency alarms (p95 ≤ 60 s), delivery log |
| Duplicate or wrong-recipient messages | Dedupe keys, per-recipient rendering tests NTF-050 |
| Provider limits or outage | Provider interfaces, retry/backoff, alerts, secondary SMTP option |
| ICS incompatibility | Import tests on Outlook, Google Calendar, Apple Calendar |

## Definition of done
NTF P0/P1 cases automated with sandbox providers; event catalogue implemented; ICS verified in three calendar clients; failure and bounce paths demonstrated.
