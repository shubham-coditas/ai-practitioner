# Food Discovery (Dabba): Requirements
Status: APPROVED 2026-12-17 by user (Q-1 and Q-2 accepted as recommended; Q-3 to Q-9 as provisional in section 7). Technology stack (Q-10) is NOT yet confirmed. No stack-dependent code until it is.
Source: discovery call transcript (Aniruddha, Vandith, Rahul, Mitul, Shatakshi). Facts are from the call; assumptions and open questions are marked.

## 1 Client and context
- Dabba connects home cooks (aunties, retired people) with office workers, students and families who want daily home-cooked meals (ghar ka khana) on a monthly subscription.
- Pain today: cooks have no proper way to sell; customers want reliable daily tiffin; ops calls cooks by hand when one cannot cook (sick, gas cylinder empty, festival); the team learns of problems from WhatsApp "what's up" groups; month-end books do not tally.
- Pilot ran before this call (two cooks lost due to overbooking; one user used the free trial four times).

## 2 Users and personas
| Persona | Need |
|---|---|
| Subscriber (office, student, flatmates, family) | Daily meal without thinking; skip or pause; redirect a day's meal to another address; allergy and diet preferences (peanut allergy, Jain, no onion/garlic) |
| Cook (home kitchen) | Publish weekly menu; set daily meal capacity; never be pushed beyond it; set own prices; paid weekly |
| Rider (delivery) | Pick up from several kitchens, drop before lunch, return steel boxes, know if a drop is marked |
| Ops (Rahul's team, 3 people) | See problems before the customer calls; handle replacement cooks, compensation and refunds |
| Finance (Shatakshi) | Month-end tally of every rupee: advances, refunds, cook payouts, compensation |

## 3 Goals and success metrics
- Goal: a subscriber gets a meal every working day, or is compensated.
- Measurable targets (to confirm, see Q-4): 0 cook overbookings (orders never exceed declared capacity); month-end ledger balances to zero difference; every missed or late meal produces a compensation record within the same day.

## 4 Scope
### In scope for the first release (decided on the call)
- Customer app only (Decision D-2). Browse cooks near the user, subscribe monthly with advance payment, skip or pause days, mark a day's meal to go elsewhere before the cut-off, see meal history, allergy and diet filters, flatmate or family shared subscription.
- Record-only ledger for subscription advances, refunds and compensation (Decision D-3). Money moves outside the app.

### Out of scope for the first release (proposed, to confirm)
- Cook app, rider app and ops console (Phase P1). They are needed for the full loop but are deferred. See Q-2.
- Real payment gateway and automated cook payouts (Phase P1, needs approval).
- Referral reward (undecided on call; see Q-6).
- Pricing control by Dabba (cooks set their own prices; not controlled by the platform).

## 5 Constraints
- Local-only rule (root CONSTITUTION section 0): local database, local setup, no hosted services, no cloud accounts, no paid or key-requiring APIs without approval.
- Real-world launch (poster promise: a daily launch) is NOT possible under this rule. The first release is a local prototype and demo (Decision D-1).
- Environments with weak network (IT park basement) matter for the later rider app; not in scope for the customer app now, but offline or retry behaviour must be specified before the rider app.
- Language: English UI with Hindi-English terms (ghar ka khana, sabzi, tiffin). Confirm (Q-7).
- Timeline: not agreed (Q-4).

## 6 Assumptions
| # | Assumption | Owner | Validated? |
|---|---|---|---|
| A-1 | Customers and cooks are in one city cluster at launch; location is needed for "cooks near me" | Aniruddha | No |
| A-2 | Cut-off time for skip or redirect is before the cook buys the market (time not stated) | Rahul | No |
| A-3 | A subscription is priced per meal; customers pay only for meals delivered | Aniruddha | No (principle agreed, price model open) |
| A-4 | Customer location is used only with consent; manual address entry if denied (from project CONSTITUTION) | Team | Partly |
| A-5 | Scale at launch: about 15 cooks and 2,000 subscribers; "50" was said but its meaning is unclear | Vandith to confirm | No |

## 7 Open questions
| # | Question | Asked to | Answer | Date |
|---|---|---|---|---|
| Q-1 | Confirm the local prototype is acceptable for the first demo, and which parts the client will see | Aniruddha | Open | 2026-12-17 |
| Q-2 | Are cook, rider and ops apps needed for the first demo, or can they follow? | Aniruddha | Open | 2026-12-17 |
| Q-3 | Skip or redirect cut-off time, and the rule for a meal the cook cannot make | Rahul / Aniruddha | Recommended: skip or redirect allowed until 21:00 the day before; after that the meal is still charged unless the cook is replaced. If no backup cook is found, the customer gets full credit for that meal. Adopted provisionally by user | 2026-12-17 |
| Q-4 | Target demo date; what "50" means | Aniruddha / Vandith | Recommended: local demo in about 4 weeks; treat "50" as 50 riders (assumption, to confirm). Adopted provisionally by user | 2026-12-17 |
| Q-5 | Compensation rule: amount, who pays, and how fault is decided | Aniruddha / Mitul | Recommended: customer gets a full refund of that meal plus credit at once. Fault is set by rider pickup and drop timestamps. The party at fault has the cost deducted from its next weekly payout. Adopted provisionally by user | 2026-12-17 |
| Q-6 | Free trial limit; referral reward | Aniruddha / Shatakshi | Recommended: one free trial per phone number and per address. Referral gives both sides a credit after the referee's first paid week (amount to set). Adopted provisionally by user | 2026-12-17 |
| Q-7 | Languages and brand | Aniruddha | Recommended: English UI with common Hindi-English food terms; mobile-first; no Hindi UI at launch. Adopted provisionally by user | 2026-12-17 |
| Q-8 | Cook rating and ranking: how new cooks get fair exposure | Aniruddha | Recommended: rating is the average of the last 30 days. New cooks get a ranking boost for their first 20 orders. Adopted provisionally by user | 2026-12-17 |
| Q-9 | Pricing and fees: Dabba's commission on each meal | Aniruddha | Recommended: a platform fee of about 15% of each meal price, paid by the cook from the weekly payout. Business figure to confirm. Adopted provisionally by user | 2026-12-17 |
| Q-10 | Technology stack (asked after scope is final, see sdd-requirements step 8) | Vandith / Aniruddha | Open | 2026-12-17 |

## 8 Decision log
| Date | Decision | Why | Who |
|---|---|---|---|
| 2026-12-17 | D-1: First release is a local prototype and demo, not a live pilot | Local-only rule in the monorepo constitution | User (confirmed in session) |
| 2026-12-17 | D-2: First release includes the customer app only | User choice in session; cook, rider and ops are deferred | User (confirmed in session) |
| 2026-12-17 | D-3: Subscription money is recorded in a ledger; no payment gateway | Local-only rule; no key or account without approval | User (confirmed in session) |
| 2026-12-17 | D-4: Q-3 to Q-9 take the recommended answers in section 7, marked provisional | User asked to go with recommendations; each is revisable at approval | User (in session) |
| 2026-12-17 | Q-10 (technology stack) is NOT decided; recommendation to be confirmed explicitly | Project rule: technology choices are always confirmed by the user | Pending |

## 9 Module map (draft, proposed, not approved)
| Module | Purpose | Phase |
|---|---|---|
| 00-foundation | repo, local config, local DB, seed data, auth skeleton (local accounts) | P0 |
| 01-customer-subscription | browse cooks, subscribe, advance record, diet and allergy preferences | P0 |
| 02-daily-meal-control | skip, pause, redirect before cut-off, meal history, daily status | P0 |
| 03-ledger | advance, refund and compensation records; month-end tally | P0 |
| 04-cook-menu-capacity | cook weekly menu, capacity, weekly payout view (needs Q-2) | P1 |
| 05-rider-delivery | pick-up and drop lists, box returns, offline-safe marking (needs Q-2) | P1 |
| 06-ops-console | issue inbox, replacement cook, compensation (needs Q-2, Q-5) | P1 |
| 07-ratings-fair-ranking | cook ranking with new-cook exposure (needs Q-8) | P2 |
| 08-referral-trial | free trial limits, referral reward (needs Q-6) | P2 |

Risk-first note: the riskiest unknowns are the compensation rule (Q-5) and the meal-replacement rule (Q-3). They drive 02, 03 and 06 and must be settled before the spec for 02.
