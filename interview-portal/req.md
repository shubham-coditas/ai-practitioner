# Interview Management Platform: Requirements

> Status: **Draft for review**. Items marked **[Assumption]** are my calls; please confirm or correct them.
>
> **Confirmed:** a new application built from scratch in a blank repository. Nothing existing has to be migrated or kept compatible.

> The technical plan (stack, data model, phases) is in [plan.md](plan.md).

---

## 1. Purpose

A web app and a mobile app for running interview drives from start to finish:
- schedule interviews by matching **panel availability** with **candidate availability**
- **book cabins** for in-person rounds
- track **check-in and check-out** times for interviewers and candidates
- **auto-discard** a candidate who checks in more than 15 minutes late
- collect **feedback** and generate an **interview summary**
- control access with **roles (RBAC)**

**[Assumption]** It is for internal use by one company's recruitment team (single tenant). It can become multi-tenant later because every table carries `org_id` from day one.

**[Assumption]** Rounds can be **in person** (cabin booking plus Gatekeeper check-in) or **online** (meeting link; join time is recorded by the panel member or the meeting integration).

---

## 2. Roles & Permissions (RBAC)

| Role | What they can do |
|---|---|
| **Super Admin** | Everything, including org settings, roles, users, rules (such as the late threshold) and the audit log |
| **Admin / HR Manager** | Manage drives, jobs, users and reports; override a discard; view all feedback |
| **Scheduler (Recruiter)** | Add candidates, collect availability, create and reschedule interviews, assign the panel, request cabins |
| **Interview Panel** | Set own availability, see own schedule, check in and out, start and end interviews, submit feedback |
| **Candidate** | Submit availability, see own schedule, check in (QR code) or join online, receive notifications |
| **Gatekeeper (Front Desk)** | Check candidates and panel members in and out (QR scan or search), view today's arrivals, mark no-shows |
| **Cabin Manager** | Manage cabins (capacity, equipment, status), approve or assign bookings, block cabins for maintenance |
| **Feedback Reviewer / Hiring Manager** | Read feedback and AI summaries, make the round decision (Select / Reject / Hold / Next round) |

**Model:** permission-based RBAC. Roles are bundles of permissions (for example `interview.create` or `checkin.mark`), so admins can create custom roles. One user can hold several roles. Data is scoped by ownership: a panel member sees only their own interviews.

---

## 3. Modules

### 3.1 Auth & Users
- Email and password plus SSO (Google or Microsoft) for staff. Candidates get a magic link or OTP and need no password.
- JWT access token with a refresh token; account lockout; password reset.
- User management: invite, deactivate, assign roles.

### 3.2 Jobs, Drives & Rounds
- A **job opening** has a **round template** (for example Technical 1 → Technical 2 → HR) with each round's duration and mode.
- A **drive** is an event (for example a walk-in on 12 Dec) that groups many interviews.

### 3.3 Candidates
- Add one at a time or bulk-import from CSV/Excel. Attach a resume.
- Pipeline status: `Applied → Scheduled → Checked-in → In-interview → Completed → Selected/Rejected/On-hold/Discarded/No-show`.
- Duplicate detection by email or phone.

### 3.4 Availability
- **Panel:** recurring weekly slots plus date-specific overrides and leave. A calendar sync (Google or Outlook busy times) is phase 2.
- **Candidate:** picks from offered slots through a link, or enters free windows.
- **Slot finder:** intersects candidate free time, panel free time and a free cabin, then shows ranked options.

### 3.5 Scheduling
- Create, reschedule and cancel interviews; assign one or more panel members.
- Conflict checks: no double-booking of a panel member, candidate or cabin.
- Online rounds: generate a meeting link (phase 2 integration; a manual link field for now).
- Notifications by email and in the app (plus SMS or WhatsApp in phase 2), with calendar invites (.ics).

### 3.6 Cabin Management
- Cabin master data: name, floor, capacity, equipment, status (Available / Maintenance / Blocked).
- Booking is tied to the interview slot plus a buffer (default 10 min, configurable).
- Live board: which cabins are free, occupied or overrunning right now.
- Auto-release: if an interview is discarded or cancelled, the cabin is freed immediately.

