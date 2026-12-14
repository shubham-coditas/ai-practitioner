# 03 Candidates: Delivery Plan
Spec: [spec.md](spec.md) · Tests: [test-cases.md](test-cases.md) · Tasks: [tasks.md](tasks.md) · Master plan: [../../plan.md](../../plan.md)
**Milestone:** M1 (weeks 5–7) · **Depends on:** 02, 14, 13, file service · **Blocks:** 04, 05

## Approach
- **Normalisation first:** email lowercased (citext), phone to E.164 using the org default country (a phone-number library is not on the approved list, so start with a small, tested normaliser for the configured country and vet `libphonenumber-js` before widening; see LIBRARIES.md process). Unique indexes on normalised email and phone, excluding anonymised rows.
- **Applications** separate the candidate (a person) from the candidacy (candidate × job) and carry the pipeline status. Status is derived from interview events consumed from scheduling, attendance and discard; manual change only by Admin with reason.
- **Import pipeline:** upload → store batch → parse with papaparse (CSV only in P1; XLSX deferred until a library passes vetting) → column mapping → row validation and duplicate matching → review screen → commit in chunks inside idempotent transactions → downloadable report. Limits 2,000 rows / 5 MB. Cells beginning with `=`, `+`, `-`, `@` are neutralised on export.
- **Resume handling:** private object storage, size/type checks by content sniffing as well as extension, asynchronous virus scan (ClamAV over its socket protocol, to be vetted; until then files stay `pending` and are not downloadable), signed short-lived download URLs, every download audited.
- **PII:** column-level masking in the serializer layer based on `candidate.pii.read`; encryption at rest through the database and storage platform; retention job calls `anonymise()`.
- **Search:** `pg_trgm` index on name; btree on email and phone.
- **Merge:** transactional move of applications, interviews, feedback and availability to the target, with audit; source is retired and kept for traceability.

## Frontend
Candidates list (filters, bulk "send availability link"), add candidate form with live duplicate warning, import wizard (upload, map, validate, commit, report), candidate detail with timeline, resume viewer, merge dialog.

## Data and migrations
`candidates`, `resumes`, `applications`, `import_batches`, `import_rows`; indexes for search and uniqueness.

## Risks
| Risk | Mitigation |
|---|---|
| Duplicate detection false positives or misses | Normalisation tests (CAN-003/005), merge tool, review step in import |
| Malicious files | Type sniffing, size cap, virus scan before release, private storage |
| PII exposure | Masking at serializer, access audit, retention |
| XLSX demand | Documented deferral; vet a library when requested |

## Definition of done
CAN P0/P1 cases automated; import of 2,000 rows under 30 s; masking verified by role; anonymise and merge tested on realistic data.
