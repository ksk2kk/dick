#!/usr/bin/env bash
# Multi-file Regression Test Verifier (Red-Green-Revert Proof)
# Proves a regression test genuinely catches the bug:
#   1. With fix applied    -> test command MUST PASS
#   2. With fix reverted   -> test command MUST FAIL
#   3. With fix restored   -> test command MUST PASS
#
# Usage:
#   bash scripts/verify_regression.sh --base main --test "npm test -- tests/bug.test.ts" -- src/auth.ts src/session.ts
set -u

BASE="main"
TEST_CMD=""
FILES=()

while [ $# -gt 0 ]; do
  case "$1" in
    --base) BASE="$2"; shift 2 ;;
    --test) TEST_CMD="$2"; shift 2 ;;
    --) shift; FILES+=("$@"); break ;;
    *) FILES+=("$1"); shift ;;
  esac
done

if [ -z "$TEST_CMD" ] || [ "${#FILES[@]}" -eq 0 ]; then
  echo "Usage: $0 --base <ref> --test \"<test-cmd>\" -- <impl-file-1> [impl-file-2 ...]" >&2
  exit 2
fi

if [ -n "$(git status --porcelain)" ]; then
  echo "[REGRESSION-VERIFY] Working tree is dirty. Commit or stash before running Red-Green-Revert proof." >&2
  exit 2
fi

TMP_BACKUP="$(mktemp -d)" || exit 2
restore_all() {
  for f in "${FILES[@]}"; do
    if [ -f "$TMP_BACKUP/$f" ]; then
      mkdir -p "$(dirname "$f")"
      cp -- "$TMP_BACKUP/$f" "$f"
    fi
  done
}
cleanup() {
  restore_all
  rm -rf -- "$TMP_BACKUP"
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

for f in "${FILES[@]}"; do
  if [ ! -f "$f" ]; then
    echo "[REGRESSION-VERIFY] Implementation file not found: $f" >&2
    exit 2
  fi
  mkdir -p "$TMP_BACKUP/$(dirname "$f")"
  cp -- "$f" "$TMP_BACKUP/$f" || exit 2
done

export PYTHONDONTWRITEBYTECODE=1

purge_bytecode_for() {
  local target="$1"
  local dir base
  dir="$(dirname "$target")"
  base="$(basename "$target" .py)"
  if [ -d "$dir/__pycache__" ]; then
    rm -f "$dir/__pycache__/${base}."*".pyc" 2>/dev/null || true
  fi
}

echo "=== [1/3] Running regression test WITH fix ==="
if ! bash -c "$TEST_CMD"; then
  echo "[FAIL] Test failed even WITH the fix in place." >&2
  exit 1
fi

echo "=== [2/3] Reverting implementation file(s) to $BASE (keeping regression test) ==="
for f in "${FILES[@]}"; do
  if ! git show "$BASE:$f" >"$f"; then
    echo "[ERROR] Cannot read $BASE:$f (if file is newly created, revert at caller seam instead)." >&2
    exit 2
  fi
  purge_bytecode_for "$f"
done

if bash -c "$TEST_CMD"; then
  echo "[FAIL] Test STILL PASSED after reverting the fix! This regression test is tautological or testing mocks." >&2
  exit 1
fi

echo "=== [3/3] Restoring fix and re-running regression test ==="
restore_all
for f in "${FILES[@]}"; do
  purge_bytecode_for "$f"
done
if ! bash -c "$TEST_CMD"; then
  echo "[FAIL] Test failed after restoring fix." >&2
  exit 1
fi

echo "=== [PASS] Regression test proven: passes with fix, fails without fix, passes on restore. ==="
