#!/usr/bin/env bash
set -euo pipefail
mkdir -p .studio/session-log
stamp="$(date +%Y%m%d-%H%M%S)"
[[ -f PROJECT_STATE.md ]] && cp PROJECT_STATE.md ".studio/session-log/$stamp.md" || true
