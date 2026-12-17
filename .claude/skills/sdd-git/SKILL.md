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

## Commit checkpoints (one commit per phase, in order)
Commit right after the user approves each gate, never before, never mixing phases. Stay on the current branch unless the user asks for another; push the current branch after each checkpoint (never force). Update `ROADMAP.md` status in the same commit.
| # | Checkpoint | Commit message |
|---|---|---|
| 1 | Project scaffolded from template | `chore(<project>): scaffold project from template` |
| 2 | Requirements approved | `docs(<project>): approve requirements v1` |
| 3 | Stack confirmed (+ ADR) | `docs(<project>): confirm stack [ADR-0001]` |
| 4 | Module map and module folders | `docs(<project>): add roadmap and scaffold modules` |
| 5 | Spec + design approved (Gate A) | `docs(<project>/<module>): approve spec and design` |
| 6 | Plan + test cases + tasks approved (Gate B) | `docs(<project>/<module>): add plan, test cases and tasks` |
| 7 | Failing tests written (red) | `test(<project>/<module>): add failing tests [XXX-nnn]` |
| 8 | Each task green | `feat(<project>/<module>): <task summary> [T-XXX-nn, XXX-nnn]` |
| 9 | Verified and closed | `docs(<project>/<module>): close module, tick tasks, update roadmap` |
| 10 | Change after approval | `docs(<project>/<module>): spec change <id> <summary>` |
Rules: code commits only after lint, types, secret scan and the task's tests pass; fixes use `fix(...)`; refactors `refactor(...)`; one logical change per commit; no unrelated files (check `git status` first). Show the user the commit list at the end of each module.
