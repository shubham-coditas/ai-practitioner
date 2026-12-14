# 12 Notifications: Tasks
Plan: [plan.md](plan.md) · Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md).

## M0 minimum
- [ ] T-NTF-01 (M) `MailProvider` interface with Nodemailer SMTP implementation; mandatory templates (invite, reset, OTP, lock notice) rendered with safe renderer — tests NTF-012
## Core service (M2)
- [ ] T-NTF-02 (M) Migrations: notification_templates, notification_rules, notifications, notification_deliveries, device_tokens
- [ ] T-NTF-03 (L) Outbox consumer, rule engine, recipient resolvers, per-recipient rendering, dedupe — tests NTF-001..012, 020, 050
- [ ] T-NTF-04 (M) Template engine decision (vet a library or in-house `{{var}}` renderer), schema validation, escaping, versions, locale fallback — tests NTF-040..044
- [ ] T-NTF-05 (M) Email channel: queue, retry/backoff, bounce webhook, suppression list, failed-delivery list and retry — tests NTF-021..024, 072
- [ ] T-NTF-06 (M) ICS writer (UID, SEQUENCE, METHOD, timezone) and attachment on schedule/reschedule/cancel — tests NTF-002/003/052
- [ ] T-NTF-07 (M) In-app inbox API plus SSE stream, unread count, mark read, deep links — tests NTF-060..062
## M3 additions
- [ ] T-NTF-08 (M) Push channel: `PushProvider` (FCM), device token lifecycle, logout cleanup — tests NTF-063
- [ ] T-NTF-09 (M) Preferences API, quiet hours (recipient timezone), critical bypass, mandatory events — tests NTF-030..034
- [ ] T-NTF-10 (S) Event catalogue implementation checklist (all events in spec) with sample payload fixtures — tests NTF-001..012
- [ ] T-NTF-11 (S) Fallbacks: no push token → in-app, no email → in-app and Scheduler task — tests NTF-025/026
## Frontend
- [ ] T-NTF-12 (M) Preferences matrix page; bell dropdown integration (module 15)
- [ ] T-NTF-13 (M) Admin template editor (variable picker, preview, versions, test send) and delivery log — tests NTF-040..046, 072
## Quality
- [ ] T-NTF-14 (M) Sandbox provider tests; ICS import verification in Outlook, Google, Apple — tests NTF-052/053
- [ ] T-NTF-15 (M) Latency and throughput tests (critical ≤ 60 s p95, 5,000 messages in 10 min) — tests NTF-070/071
- [ ] T-NTF-16 (S) Audit for template and preference changes — tests NTF-073
