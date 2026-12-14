# Spec Conventions (apply to every module spec.md)

- **API:** REST JSON under `/api/v1`. Plural nouns, `kebab-case` paths. Auth header `Authorization: Bearer <jwt>`.
- **IDs:** UUID v7 (`id`). Every table has `org_id`, `created_at`, `updated_at`, `created_by`, `updated_by`; soft delete via `deleted_at` where noted.
- **Time:** stored as `timestamptz` UTC, API in ISO-8601 UTC; display converted to org/user timezone.
- **List endpoints:** `?page=1&page_size=25&sort=-created_at&q=text&<filter>=...`; response `{ data: [], page, page_size, total }`.
- **Errors:** `{ "error": { "code": "STRING_CODE", "message": "human text", "details": [{ "field": "x", "issue": "y" }], "request_id": "..." } }`. HTTP: 400 validation, 401 unauthenticated, 403 forbidden, 404 not found, 409 conflict, 422 business-rule violation, 429 rate limit.
- **Idempotency:** mutating endpoints that may be retried (check-in, scan sync, discard) accept `Idempotency-Key`.
- **Concurrency:** entities that are edited concurrently carry `version`; update with stale version returns 409 `VERSION_CONFLICT`.
- **Authorization:** every endpoint lists the required permission; deny by default. Ownership scoping noted as `scope: own`.
- **Audit:** state changes call the audit writer (module 13) in the same transaction.
- **Events:** published to an outbox table then to the queue; payload `{ event, entity_id, org_id, actor_id, occurred_at, data }`.
- **Status:** `P1` = phase 1, `P2` = phase 2.
- **Spec sections:** 1 Scope · 2 Actors & permissions · 3 Data model · 4 API · 5 Rules & validation · 6 Screens · 7 Workflows · 8 Events · 9 Edge cases & errors · 10 Non-functional · 11 Test scenarios.
