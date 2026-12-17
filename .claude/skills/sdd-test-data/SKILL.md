---
name: sdd-test-data
description: Use to design fixtures, factories, seed scripts and the demo dataset for unit, integration, Playwright and staging. Triggers - "seed data", "fixtures", "factory", "demo data", "test data", "mock third party".
---
# Test data
- **Unit**: in-memory builders/factories; no shared mutable state.
- **Integration**: factories creating rows per test in a rolled-back transaction; real DB.
- **E2E**: seed through the API or a seed command before each test, unique data per test (random suffix) so tests are independent and parallel-safe; clean up or use isolated DBs.
- **Third parties**: fake at the boundary with recorded/handwritten fixtures kept in `<project>/e2e/fixtures/` or `tests/fixtures/`; one contract test per integration against the real sandbox, run on a schedule not every PR.
- **Demo dataset**: realistic, deterministic seed (`seed_demo`) for staging and client demos; includes edge cases (long names, missing images, zero results); synthetic, no real personal data.
- Document seed commands in the project README and `.env.example`.
