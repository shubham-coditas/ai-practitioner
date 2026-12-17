# Contributing (monorepo)
One-time setup: `git config commit.template .gitmessage`

## Branches
`<project>/<type>/<id>-<slug>` where type is feat | fix | test | docs | refactor | chore | hotfix.
Examples: `food-discovery/feat/T-SRC-03-search-api`, `food-discovery/fix/SRC-051-empty-results`, `food-discovery/docs/requirements-v1`.
Never commit to `master` directly.

## Commits (Conventional Commits)
`<type>(<project>/<module>): <summary> [T-XXX-nn, XXX-nnn]`
Examples:
- `test(food-discovery/search): add failing vegan filter tests [SRC-012]`
- `feat(food-discovery/search): implement vegan filter [T-SRC-03, SRC-012]`
- `docs(food-discovery/search): approve spec v1`
Red tests may be their own commit; code + tests + spec/tasks updates together in the green commit.

## Pull requests
One project, one module per PR; aim for under ~400 changed lines. Title = the commit style. Use the PR template: project, module, task IDs, test IDs, spec changes, test output, screenshots/trace for UI. The owner merges (squash); Claude pushes the current branch only when asked to ship, and never merges or force-pushes.

## Tags and releases
`<project>-vX.Y.Z`; release notes from `_templates/docs/release-notes-template.md`.

## Commit checkpoints
One commit per phase, right after the user approves it: scaffold, requirements, stack, roadmap/modules, spec+design, plan+tests+tasks, red tests, each green task, module close, spec changes. Full table and messages: `.claude/skills/sdd-git/SKILL.md`. Each commit keeps `ROADMAP.md` current.
