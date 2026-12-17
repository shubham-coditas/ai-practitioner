# Spec Conventions
## IDs
- Module folders: `modules/<nn>-<name>`. Module code: 3 letters (e.g. FND, SRC, MAP).
- Tasks `T-XXX-nn`; test cases `XXX-nnn` (001-049 unit, 050-099 integration, 100+ E2E); rules `R<n>`; error codes `UPPER_SNAKE`.
## API
- JSON, versioned `/api/v1/`. Pagination `?page=&page_size=`. Timestamps ISO-8601 UTC.
- Error envelope: `{ "error": { "code": "STRING", "message": "human text", "details": {} } }`. New codes are added to the module spec first.
## Spec quality
- Acceptance criteria use Given / When / Then with a concrete example input and output.
- If it cannot be tested, rewrite it.
## Status values
Spec: Draft | Approved. Test: todo | red | green.
