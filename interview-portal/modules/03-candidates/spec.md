# 03 Candidates: Detailed Spec
Conventions: [SPEC-CONVENTIONS.md](../../SPEC-CONVENTIONS.md). Requirements: [README.md](README.md).

## 1. Scope
In (P1): candidate CRUD, resume upload, bulk import, duplicate detection, applications per job, pipeline status, timeline, data retention. Out: resume parsing (P2), self-registration portal.

## 2. Actors & permissions
`candidate.read` (Scheduler, Admin, Hiring Manager), `candidate.manage`, `candidate.import` (Scheduler, Admin), `candidate.pii.read` (to see full phone/email; others masked), Candidate (own record via token, read/limited edit).

## 3. Data model
**candidates**: id, full_name, email (citext, normalized), phone_e164, alt_phone, current_company, experience_years numeric, source enum(walk_in, referral, portal, agency, other), notes, timezone, anonymized_at, version. Unique(org_id, email) and unique(org_id, phone_e164) where not null and not anonymized.
**resumes**: id, candidate_id, file_key, filename, mime, size, sha256, uploaded_by, scanned_status enum(pending, clean, infected), is_current.
**applications**: id, candidate_id, job_id, drive_id?, status (pipeline enum below), current_round_seq, decided_at, decision_reason, version. Unique(candidate_id, job_id).
**import_batches**: id, file_key, uploaded_by, status enum(validating, ready, committed, failed), total, valid, invalid, duplicates. **import_rows**: batch_id, row_no, raw jsonb, status enum(valid, invalid, duplicate), errors jsonb, matched_candidate_id.
**Pipeline status:** applied, scheduled, checked_in, in_interview, completed, selected, rejected, on_hold, discarded, no_show.

## 4. API
| Method & path | Permission |
|---|---|
| GET /candidates | candidate.read; filters: q, job_id, drive_id, status, round, source |
| POST /candidates | candidate.manage: body + application(s); returns 409 `DUPLICATE_CANDIDATE` with matches unless `?on_duplicate=link` |
| GET/PATCH /candidates/:id | read / manage |
| POST /candidates/:id/resume | manage: multipart, ≤5 MB, pdf/doc/docx; virus scan async |
| GET /candidates/:id/resume/download | read: short-lived signed URL, access logged |
| POST /candidates/:id/applications | manage: add to another job |
| PATCH /applications/:id/status | admin override only, reason required |
| GET /candidates/:id/timeline | read: interviews, attendance, feedback status, decisions |
| POST /candidates/import (upload) → GET /candidates/import/:batch → POST /candidates/import/:batch/commit | candidate.import |
| GET /candidates/import/template | CSV template |
| POST /candidates/:id/send-availability-link | availability.request (module 04) |
| POST /candidates/:id/merge | candidate.manage: {into_id} |
| POST /candidates/:id/anonymize | Admin; also run by retention job |

## 5. Rules & validation
- Name 2–120 chars; email RFC valid and lowercased; phone normalised to E.164 using org default country; at least one of email/phone required (both preferred since candidate access uses email).
- Duplicate = same email OR same phone; import row marked `duplicate` with the matched id; options per batch: skip, link to existing, update blanks only.
- Import limits: 2,000 rows, 5 MB, CSV/XLSX; header mapping step; validation before commit; commit is all-valid-rows transaction in chunks and resumable; error report downloadable.
- Pipeline status is system-driven: scheduled (interview created), checked_in, in_interview, completed, then decision statuses; discarded/no_show from module 08. Manual change only by Admin with reason; audited.
- Candidate can have several applications; interviews belong to an application.
- PII: encrypted at rest (column-level for phone/email optional), masked in lists for roles without `candidate.pii.read`, every PII view/export audited.
- Retention: anonymise (name → "Anonymised", contact removed, resume deleted) N months after final decision; legal-hold flag blocks.

## 6. Screens
- **List:** name, job, drive, status chip, next interview, source; bulk select (send availability link); filters and saved views.
- **Add candidate:** form (name, email, phone, job/drive, source, experience, resume upload); live duplicate warning on blur.
- **Import:** step 1 upload, step 2 map columns, step 3 validation summary (valid/invalid/duplicate with row table), step 4 commit and report.
- **Detail:** header (status, job, contacts), tabs Overview, Timeline, Resume (inline viewer), Interviews, Notes, Activity; actions: send availability link, schedule, add application, merge.

## 7. Workflows
Create → (duplicate check) → application `applied` → availability link → scheduling (module 05) → status transitions by events → decision (module 09/10). Import: upload → parse → validate → review → commit.

## 8. Events
`candidate.created|merged|anonymized`, `application.status_changed`, `import.committed`.

## 9. Edge cases & errors
`DUPLICATE_CANDIDATE` 409, `FILE_TYPE_NOT_ALLOWED` 400, `FILE_TOO_LARGE` 413, `IMPORT_TOO_LARGE` 422, `RESUME_INFECTED` 422. Same person with two emails: manual merge moves applications, interviews, feedback to target, keeps audit. Candidate edits own contact: re-verification via OTP. Deleting is not allowed, only anonymise.

## 10. Non-functional
Import 2,000 rows validated < 30 s. List p95 < 300 ms at 50k candidates (trigram index on name, btree on email/phone). Resumes in private object storage with server-side encryption.

## 11. Test scenarios
1 duplicate email blocked; 2 phone formats `98765 43210` and `+919876543210` match; 3 import reports per-row errors and commits valid rows; 4 status cannot be edited by Scheduler directly; 5 masked phone for role without PII permission; 6 anonymise removes resume and contact; 7 merge keeps timeline.
