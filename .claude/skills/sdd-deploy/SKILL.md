---
name: sdd-deploy
description: Use to set up or run CI/CD, environments, config and secrets, database migrations, release, and rollback for a project. Triggers - "deploy", "CI", "pipeline", "staging", "production", "release", "rollback", "environment", "docker".
---
# CI/CD and release
**Local-only default (CONSTITUTION section 0):** environments are `local` and `test` on this machine. Do not create cloud resources, hosted environments, logins or cloud deploys. Treat the staging/production, cloud and hosting parts below as templates for if the owner later asks; until then "release" means a tagged, locally runnable version with release notes.
Paths relative to the project folder; stack and hosting from CONSTITUTION. Ask the user before creating cloud resources or deploying anywhere.
## Set up once
1. **Environments**: local, CI, staging (prod-like, seeded demo data), production. Document each in `docs/environments.md` (URL, owner, how to deploy, config source).
2. **Config and secrets**: env vars only; `.env.example` current; real secrets in the platform secret store, never in git; rotate on exposure.
3. **CI** (copy `_templates/ci/ci.yml` to repo-root `.github/workflows/<project>-ci.yml`, path-filtered to the project): install, lint, typecheck, unit, integration (real DB service), build, Playwright with report and trace artifacts, dependency audit. Required checks on main.
4. **Containers/IaC** if used: pinned base images, health endpoint, non-root user.
5. **Observability**: structured logs, error tracking, health/readiness, key metrics and alerts; log no secrets or precise personal data.
## Per release
Checklist: all checks green on the release commit; migrations reviewed (backward compatible, applied before code); feature flags set; rollback plan written (previous artifact + migration reversal or forward fix); release notes drafted (`docs/releases/vX.Y.md`); deploy to staging, run Playwright smoke, then production; watch logs/alerts 30 min; tag the release.
Never deploy, push tags or touch production without explicit user approval for that action (a normal branch push is allowed).
