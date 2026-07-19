#!/usr/bin/env bash
set -euo pipefail
cmd="${1:-${CLAUDE_TOOL_INPUT_COMMAND:-}}"
[[ "$cmd" == *"git push"* ]] || exit 0
branch="$(git branch --show-current 2>/dev/null || true)"
if [[ "$branch" == "main" || "$branch" == "master" ]]; then
  echo "Refusing direct push to protected branch: $branch" >&2
  exit 2
fi
