#!/usr/bin/env bash
set -euo pipefail
[[ -f PROJECT_STATE.md ]] || echo "Missing PROJECT_STATE.md — start with workflow/FULL_GAME.md"
[[ -f GAME_SPEC.md ]] || echo "Missing GAME_SPEC.md"
