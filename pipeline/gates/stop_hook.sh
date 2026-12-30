#!/usr/bin/env bash
# Universal Anti-Slop Stop Hook (Claude Code + Agent Plugins dual-protocol)
# Supports Node (npm/pnpm/bun/yarn), Rust (Cargo), Python (pytest/ruff/mypy), Go, plus floor_and_diff_guard.py.
#
# Protocols (--protocol or STOP_HOOK_PROTOCOL):
#   claude-code   (default): exit 2 + stderr on failure so Claude keeps working; honors stop_hook_active circuit breaker.
#   agent-plugins          : stdout {"decision":"continue","reason":"..."} + exit 0 on failure.
set -u

PROTOCOL="${STOP_HOOK_PROTOCOL:-claude-code}"
BASE="${VERIFY_BASE:-main}"
while [ $# -gt 0 ]; do
  case "$1" in
    --protocol) PROTOCOL="$2"; shift 2 ;;
    --base) BASE="$2"; shift 2 ;;
    *) shift ;;
  esac
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
GUARD_PY="$SCRIPT_DIR/floor_and_diff_guard.py"
if [ ! -f "$GUARD_PY" ] && [ -f "scripts/floor_and_diff_guard.py" ]; then
  GUARD_PY="scripts/floor_and_diff_guard.py"
fi

emit_block() {
  local msg="$1"
  if [ "$PROTOCOL" = "agent-plugins" ]; then
    python3 -c 'import json,sys; print(json.dumps({"decision":"continue","reason":sys.argv[1]}, ensure_ascii=False))' "$msg"
    exit 0
  else
    printf '%s\n' "$msg" >&2
    exit 2
  fi
}

ROOT="$(git rev-parse --show-toplevel 2>/dev/null)" || emit_block "Stop hook: current directory is not a git repository."
cd "$ROOT" || exit 2

INPUT=""
if [ ! -t 0 ]; then
  INPUT="$(cat)"
fi

ACTIVE="false"
if [ -n "$INPUT" ]; then
  ACTIVE="$(printf '%s' "$INPUT" | python3 -c 'import json,sys
try:
    d = json.load(sys.stdin)
    print("true" if isinstance(d, dict) and d.get("stop_hook_active") else "false")
except Exception:
    print("false")
' 2>/dev/null)" || ACTIVE="false"
fi

LOG="$(mktemp)" || exit 2
trap 'rm -f "$LOG"' EXIT

FAIL=0
run_step() {
  local label="$1"
  shift
  echo ">>> [$label] $*" >>"$LOG"
  if ! "$@" >>"$LOG" 2>&1; then
    echo "=== FAILED: $label ===" >>"$LOG"
    FAIL=1
  fi
}

# Auto-detect project verification commands
if [ -f "package.json" ]; then
  PM="npm"
  [ -f "pnpm-lock.yaml" ] && command -v pnpm >/dev/null 2>&1 && PM="pnpm"
  [ -f "bun.lock" ] || [ -f "bun.lockb" ] && command -v bun >/dev/null 2>&1 && PM="bun"
  [ -f "yarn.lock" ] && command -v yarn >/dev/null 2>&1 && PM="yarn"

  has_script() {
    python3 -c 'import json,sys; s=json.load(open("package.json")).get("scripts",{}); sys.exit(0 if sys.argv[1] in s else 1)' "$1" 2>/dev/null
  }
  if has_script "check:task"; then
    run_step "check:task" "$PM" run check:task </dev/null
  else
    has_script "typecheck" && run_step "typecheck" "$PM" run typecheck </dev/null
    has_script "lint" && run_step "lint" "$PM" run lint </dev/null
    has_script "test" && run_step "test" "$PM" test </dev/null
  fi
fi

if [ -f "Cargo.toml" ] && command -v cargo >/dev/null 2>&1; then
  run_step "cargo check" cargo check --all-targets </dev/null
  run_step "cargo test" cargo test </dev/null
fi

if [ -f "go.mod" ] && command -v go >/dev/null 2>&1; then
  run_step "go vet" go vet ./... </dev/null
  run_step "go test" go test ./... </dev/null
fi

if [ -f "pyproject.toml" ]; then
  command -v ruff >/dev/null 2>&1 && run_step "ruff" ruff check . </dev/null
  if command -v pytest >/dev/null 2>&1 && { [ -d "tests" ] || [ -d "test" ]; }; then
    run_step "pytest" pytest </dev/null
  fi
fi

if [ -f "$GUARD_PY" ]; then
  run_step "floor_and_diff_guard" python3 "$GUARD_PY" --repo "$ROOT" --base "$BASE" </dev/null
fi

if [ "$FAIL" -eq 0 ]; then
  exit 0
fi

# Circuit breaker: prevent infinite overnight loops if already intercepted once
if [ "$ACTIVE" = "true" ]; then
  if [ "$PROTOCOL" = "agent-plugins" ]; then
    python3 -c 'import json; print(json.dumps({"decision":"approve","systemMessage":"Verification still failing after one retry; circuit breaker tripped to avoid infinite loop. Human review required; CI merge gates remain enforced."}))'
  else
    python3 -c 'import json; print(json.dumps({"systemMessage":"Verification still failing after one retry; circuit breaker tripped to avoid infinite loop. Human review required; CI merge gates remain enforced."}))'
  fi
  exit 0
fi

SUMMARY="$(printf 'Verification failed. Do NOT claim completion! Fix the root cause without deleting tests, adding ignore suppressions, or weakening lint/CI configs:\n'; tail -n 80 "$LOG")"
emit_block "$SUMMARY"
