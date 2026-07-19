---
name: make-game
category: implementation
description: Run the persistent multi-session full-game workflow with state, milestones and ADRs.
license: MIT
---
# Make Game

## Objective
Run the persistent multi-session full-game workflow with state, milestones and ADRs.

## Procedure
1. Create PROJECT_STATE.md and persist decisions after each phase.
2. Design the system map and definition of done before implementation.
3. Create architecture and ADRs for irreversible choices.
4. Implement by vertical slices that remain runnable.
5. Run phase gates after scaffold, core loop, content, assets/audio and release.
6. Resume from state rather than re-planning from scratch in later sessions.

## Quality gate
Do not mark this skill complete until its produced artifact or code change is integrated into the current project and the relevant checks have been run. Never claim external tools, builds, tests, screenshots or deployments succeeded unless there is direct evidence from the current run.

## Handoff
Record outputs, file paths, unresolved risks and the next dependent skill in `PROJECT_STATE.md`.
