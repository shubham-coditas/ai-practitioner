# 07 Check-in / Check-out: Delivery Plan
Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md) · Tasks: [tasks.md](tasks.md) · Master plan: [../../plan.md](../../plan.md)
**Milestone:** M3 (weeks 12–15) · **Depends on:** 05, 06, 08 (blocked-late rule), 12, PWA shell · **Blocks:** 09 (completion), 11

## Approach
- **Append-only `attendance_events`** plus a current-state projection `interview_attendance` updated in the same transaction. Idempotency through a unique `client_event_id` per device event.
- **Scan flow (hot path, < 1 s):** verify HMAC token locally → load interview by id (indexed) → rule evaluation function (pure, in `packages/shared`: early window, late minutes, blocked threshold, panel presence) → single transaction (insert event, compare-and-set interview status, update projection) → respond; notifications and projections happen asynchronously via the outbox.
- **Rules as a pure function:** `evaluateArrival({start, threshold, earlyWindow, scanTime, status})` returns OK/Early/Late/Blocked with minutes. It is used by the online scan, the offline sync processor and the tests, so all three agree.
- **Offline PWA (Gatekeeper):** html5-qrcode for camera decoding; Dexie stores a local queue of events `{client_event_id, qr_token, occurred_at, device_id}`; Workbox caches the app shell and today's expected-arrivals list (downloaded when online, containing only what the Gatekeeper may see, with PII minimised). Queue sync posts batches (max 500) to `/checkin/sync`; results per event are shown (accepted, conflict, rejected). Manual search works against the cached list.
- **Offline decisions:** the device cannot know about a discard that happens while offline, so events are judged on sync by their own scan time; if the interview was already discarded, the event is stored and flagged as a conflict for Admin decision (module 08). Clock skew is recorded and implausible timestamps rejected.
- **Panel controls:** check-in, Start, End with preconditions (candidate and one panelist present, started before end). Feedback gate checked on checkout and on starting the next interview (module 09 provides the pending check).
- **Panel late watcher:** scheduled job per interview computes `start + 5 min` and `start + threshold` checkpoints (BullMQ delayed jobs plus the sweeper) to alert the Scheduler or move to `panel_unavailable`.
- **Kiosk:** kiosk device token (module 01) with a restricted endpoint set; code plus last-4-digits fallback with rate limiting.
- Online rounds: panel marks "candidate joined"; integration-provided join time is phase 2.

## Frontend
Gatekeeper console (scan, search, tabs, counters, offline banner and queue), kiosk screen, panel interview control, candidate check-in page, arrivals view.

## Data and migrations
`attendance_events` (partitioned by date), `interview_attendance`, `offline_sync_batches`.

## Risks
| Risk | Mitigation |
|---|---|
| Camera scanning fails on low-end phones | Device matrix, manual search fallback, lighting guidance, optional native BarcodeDetector enhancement |
| Offline queue loss | IndexedDB persistence, queue survives restart test CHK-077, export queue as file as last resort |
| Unfair outcomes from offline/late sync | Scan-time judgement plus conflict queue and Admin decision |
| Hot-path latency | Minimal transaction, indexed lookups, no sync side effects; load test CHK-090 |

## Definition of done
CHK P0/P1 cases automated (online and offline); real-device rehearsal completed; load test at 20 scans/s meets p95; audit and event coverage complete.
