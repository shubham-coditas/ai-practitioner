# 07 Check-in / Check-out: Tasks
Plan: [plan.md](plan.md) · Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md).

## Rules and data
- [ ] T-CHK-01 (M) Migrations: attendance_events (partitioned), interview_attendance, offline_sync_batches; unique `client_event_id`
- [ ] T-CHK-02 (M) Pure `evaluateArrival` rules in `packages/shared` (early window, late minutes, blocked threshold, boundary at +15:00/+15:01) with exhaustive unit tests — tests CHK-001..005, DIS-012/013
- [ ] T-CHK-03 (M) QR token verification (HMAC, version, expiry) and reissue on reschedule — tests CHK-008..011
## Online endpoints
- [ ] T-CHK-04 (L) `POST /checkin/scan` hot path: verify, evaluate, transaction (event, status compare-and-set, projection), idempotency, verdict payload — tests CHK-001..014
- [ ] T-CHK-05 (M) Manual check-in with reason, search (today only), kiosk and candidate self check-in endpoints — tests CHK-015..020
- [ ] T-CHK-06 (M) Panel endpoints: check-in, start, end, checkout with preconditions and feedback gate hook — tests CHK-030..042
- [ ] T-CHK-07 (S) Online round: mark candidate joined, lateness from join time — tests CHK-060..062
- [ ] T-CHK-08 (M) Arrivals API (expected, arrived, waiting, in interview, done, no-show) with SSE updates; no-show action — tests CHK-053..055
- [ ] T-CHK-09 (M) Panel-late watcher jobs (+5 min alert, +threshold → `panel_unavailable`) — tests CHK-050..052
## Offline
- [ ] T-CHK-10 (L) `POST /checkin/sync`: batch up to 500, order by scan time, per-event result, timestamp plausibility and skew, conflict flagging (hands off to module 08) — tests CHK-071..079
- [ ] T-CHK-11 (L) PWA offline engine: html5-qrcode integration, Dexie queue, today's list cache, background and manual sync, queue status UI — tests CHK-070, 077
- [ ] T-CHK-12 (M) Offline simulation tests (network throttling, app restart, duplicate resync) — tests CHK-070..080
## Frontend
- [ ] T-CHK-13 (L) Gatekeeper console: scan button, manual search, verdict card (design-system verdicts), tabs and counters, offline banner — tests CHK-093
- [ ] T-CHK-14 (M) Kiosk screen with auto-reset and rate limit — tests CHK-019/020
- [ ] T-CHK-15 (M) Panel interview control and candidate check-in pages
## Quality
- [ ] T-CHK-16 (M) Load test 20 scans/s and 500-candidate simulation — tests CHK-090..092
- [ ] T-CHK-17 (M) Real-device rehearsal (camera, low bandwidth, lighting) — links T-X-05
- [ ] T-CHK-18 (S) Audit and events (`checkin.*`, `panel.late`, `offline.sync_completed`) — tests CHK-094
