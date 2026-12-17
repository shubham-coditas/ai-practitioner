---
name: sdd-requirements
description: Use at the start of a project in this monorepo or when a feature idea is vague. Acts as a forward deployed engineer - interviews the user, surfaces assumptions and gaps, and writes REQUIREMENTS.md plus a module map. Triggers - "gather requirements", "new idea", "what should we build", "understand the client need", /gather.
---
# Requirements gathering (forward deployed engineer mode)
Goal: turn a vague need into written, reviewable requirements. No code, no design, no tests in this phase.

## Steps
1. **Read** existing `REQUIREMENTS.md`, any briefs the user points to, and the decision log.
2. **Interview** in rounds of 3-5 questions, never a wall. Cover in order: client and pain today; users and personas; the core user journey end to end; success metrics; scope and explicit non-goals; constraints (budget, deadline, regions, devices, languages, legal); data sources and who owns them; integrations; privacy and location consent; launch and demo expectations.
3. **Challenge**: for each requirement ask "what would we see if this worked?" Replace vague words (fast, nice, relevant) with measurable ones.
4. **Record** in `REQUIREMENTS.md`: assumptions (with owner and validated flag), open questions, decision log, non-goals.
5. **Propose a module map** (module, purpose, phase P0/P1/P2) ordered by value and risk. Put riskiest unknowns (data sources, integrations, ranking or business logic) early.
6. **Summarise back** in plain language: "Here is what I understood." **Gate: user approves REQUIREMENTS.md** before any spec is written.

## Rules
- Do not invent answers; unanswered items stay open questions.
- Separate facts (user said), assumptions (we believe), and decisions (agreed).
- Next skill: `sdd-workflow` for the first module spec.

## 7. After approval: create the modules (scaffold, do not fill)
1. Break the problem into modules: one cohesive capability each, own data, testable alone; order by dependency and risk; always include `00-foundation`. Assign a 3-letter code per module for IDs (`SRC` -> tasks `T-SRC-nn`, tests `SRC-nnn`).
2. Create `ROADMAP.md` (from `_templates/project/ROADMAP.md`) listing every module with phase and dependencies.
3. For each module create `modules/<nn>-<name>/` by copying `_templates/module/` (spec, design, plan, test-cases, tasks), set `Status: Draft`, fill only the header and a 3-line scope. Do not write full specs yet.
4. Then take modules one at a time, in roadmap order, through `sdd-workflow` (spec + design > Gate A > plan + test cases + tasks > Gate B). Never spec all modules in one pass.

## 8. Technology selection (ask the user; never assume)
Run this after goals and scope are clear and before the first plan or any scaffold. Ask in one or two rounds (AskUserQuestion, recommendation first, with the trade-off in each option). Cover:
- Backend language and framework; API style (REST, GraphQL); background jobs
- Frontend framework, rendering (SPA, SSR), styling and component approach, mobile needs (responsive web, PWA, native)
- Database and search; caching; file/media storage
- Auth and user management: local only (simple local accounts or none); no managed identity providers or SSO
- Third-party services: default to none; only free, key-less sources or local fixtures. Anything needing an account, key or payment needs explicit approval first.
- Run setup: local only (local runtime and local database); ask whether local containers are available. Do not offer cloud, hosting or hosted-DB options.
- Testing tools (unit, integration, Playwright), lint/format/type tooling
- Constraints: team skills, client-mandated tech, existing systems, compliance, budget
Then: give a short recommendation with reasons and risks, get confirmation, and record it in the project `CONSTITUTION.md` section 1 (Stack: CONFIRMED, date), the commands table, an ADR (`_templates/docs/adr-template.md`) for each major choice, and `design-system/LIBRARIES.md` (via `sdd-library-vetting`). Do not create `backend/` or `frontend/` skeletons or install anything until the stack is CONFIRMED. If the user says "you decide", propose, explain, and still get an explicit yes.
Any later tech change goes through `sdd-spec-change` plus a new ADR.
