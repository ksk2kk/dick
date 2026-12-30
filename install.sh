#!/usr/bin/env bash
# One-shot Open-Source Installer for `/dick` 1-to-8 Idea-to-Money Pipeline
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec python3 "$ROOT_DIR/pipeline/cli.py" setup "$@"
