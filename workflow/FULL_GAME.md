# Full Game Workflow

This is the default long-form pipeline. The orchestrator owns state and delegates domain work conceptually to the specialist roles in `agents/`.

## Phase 0 — Intake and scope
Use: `project-stage-detect`, `brainstorm`, `scope-check`, `quick-design`.

Output: one-page product brief, target platform, engine choice, definition of done, explicit out-of-scope list.

Gate: the intended game can plausibly be completed within the current repository/tool constraints.

## Phase 1 — Design
Use: `map-systems`, `design-system`, `art-bible`, `ux-design`, `qa-plan`.

Output: core loop, system map, progression/content plan, art bible, UX flow, test strategy.

Gate: every required feature belongs to a named system and supports the core loop.

## Phase 2 — Architecture
Use: `create-architecture`, `architecture-decision`, `create-control-manifest`, `game-architecture`.

Output: module boundaries, event/data flows, state ownership, save/reset strategy, asset/audio loading strategy.

Gate: no ambiguous ownership of core state; restart can return to a clean state.

## Phase 3 — Scaffold
Use: `setup-engine`, `use-template`, `scaffold-game`.

Output: runnable project with build/test scripts and a minimal scene.

Gate: install/build/start succeed before gameplay work continues.

## Phase 4 — Core gameplay
Use: `create-epics`, `create-stories`, `dev-story`, `add-feature`, engine-specific skills.

Implement the complete loop first. Do not spend the whole run polishing an incomplete mechanic.

Gate: a player can start, play, reach success/failure and restart.

## Phase 5 — Content and progression
Add levels/waves/encounters, enemy or challenge variety, progression, balancing and save data when required.

Gate: content uses the same systems rather than duplicated one-off code.

## Phase 6 — Assets and art
Use: `art-bible`, `asset-spec`, `add-assets`, `game-assets`, `add-3d-assets`, `asset-audit`, `design-game`.

Gate: visible final gameplay does not rely on obvious placeholder geometry unless the selected art style intentionally uses it.

## Phase 7 — Audio
Use: `audio-bible`, `add-audio`, `game-audio`, `team-audio`.

Gate: music/SFX work, user can mute/control volume, and audio failure does not prevent gameplay.

## Phase 8 — Polish and UX
Use: `ux-review`, `team-polish`, `balance-check`, `accessibility-review`, `perf-profile`.

Gate: readable UI, feedback for key actions, clear onboarding and acceptable performance.

## Phase 9 — QA and autofix
Use: `smoke-check`, `regression-suite`, `game-qa`, `qa-game`, `visual-qa`, `playability-review`, `security-audit`.

Run checks, fix failures, rerun. Record evidence in `QA_REPORT.md`.

Gate: no known blocker/critical defect in the main path.

## Phase 10 — Release
Use: `release-checklist`, `launch-checklist`, `changelog`, `game-deploy` when deployment is requested.

Output: reproducible run instructions and `FINAL_REPORT.md`.
