#!/usr/bin/env bash
set -euo pipefail
file="${1:-${CLAUDE_TOOL_INPUT_FILE_PATH:-}}"
[[ "$file" == *"skills/"* ]] || exit 0
python tools/validate_bundle.py
