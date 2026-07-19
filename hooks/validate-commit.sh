#!/usr/bin/env bash
set -euo pipefail
cmd="${1:-${CLAUDE_TOOL_INPUT_COMMAND:-}}"
[[ "$cmd" == *"git commit"* ]] || exit 0
python tools/validate_bundle.py >/dev/null || { echo "Bundle validation failed" >&2; exit 2; }
exit 0
