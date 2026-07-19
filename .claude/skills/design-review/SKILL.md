---
name: design-review
category: design
description: Challenge a design against player goals, exploitability, clarity, pacing and implementation cost.
license: MIT
---
# Design Review

## Objective
Challenge a design against player goals, exploitability, clarity, pacing and implementation cost.

## Procedure
1. Read the current project state and the artifacts this skill depends on.
2. Inspect the actual implementation/files before proposing changes.
3. Define the concrete output and acceptance checks for this run.
4. Execute the work in the smallest coherent set of changes.
5. Run the relevant quality checks and record evidence.
6. Update PROJECT_STATE.md with completed work, decisions, risks and next actions.

## Quality gate
Do not mark this skill complete until its produced artifact or code change is integrated into the current project and the relevant checks have been run. Never claim external tools, builds, tests, screenshots or deployments succeeded unless there is direct evidence from the current run.

## Handoff
Record outputs, file paths, unresolved risks and the next dependent skill in `PROJECT_STATE.md`.
