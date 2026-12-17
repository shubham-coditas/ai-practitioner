# Roadmap and module index
Created from the approved module map in REQUIREMENTS.md (approved 2026-12-17). One row per module; folders exist under `modules/`.
| # | Module | Code | Purpose | Phase | Depends on | Spec | Design | Tests | Plan | Tasks | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 00 | foundation | FND | repo, local config, local DB, seed data, auth skeleton (local accounts) | P0 | - | todo | n/a | todo | todo | todo | not started |
| 01 | customer-subscription | CUS | browse cooks, subscribe, advance record, diet and allergy preferences | P0 | 00 | Draft | todo | todo | todo | todo | not started |
| 02 | daily-meal-control | DMC | skip, pause, redirect before cut-off, meal history | P0 | 01 | Draft | todo | todo | todo | todo | not started |
| 03 | ledger | LED | advance, refund, compensation records; month-end tally | P0 | 01, 02 | Draft | todo | todo | todo | todo | not started |
| 04 | cook-menu-capacity | CKM | weekly menu, capacity, weekly payout view | P1 | 00 | Draft | todo | todo | todo | todo | not started |
| 05 | rider-delivery | RDL | pick-up and drop lists, box returns, offline-safe marking | P1 | 02, 04 | Draft | todo | todo | todo | todo | not started |
| 06 | ops-console | OPS | issue inbox, replacement cook, compensation | P1 | 03, 04, 05 | Draft | todo | todo | todo | todo | not started |
| 07 | ratings-fair-ranking | RNK | 30-day rating, new-cook boost | P2 | 04 | Draft | todo | todo | todo | todo | not started |
| 08 | referral-trial | REF | free trial limits, referral credit | P2 | 01, 03 | Draft | todo | todo | todo | todo | not started |
Statuses per artifact: todo, Draft, Approved. Update in the same PR as the artifact.
