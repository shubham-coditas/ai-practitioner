# 03 Candidates: Tasks
Plan: [plan.md](plan.md) · Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md).

## Database
- [ ] T-CAN-01 (M) Migrations: candidates, resumes, applications, import_batches, import_rows; citext email, normalised phone, partial unique indexes, trigram index
## Core
- [ ] T-CAN-02 (M) Normalisers: email, phone (E.164 for org country), name; unit tests for formats — tests CAN-003/005 (note: vet `libphonenumber-js` before supporting multiple countries)
- [ ] T-CAN-03 (M) Candidates API: create with application(s), get, patch with version, list with filters and search — tests CAN-001..010, 061
- [ ] T-CAN-04 (M) Duplicate detection and `on_duplicate=link`; merge operation (move applications, interviews, feedback, availability) — tests CAN-004..006, 062
- [ ] T-CAN-05 (M) Pipeline status projection from events (scheduled, checked-in, in-interview, completed, discarded, no-show, decisions) and Admin override with reason — tests CAN-050..054
- [ ] T-CAN-06 (S) Timeline endpoint aggregating interviews, attendance, feedback status, decisions — tests CAN-060
## Resumes
- [ ] T-CAN-07 (M) Upload endpoint with type sniffing, size limit, storage, version history; signed download with audit — tests CAN-020..026
- [ ] T-CAN-08 (M) Virus-scan hook (ClamAV socket client, vetted/approved first), quarantine state — tests CAN-023
## Import
- [ ] T-CAN-09 (L) Import pipeline: upload, parse (papaparse), mapping, validate, duplicate match, review, chunked idempotent commit, error report CSV — tests CAN-030..037, 040
- [ ] T-CAN-10 (S) Template download; CSV-injection neutralisation on export — tests CAN-038/039
## Privacy
- [ ] T-CAN-11 (M) PII masking in serializers by permission; PII view/export auditing — tests CAN-063/064
- [ ] T-CAN-12 (M) Anonymise operation, legal-hold flag, retention hook for module 13 — tests CAN-065/066
- [ ] T-CAN-13 (S) Candidate self-edit of contact with OTP re-verification (candidate session) — tests CAN-067
- [ ] T-CAN-14 (S) "Send availability link" action wiring to module 04 — tests CAN-068
## Frontend
- [ ] T-CAN-15 (M) Candidates list (filters, saved views, bulk action) and add form with live duplicate warning
- [ ] T-CAN-16 (L) Import wizard (4 steps) with validation table and report download
- [ ] T-CAN-17 (M) Candidate detail: header, tabs (overview, timeline, resume viewer, interviews, notes, activity), merge dialog
## Quality
- [ ] T-CAN-18 (M) Integration tests for P0/P1 cases; 50k-candidate search benchmark — tests CAN-061, 040
