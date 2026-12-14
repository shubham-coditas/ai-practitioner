# 12 Notifications: Test Cases
Spec: [spec.md](spec.md). Type: F=functional, N=negative, S=security, E=edge, NF=non-functional. Priority: P0/P1/P2. Use a mail sandbox and mocked push provider.

## Event routing
| ID | Title | Preconditions | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|---|
| NTF-001 | Interview scheduled | Interview created | Observe | Candidate, panel, Scheduler get email + in-app/push; ICS attached | F | P0 |
| NTF-002 | Reschedule | Reschedule | Observe | Updated invite; same ICS UID, SEQUENCE+1 | F | P0 |
| NTF-003 | Cancel | Cancel | Observe | METHOD:CANCEL ICS and notices | F | P0 |
| NTF-004 | Discard notifications | Discard runs | Observe | Panel, Scheduler, candidate notified ≤ 60 s | F | P0 |
| NTF-005 | Override notifications | Override | Observe | Same three recipients informed | F | P1 |
| NTF-006 | Candidate checked in | Check-in | Observe | Panel gets in-app/push | F | P1 |
| NTF-007 | Panel late | No panelist at +5 | Observe | Scheduler push + in-app, once | F | P0 |
| NTF-008 | Availability requested/reminder/expired | Flow | Observe | Candidate email; Scheduler in-app on submit/expiry | F | P0 |
| NTF-009 | Feedback pending reminders | Interview ends | Observe | +15 min, +1 h, +1 day; stop after submit | F | P1 |
| NTF-010 | Summary ready / decision made | Events | Observe | HM / Scheduler+Admin notified | F | P1 |
| NTF-011 | Cabin blocked/overrun | Events | Observe | Scheduler and Cabin Manager notified | F | P1 |
| NTF-012 | Invite and password reset | Events | Observe | Mandatory email, not suppressible | F | P0 |

## Dedupe, retry, failures
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| NTF-020 | Duplicate event | Publish same event twice | One notification per recipient/channel | E | P0 |
| NTF-021 | Provider failure retry | Mock failure | Retries at 1, 5, 30 min; then `failed` with error | E | P0 |
| NTF-022 | Hard bounce | Bounce webhook | Status bounced; address suppressed; Scheduler task to fix contact | F | P1 |
| NTF-023 | Provider outage | Provider down | Queue holds, alert, nothing lost; delivered after recovery | E | P0 |
| NTF-024 | Manual retry | Admin retries failed | Re-sent once | F | P2 |
| NTF-025 | No push token | User without device | Falls back to in-app | E | P1 |
| NTF-026 | No email | Candidate without email | In-app/none; flagged to Scheduler | E | P1 |
| NTF-027 | Outbox atomicity | Business tx rolls back | No notification sent | E | P0 |

## Preferences and quiet hours
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| NTF-030 | Quiet hours delay non-critical | Reminder at 22:00 | Delivered 08:00 | F | P1 |
| NTF-031 | Critical bypasses quiet hours | Discard at 22:00 | Sent immediately | F | P0 |
| NTF-032 | Channel opt-out | Disable push for an event | No push; others delivered | F | P1 |
| NTF-033 | Mandatory events cannot be disabled | Try to disable invite/reset | Not possible | N | P1 |
| NTF-034 | Quiet hours timezone | User tz differs | Computed in user tz | E | P1 |

## Templates
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| NTF-040 | Edit and preview | Edit template, preview with sample data | Rendered correctly | F | P1 |
| NTF-041 | Unknown variable blocks publish | Add `{{foo}}` | 422 `TEMPLATE_INVALID` | N | P0 |
| NTF-042 | HTML escaping | Candidate name `<b>x</b>` | Escaped in email | S | P0 |
| NTF-043 | Locale fallback | Missing locale | Org default used | F | P2 |
| NTF-044 | Versioning | Publish new version | Old retained; deliveries record version | F | P2 |
| NTF-045 | Test send | Send test to self | Received | F | P2 |
| NTF-046 | Permission | Admin (not Super Admin) | Edit template | 403 | S | P1 |

## Privacy and content
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| NTF-050 | Candidate email isolation | Generate candidate emails in a bulk run | Each contains only that candidate's data | S | P0 |
| NTF-051 | Secure links | Inspect candidate link | Tokenised, expiring; no PII in URL | S | P0 |
| NTF-052 | ICS correctness | Import in Outlook/Google | Correct time, timezone, location/link | F | P1 |
| NTF-053 | Mobile-friendly email | Render on mobile clients | Readable, links tappable | NF | P2 |

## In-app and push
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| NTF-060 | Bell and unread count | Receive items | Count correct; real-time via stream | F | P1 |
| NTF-061 | Mark read / all read | Actions | Updated everywhere | F | P1 |
| NTF-062 | Deep link | Click item | Opens entity, permission re-checked | F | P1 |
| NTF-063 | Device token lifecycle | Register, logout, delete | Token removed; no push after logout | S | P1 |

## Non-functional
| ID | Title | Steps | Expected | Type | Pri |
|---|---|---|---|---|---|
| NTF-070 | Critical latency | Trigger discard | p95 ≤ 60 s | NF | P0 |
| NTF-071 | Throughput | 5,000 messages in 10 min | All delivered, no duplicates | NF | P1 |
| NTF-072 | Delivery log | Filter by status/event | Accurate; retry works | F | P2 |
| NTF-073 | Audit | Template and preference changes | Audit rows | F | P2 |
