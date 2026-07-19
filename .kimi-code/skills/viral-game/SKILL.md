---
name: viral-game
category: implementation
description: Run a fast one-session end-to-end pipeline from short concept to complete shareable browser game.
license: MIT
---
# Viral Game

## Objective
Run a fast one-session end-to-end pipeline from short concept to complete shareable browser game.

## Procedure
1. Normalize the concept into one sentence, one core verb and one 3–8 minute session loop.
2. Choose Phaser for 2D or Three.js for 3D unless the spec requires another engine.
3. Scaffold and prove the game boots before expanding scope.
4. Implement the complete loop, including terminal state and restart.
5. Run an asset pass, polish pass and audio pass.
6. Add persistent smoke/regression tests.
7. Run QA/autofix up to three full cycles, then produce final reports.

## Quality gate
Do not mark this skill complete until its produced artifact or code change is integrated into the current project and the relevant checks have been run. Never claim external tools, builds, tests, screenshots or deployments succeeded unless there is direct evidence from the current run.

## Handoff
Record outputs, file paths, unresolved risks and the next dependent skill in `PROJECT_STATE.md`.
