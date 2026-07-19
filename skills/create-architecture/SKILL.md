---
name: create-architecture
category: architecture
description: Create the game architecture, module boundaries, state ownership, event/data flows and lifecycle.
license: MIT
---
# Create Architecture

## Objective
Create the game architecture, module boundaries, state ownership, event/data flows and lifecycle.

## Procedure
1. List authoritative state and assign exactly one owner for each domain.
2. Define modules/scenes/systems and allowed dependency directions.
3. Define event/data contracts for cross-system communication.
4. Define lifecycle: boot, start, pause, death/end, restart, teardown.
5. Define asset/audio loading and cleanup strategy.
6. Record risky alternatives as ADRs rather than burying them in code.

## Quality gate
Do not mark this skill complete until its produced artifact or code change is integrated into the current project and the relevant checks have been run. Never claim external tools, builds, tests, screenshots or deployments succeeded unless there is direct evidence from the current run.

## Handoff
Record outputs, file paths, unresolved risks and the next dependent skill in `PROJECT_STATE.md`.
