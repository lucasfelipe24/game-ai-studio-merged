---
name: playability-review
category: qa
description: Judge whether the game has a closed loop, understandable goals, meaningful decisions and a viable session.
license: MIT
---
# Playability Review

## Objective
Judge whether the game has a closed loop, understandable goals, meaningful decisions and a viable session.

## Procedure
1. Can a new player identify what to do within 30 seconds?
2. Does input create immediate visible/audible feedback?
3. Does the loop produce decisions or skill expression rather than only waiting?
4. Can the player reach a meaningful success/failure/end state?
5. Is restart quick and state-clean?
6. Are difficulty spikes and dead time obvious from a real play path?
7. Score loop closure, clarity, agency, feedback, pacing and replay signal from 0–2 each.

## Quality gate
Do not mark this skill complete until its produced artifact or code change is integrated into the current project and the relevant checks have been run. Never claim external tools, builds, tests, screenshots or deployments succeeded unless there is direct evidence from the current run.

## Handoff
Record outputs, file paths, unresolved risks and the next dependent skill in `PROJECT_STATE.md`.
