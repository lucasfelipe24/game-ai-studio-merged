---
name: asset-spec
category: art-assets
description: Turn the art bible and gameplay needs into production-ready asset specifications and generation prompts.
license: MIT
---
# Asset Spec

## Objective
Turn the art bible and gameplay needs into production-ready asset specifications and generation prompts.

## Procedure
1. Inventory every asset required by actual gameplay and UI.
2. For each asset define purpose, dimensions/scale, views/animation states, transparency, format and naming.
3. Generate a provider-neutral prompt using the art-bible prefix plus asset-specific subject/action/composition.
4. Define fallback generation recipe if the external tool is unavailable.
5. Add each planned/generated asset to assets/manifest.json.

## Quality gate
Do not mark this skill complete until its produced artifact or code change is integrated into the current project and the relevant checks have been run. Never claim external tools, builds, tests, screenshots or deployments succeeded unless there is direct evidence from the current run.

## Handoff
Record outputs, file paths, unresolved risks and the next dependent skill in `PROJECT_STATE.md`.
