#!/usr/bin/env bash
set -euo pipefail
mkdir -p .studio
echo "$(date -Iseconds) START ${1:-agent}" >> .studio/agent-audit.log
