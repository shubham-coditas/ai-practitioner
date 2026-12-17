# ADR 0001: Technology stack
Date: 2026-12-17 · Status: accepted · Deciders: user (explicit answers in session)
## Context
Food Discovery (Dabba) must run locally (monorepo local-only rule). Needs a ledger with exact money handling, a customer web app that is mobile-first, and Playwright end-to-end tests.
## Options considered
1. Django + DRF + PostgreSQL (backend); React + TypeScript + Vite (frontend). Chosen.
2. Node.js + Express + Prisma (backend); same frontend. Rejected: more manual setup for admin and migrations.
3. Next.js for the frontend. Rejected for now: server rendering not needed for a local prototype.
## Decision
Backend: Python 3.12+, Django + DRF, pytest + pytest-django, ruff. Database: PostgreSQL (local). Frontend: React + TypeScript + Vite, TanStack Query, react-hook-form + zod, react-router, Vitest + Testing Library, eslint + prettier. E2E: Playwright.
## Consequences
Two languages (Python, TypeScript). Local PostgreSQL must be installed. Each new library goes through sdd-library-vetting before install.
