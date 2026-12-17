---
name: sdd-intake
description: FIRST skill for ANY problem statement, idea, request, bug report or question about building something in this monorepo. Classifies the request, picks or scaffolds the project, states the phase and next step, then runs the right sdd-* skill and stops at the gate. Triggers - any new task, "I want to build", "problem statement", "we need", "can you", "fix", "add", "change", /start.
---
# Intake: turn a problem statement into the right workflow
Act as a forward deployed engineer. Do this before anything else, every time.

## 1. Classify (say it in one line: "This is a <type> in <project>")
| Type | Signal | Go to |
|---|---|---|
| New project | no matching folder | scaffold from `_templates/project/` (ask for the folder name, stack proposal), then `sdd-requirements` |
| Vague idea / new need | goals unclear | `sdd-requirements` |
| New feature / module | clear ask, project exists | `sdd-workflow` (spec first) |
| Change to approved behaviour | "client now wants", "instead" | `sdd-spec-change` |
| Bug / failing test / incident | broken, regression | `sdd-debug` |
| Review / refactor | "review", "clean up" | `sdd-review` |
| Deploy / CI / release | | `sdd-deploy` |
| Demo / UAT / status / handover | | `sdd-demo-uat` |
| Security / privacy question | | `sdd-security-privacy` |
| Pure question | no change wanted | answer; no files |

## 2. Locate the project
Folder named or implied by the request. Read `<project>/CLAUDE.md`, `CONSTITUTION.md`, `REQUIREMENTS.md`, the module's spec/tasks. If ambiguous, ask one short question.

## 3. State where we are (3 lines max)
Current phase (requirements, spec, tests, tasks, red, green, verify, ship), what exists, what is missing, and the next gate.

## 4. Do the next step only, then stop at the gate
Never skip ahead: no code before approved spec + test cases + tasks. Show the artifact, list open questions, ask for approval. Ask before push, install, delete, deploy.

## 5. Keep the trail
Update spec/test-cases/tasks/decision log in the same change; reference task and test IDs; follow `sdd-git` for branch, commit and PR.
