# Game AI Studio Merged

A portable AI game-development bundle that combines two complementary approaches:

- **PlayableIntelligence/game-creator**: fast end-to-end game generation, browser-game architecture, asset/audio passes, automated QA and shipping.
- **Donchitos/Claude-Code-Game-Studios**: studio hierarchy, specialized agents, design/production workflows, quality gates and release discipline.

This repository is an **integrated, model-agnostic core bundle** intended for running the same game-development workflow against different LLMs or coding-agent harnesses. It is not a byte-for-byte mirror of the two upstream repositories: bulky demo games and binary example assets are intentionally excluded because they do not participate in prompt/model benchmarking.

## What is included

- 50+ specialized agent role definitions.
- 100+ skills covering concept, architecture, implementation, art, 2D/3D assets, audio, QA, polish, release and team orchestration.
- A one-shot `/full-game` pipeline and a faster `/rapid-game` pipeline.
- A persistent project state format so long-running builds survive context resets.
- A media-tool adapter that can call any image, audio or 3D generation CLI you configure.
- Phaser 3 and Three.js starter templates.
- Static QA and bundle validation tools.
- A command-based benchmark harness so the exact same bundle can be tested across different models.
- A Claude Code adapter under `.claude/`; other agents can use the root `AGENTS.md` and canonical `skills/` directory directly.

## Fastest way to test a model

1. Copy this repository for each model run.
2. Put your game brief in `GAME_SPEC.md` or edit `benchmark/specs/complete-action-rpg.md`.
3. Give the model the contents of `MASTER_PROMPT.md` as the initial instruction.
4. Let the model build inside `workspace/game/`.
5. Evaluate with `python tools/evaluate_project.py workspace/game`.

The important benchmark rule is: **same repository snapshot, same GAME_SPEC, same tools, same time/turn budget; only the model changes**.

## One-command project scaffold

```bash
python tools/new_game.py my-game --engine phaser
# or
python tools/new_game.py my-game --engine threejs
```

Then point your coding agent at the created directory and tell it:

```text
Read MASTER_PROMPT.md, GAME_SPEC.md, workflow/FULL_GAME.md and all referenced skills. Build the complete game autonomously and do not stop at a prototype.
```

## Benchmark harness

`benchmark/run_benchmark.py` is intentionally provider-neutral. Configure any coding-agent CLI in `benchmark/models.example.json`:

```json
{
  "models": [
    {
      "name": "my-model",
      "command": ["my-agent", "--model", "MODEL_ID", "--prompt-file", "{prompt}", "--cwd", "{workdir}"]
    }
  ]
}
```

Then run:

```bash
python benchmark/run_benchmark.py \
  --config benchmark/models.json \
  --spec benchmark/specs/complete-action-rpg.md \
  --runs-dir benchmark/runs
```

The runner creates an isolated work directory per model, records duration/exit code and runs the local evaluator afterward.

## Media generation

The bundle does not hard-code a vendor. Configure `config/media-tools.json` with commands for any image/audio/3D generator you want. Commands receive placeholders such as `{prompt_file}`, `{output}`, `{width}` and `{height}`.

When no external generator is configured, the workflow requires procedural fallbacks:

- 2D: generated SVG/canvas/pixel-art assets.
- 3D: primitive/procedural geometry and materials.
- Audio: Web Audio synthesis or engine-native procedural audio.

This prevents a model from declaring the game finished just because an API key is absent.

## Core folders

```text
agents/                  canonical agent role definitions
skills/                  canonical model-agnostic skills
workflow/                end-to-end orchestration
rules/                   coding and content quality rules
templates/               project starters and document templates
tools/                   scaffold, media adapter, validation and evaluation
benchmark/               cross-model benchmark runner and specs
.claude/                 generated Claude Code adapter
workspace/               default output area, ignored by git
```

## Upstream attribution

See `UPSTREAMS.json` and `THIRD_PARTY_NOTICES.md` for exact upstream repository snapshots used as references for this integration.
