#!/usr/bin/env bash
set -euo pipefail
mkdir -p .studio
echo "$(date -Iseconds) STOP ${1:-agent}" >> .studio/agent-audit.log
