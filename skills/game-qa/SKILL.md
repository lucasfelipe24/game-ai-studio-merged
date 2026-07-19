---
name: game-qa
category: qa
description: Run build, runtime, gameplay, architecture, visual and accessibility checks with an autofix loop.
license: MIT
---
# Game Qa

## Objective
Run build, runtime, gameplay, architecture, visual and accessibility checks with an autofix loop.

## Procedure
1. Run build/install and capture exact failure output.
2. Start the game and check runtime/console failures.
3. Exercise representative player actions through the main loop.
4. Verify objective/progression, terminal state and restart/reset.
5. Check architecture rules and asset/audio load failures.
6. Capture representative visuals when tooling allows.
7. For each failure, record hypothesis and evidence; fix and rerun. Change hypothesis after three failed attempts.

## Quality gate
Do not mark this skill complete until its produced artifact or code change is integrated into the current project and the relevant checks have been run. Never claim external tools, builds, tests, screenshots or deployments succeeded unless there is direct evidence from the current run.

## Handoff
Record outputs, file paths, unresolved risks and the next dependent skill in `PROJECT_STATE.md`.
