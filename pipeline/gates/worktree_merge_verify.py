#!/usr/bin/env python3
"""
Sequential Worktree Integration Verifier (`worktree_merge_verify.py`).

Solves the classic multi-agent failure ("each worktree passed its own tests,
but merged together it doesn't even compile"):
1. Creates a temporary integration branch from `--base` (never mutates `main`!).
2. Merges candidate branches sequentially (`--no-edit`).
3. Runs the full verification command + `floor_and_diff_guard.py` after EACH merge.
4. If any branch breaks integration or fails the floor guard, automatically resets
   back to the last green SHA, records the offending branch, and continues testing
   remaining branches so you wake up to the longest clean integration branch.
"""
import argparse
import datetime
import json
import subprocess
import sys
from pathlib import Path

GUARD_SCRIPT = Path(__file__).resolve().parent / "floor_and_diff_guard.py"


def run(cmd, cwd: Path):
    return subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True, encoding="utf-8", errors="replace")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Sequential integration verifier for parallel agent branches")
    ap.add_argument("--repo", default=".", help="Git repository path")
    ap.add_argument("--base", default="main", help="Base branch (default: main)")
    ap.add_argument("--verify-cmd", required=True, help="Full verification command, e.g. 'npm run check:task'")
    ap.add_argument("--integration-branch", default="", help="Name of integration branch to create/reset")
    ap.add_argument("branches", nargs="+", help="Ordered list of agent worktree branches to integrate")
    args = ap.parse_args(argv)

    repo = Path(args.repo).resolve()
    status = run(["git", "status", "--porcelain"], repo)
    if status.returncode != 0:
        print(f"ERROR: not a git repo: {repo}", file=sys.stderr)
        return 2
    if status.stdout.strip():
        print("ERROR: working tree is not clean. Run from a clean integration worktree or stash changes first.", file=sys.stderr)
        return 2

    orig_branch = run(["git", "rev-parse", "--abbrev-ref", "HEAD"], repo).stdout.strip()
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    int_branch = args.integration_branch or f"integration/verify-{stamp}"

    co = run(["git", "checkout", "-B", int_branch, args.base], repo)
    if co.returncode != 0:
        print(f"ERROR: failed to create {int_branch} from {args.base}: {co.stderr}", file=sys.stderr)
        return 2

    accepted, rejected = [], []
    try:
        for br in args.branches:
            prev_sha = run(["git", "rev-parse", "HEAD"], repo).stdout.strip()
            print(f"\n>>> Merging {br} onto {int_branch}...")
            m = run(["git", "merge", "--no-ff", "--no-edit", br], repo)
            if m.returncode != 0:
                run(["git", "merge", "--abort"], repo)
                run(["git", "reset", "--hard", prev_sha], repo)
                rejected.append({"branch": br, "stage": "git-merge-conflict", "detail": (m.stderr or m.stdout)[-400:]})
                print(f"[REJECTED: MERGE CONFLICT] {br} -> rolled back to {prev_sha[:8]}")
                continue

            v = subprocess.run(args.verify_cmd, shell=True, cwd=str(repo), capture_output=True, text=True)
            if v.returncode != 0:
                run(["git", "reset", "--hard", prev_sha], repo)
                rejected.append({"branch": br, "stage": "verify-cmd-failed", "detail": (v.stderr or v.stdout)[-600:]})
                print(f"[REJECTED: VERIFY FAILED] {br} -> rolled back to {prev_sha[:8]}")
                continue

            g = run([sys.executable, str(GUARD_SCRIPT), "--repo", str(repo), "--base", args.base], repo)
            if g.returncode != 0:
                run(["git", "reset", "--hard", prev_sha], repo)
                rejected.append({"branch": br, "stage": "floor-guard-failed", "detail": (g.stdout or g.stderr)[-600:]})
                print(f"[REJECTED: FLOOR GUARD] {br} -> rolled back to {prev_sha[:8]}")
                continue

            new_sha = run(["git", "rev-parse", "--short", "HEAD"], repo).stdout.strip()
            accepted.append({"branch": br, "sha": new_sha})
            print(f"[ACCEPTED] {br} @ {new_sha}")
    finally:
        pass

    summary = {
        "integration_branch": int_branch,
        "base": args.base,
        "previous_branch": orig_branch,
        "accepted": accepted,
        "rejected": rejected,
    }
    print("\n=== Integration Summary ===")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    print(f"\nClean integration branch '{int_branch}' is ready (never auto-merged into '{args.base}').")
    return 0 if not rejected else 1


if __name__ == "__main__":
    sys.exit(main())
