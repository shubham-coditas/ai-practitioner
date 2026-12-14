# 04 Availability: Detailed Spec
Conventions: [SPEC-CONVENTIONS.md](../../SPEC-CONVENTIONS.md). Requirements: [README.md](README.md).

## 1. Scope
In (P1): panel weekly rules, exceptions, leave, candidate availability via link, slot finder with ranking and soft holds. Out (P2): Google/Outlook calendar busy sync.

## 2. Actors & permissions
Panel `availability.own`; Scheduler `availability.request`, `availability.read`, `slot.find`; Candidate (token scope `availability`); Admin full.

## 3. Data model
**panel_availability_rules**: id, user_id, weekday 0–6, start_time, end_time (local to user tz), valid_from, valid_to, mode_allowed enum(in_person, online, both).
**availability_exceptions**: id, user_id, date_from, date_to, start_time?, end_time?, type enum(unavailable, extra_available), reason.
**candidate_availability_requests**: id, application_id, token_hash, status enum(sent, viewed, submitted, expired, cancelled), offered_slots jsonb?, mode enum(pick_offered, free_windows), expires_at, sent_by, reminder_count, last_reminder_at, submitted_at.
**candidate_availability**: id, request_id, candidate_id, start_at, end_at, preference int?.
**slot_holds**: id, key (panel+cabin+candidate+start), start_at, end_at, held_by, expires_at, interview_id?.
Free time is computed, not stored.

## 4. API
| Method & path | Permission |
|---|---|
| GET/PUT /me/availability/rules | availability.own: replace weekly rules |
| POST/DELETE /me/availability/exceptions | availability.own (leave, extra) |
| GET /users/:id/availability?from&to | availability.read: computed free windows |
| POST /availability-requests | availability.request: {application_id, mode, offered_slots?, expires_in_hours} → emails link |
| GET /availability-requests?status&drive_id | availability.read |
| POST /availability-requests/:id/remind, /cancel | availability.request |
| GET /candidate/availability (token) | returns offered slots or window limits |
| POST /candidate/availability (token) | submit picks/windows; one active submission, can edit until expiry or scheduled |
| POST /slots/find | slot.find: {application_id, round_seq, date_from, date_to, panel_user_ids?, mode, limit} → ranked proposals with panel, cabin, start/end, score |
| POST /slots/hold, DELETE /slots/hold/:id | slot.find: 10 min hold |

## 5. Rules & validation
- Free(panel) = weekly rules ∪ extra_available − unavailable − leave − existing interviews (± buffer, ± travel gap setting) within working hours.
- Free(candidate) = submitted windows − existing interviews; must be ≥ round duration.
- Slot candidates generated on slot grid (default 15 min) for each (panel combo × time); require panel_size_min panelists whose skills cover the round skills; cabin free for [start, end+buffer] if in-person (module 06 query); online skips cabin.
- Ranking score: earliest start (weight 0.4), candidate preference (0.2), panel load balance (0.2), cabin continuity/floor (0.1), minimal gaps for panel (0.1); tie → earliest. Weights configurable (P2).
- Hold: creating a hold blocks others' finder results for 10 min; confirming schedule converts it, expiry releases it.
- Link: 32-byte token, TTL default 72 h, max 3 reminders (24 h apart), expired shows "request a new link".
- Candidate windows: not in the past, within drive dates, max 14 days ahead, max 20 windows.
- Timezone: panel rules in user tz, candidate windows in candidate tz (default org tz), stored UTC.

## 6. Screens
- **My availability:** weekly grid (drag to paint hours), exceptions list, leave form, preview of next 2 weeks with booked interviews overlaid.
- **Candidate availability (public link):** drive/job info, either list of offered slots (checkboxes with preference stars) or calendar to add windows, timezone selector, Submit/Update, confirmation page.
- **Requests tracker:** table candidate, status chip, sent, expires, reminders; actions remind/cancel/resend.
- **Slot finder:** inputs candidate, round (prefilled), date range, panel override; results as ranked cards (time, panel names, cabin, load indicator); "Hold & schedule" button leading to module 05; empty state suggests widening range.

## 7. Workflows
Request → email link → candidate submits → status submitted + notify Scheduler → finder → hold → confirm (05) → availability marked consumed. Expiry job marks expired + notifies Scheduler.

## 8. Events
`availability.requested|submitted|expired|reminded`, `slot.held|released`.

## 9. Edge cases & errors
`REQUEST_EXPIRED` 410, `ALREADY_SUBMITTED` 409 (edit allowed before schedule), `NO_SLOTS` 200 with empty list and reasons (no panel/no cabin/no candidate overlap), `HOLD_EXPIRED` 409, `WINDOW_TOO_SHORT` 422. Panel updates availability after being scheduled: existing interviews unaffected but flagged if conflicting. DST transitions handled by storing UTC and rules in local tz.

## 10. Non-functional
Slot find p95 < 2 s for 30 panelists × 14 days × 5 cabins (precomputed interval trees, indexed queries). Link pages work on mobile 360 px, no login.

## 11. Test scenarios
1 finder never returns double-booked panel/candidate/cabin; 2 leave day removes slots; 3 hold excludes slot from second scheduler; 4 expired link rejected and Scheduler notified; 5 online round ignores cabins; 6 candidate in other timezone sees converted times; 7 skill mismatch excludes panelist.
