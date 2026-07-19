---
name: add-audio
category: audio
description: Add music and SFX to an existing game using configured generation or procedural synthesis.
license: MIT
---
# Add Audio

## Objective
Add music and SFX to an existing game using configured generation or procedural synthesis.

## Procedure
1. Map gameplay events and screens to required music/SFX cues.
2. Create an audio manager with lazy initialization and graceful failure.
3. Generate or synthesize cues; normalize perceived loudness and prevent unbounded overlap.
4. Wire events to audio without making audio own gameplay state.
5. Add mute/music/SFX volume controls and persist settings when appropriate.
6. Test first-interaction browser restrictions and silent fallback.

## Quality gate
Do not mark this skill complete until its produced artifact or code change is integrated into the current project and the relevant checks have been run. Never claim external tools, builds, tests, screenshots or deployments succeeded unless there is direct evidence from the current run.

## Handoff
Record outputs, file paths, unresolved risks and the next dependent skill in `PROJECT_STATE.md`.
