#!/usr/bin/env bash
set -euo pipefail
file="${1:-${CLAUDE_TOOL_INPUT_FILE_PATH:-}}"
[[ "$file" == *"/assets/"* || "$file" == assets/* ]] || exit 0
base="$(basename "$file")"
if [[ "$base" =~ [[:space:]] ]]; then echo "Asset filename contains spaces: $file" >&2; exit 2; fi