### 3.7 Check-in / Check-out (Attendance)
- Every interview gets a QR code. The Gatekeeper scans it, or the candidate self-checks-in at a kiosk.
- Records for **candidate** and **each panel member**: arrival time, interview start, interview end and exit time.
- Online rounds: the panel member marks "candidate joined", or the meeting integration provides the time.
- Late panel member: alert to the Scheduler after 5 minutes (configurable). The panel member is never auto-discarded.

### 3.8 Auto-Discard Rule (15-minute late)
- When an interview is scheduled, a delayed job is queued for `start_time + 15 min`.
- When the job runs, if the candidate is not checked in, the interview becomes `Discarded (Late/No-show)`, the cabin is released, and the panel member, Scheduler and candidate are notified.
- A check-in that arrives after the threshold is **blocked** and the Gatekeeper sees "Discarded: contact the Scheduler".
- An Admin or Scheduler **can override** this with a mandatory reason, which goes into the audit log.
- The threshold can be set per org or per drive. Default: 15 min.
- **[Assumption]** "Late" is measured against the scheduled **interview start**, not against arrival at the building.

### 3.9 Feedback
- A configurable form per round: ratings per skill (1 to 5), strengths, concerns, a recommendation, and free text.
- Feedback is required before the panel member can check out or take the next interview (configurable).
- A panel member cannot see another panel member's feedback until they have submitted their own, to avoid bias.

### 3.10 Interview Summary (AI)
- Generated once all feedback for a round is in: an overall verdict, key strengths and gaps, ratings combined across panel members, disagreements between panel members, and a timeline (scheduled, arrived, started, ended).
- A candidate-level summary across all rounds for the Hiring Manager.
- **[Assumption]** Generated with the Claude API from structured feedback (no audio or transcripts in phase 1). The summary can be edited and is labelled "AI-generated".

### 3.11 Dashboards & Reports
- Today's view: interviews by status, waiting candidates, cabin occupancy, late panel members.
- Reports: no-show and discard rate, time-to-hire, panel load, cabin usage, average delay. Export to CSV.

### 3.12 Notifications
- An event-driven service sends email, in-app and push notifications (mobile), with templates per event and quiet hours.

### 3.13 Audit & Settings
- Every status change, override and permission change is logged with who did it and when.
- Settings: late threshold, buffers, working hours, feedback forms, notification templates.

---

## 4. Core Workflows

**A. Schedule an interview**
1. The Scheduler adds a candidate and sends an availability link.
2. The candidate submits free slots.
3. The slot finder proposes panel member, cabin and time; the Scheduler confirms.
4. The cabin is booked and invites go to the candidate and panel; the discard job is queued.

**B. Interview day (in person)**
1. The candidate arrives and the Gatekeeper scans the QR code. Check-in is recorded, or blocked if the candidate is more than 15 minutes late.
2. The panel member checks in (in the app or at the gate).
3. The panel member taps Start, then End. The times are recorded and the cabin board updates live.
4. The panel member submits feedback.
5. The candidate checks out at the gate.
6. Once all feedback is in, the AI summary is generated and the Hiring Manager decides. The next round is scheduled or the process closes.

**C. Late or no-show**
1. At `start + 15 min` with no check-in, the candidate is auto-discarded, the cabin is freed and everyone is notified.
2. An optional override by an Admin or Scheduler, with a reason, reopens or reschedules the interview.

**Interview state machine**
`Scheduled → CandidateCheckedIn → InProgress → Completed → FeedbackPending → FeedbackDone → Decided`
Side exits: `Cancelled`, `Rescheduled`, `Discarded(Late)`, `NoShow`, `PanelUnavailable`.

---

## 5. Non-Functional Requirements
- Security: RBAC checked on every API call (not only in the UI), personal data encrypted at rest, rate limiting, audit trail.
- Performance: a check-in scan responds in under 1 second; supports a 500-candidate drive day.
- Reliability: the discard job is idempotent and cannot run twice; the queue survives restarts.
- Mobile: if the Gatekeeper loses connection, scans are queued and synced later. A check-in made offline is judged by the time of the scan, not the time of sync.
- Accessible and responsive web UI.

---

## 6. Open Questions for You
1. Internal tool, or a product sold to other companies?
2. Are rounds in person, online, or both in phase 1?
3. Should the 15-minute rule also apply to online rounds?
4. Is there an existing ATS or HR system we must integrate with?
5. Cloud preference: Azure or AWS?
