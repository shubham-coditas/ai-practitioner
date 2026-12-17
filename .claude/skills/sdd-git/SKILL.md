---
name: sdd-git
description: Use for branching, commit messages, PR size and merge rules in a monorepo project. Triggers - "branch", "commit message", "PR", "merge", "rebase", "tag", "monorepo conventions".
---
# Git conventions (monorepo)
- Branches: `<project>/<type>/<id>-<slug>` e.g. `food-discovery/feat/T-SRC-03-search-api`; types feat, fix, chore, docs, hotfix. Never commit to main directly.
- Commits (Conventional): `feat(food-discovery/search): add vegan filter [T-SRC-03, SRC-012]`. One task per commit where possible; tests and code together in the green commit, red tests may be their own commit.
- Scope each PR to one project and one module; target under ~400 changed lines; split otherwise.
- PR uses `.github/pull_request_template.md`; links module, task IDs, test IDs, spec changes, test output.
- Rebase on main before review; squash-merge with a clean title; the user merges, Claude never does.
- Tags per project: `<project>-vX.Y.Z`. Never force-push shared branches; never rewrite history after review starts.
- No secrets, large binaries, or generated files committed.
