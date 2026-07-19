#!/usr/bin/env bash
set -euo pipefail
[[ -f PROJECT_STATE.md ]] && cp PROJECT_STATE.md PROJECT_STATE.pre-compact.md || true
