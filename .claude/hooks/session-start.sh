#!/usr/bin/env bash
set -euo pipefail
printf 'Branch: %s\n' "$(git branch --show-current 2>/dev/null || echo n/a)"
[[ -f PROJECT_STATE.md ]] && sed -n '1,40p' PROJECT_STATE.md || true
