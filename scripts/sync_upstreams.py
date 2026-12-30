#!/usr/bin/env python3
"""
Reproducible GitHub Upstream Synchronizer (`scripts/sync_upstreams.py`).
Reads `upstream.lock.json` and fetches/verifies anchored upstream MIT & Apache-2.0
GitHub repositories at their pinned commit SHAs (or `--latest` HEAD).

Usage:
  python3 scripts/sync_upstreams.py                 # sync 13 pipeline-core repos at pinned commit SHAs
  python3 scripts/sync_upstreams.py --all           # also sync 10 optional ecosystem repos
  python3 scripts/sync_upstreams.py --latest        # pull latest default branch HEAD instead of pinned SHA
"""
import argparse
import concurrent.futures
import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOCK_FILE = ROOT / "upstream.lock.json"
REPOS_DIR = ROOT / "repos"


def run_git(args: list, cwd: Path = None, timeout: int = 600):
    cmd = ["git"] + (["-C", str(cwd)] if cwd else []) + args
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)


def sync_repo(entry: dict, use_latest: bool) -> dict:
    slug = entry["slug"]
    category = entry["category"]
    pinned_sha = entry["commit"]
    git_url = entry["git_url"]
    dest = REPOS_DIR / category / slug.replace("/", "__")
    dest.parent.mkdir(parents=True, exist_ok=True)
    t0 = time.time()

    if (dest / ".git").exists():
        cur_sha = run_git(["rev-parse", "HEAD"], cwd=dest).stdout.strip()
        if not use_latest and cur_sha == pinned_sha:
            return {
                "slug": slug,
                "result": "VERIFIED_PINNED",
                "sha": cur_sha[:12],
                "sec": round(time.time() - t0, 2),
                "error": "",
            }
        if use_latest:
            p = run_git(["pull", "--ff-only"], cwd=dest)
            ok = p.returncode == 0
            err = (p.stderr or p.stdout).strip()[-240:] if not ok else ""
        else:
            f = run_git(["fetch", "--depth", "1", "origin", pinned_sha], cwd=dest)
            c = run_git(["checkout", "--detach", pinned_sha], cwd=dest) if f.returncode == 0 else f
            ok = c.returncode == 0
            err = (c.stderr or c.stdout).strip()[-240:] if not ok else ""
    else:
        if use_latest:
            p = run_git(["clone", "--depth", "1", "--filter=blob:none", "--single-branch", git_url, str(dest)])
            ok = p.returncode == 0
            err = (p.stderr or p.stdout).strip()[-240:] if not ok else ""
        else:
            dest.mkdir(parents=True, exist_ok=True)
            run_git(["init", "-q"], cwd=dest)
            run_git(["remote", "add", "origin", git_url], cwd=dest)
            f = run_git(["fetch", "--depth", "1", "--filter=blob:none", "origin", pinned_sha], cwd=dest)
            if f.returncode == 0:
                c = run_git(["checkout", "-q", "--detach", "FETCH_HEAD"], cwd=dest)
                ok = c.returncode == 0
                err = (c.stderr or c.stdout).strip()[-240:] if not ok else ""
            else:
                # Fallback if server disallows direct SHA fetch
                p = run_git(["fetch", "--depth", "50", "--filter=blob:none", "origin"], cwd=dest)
                c = run_git(["checkout", "-q", "--detach", pinned_sha], cwd=dest) if p.returncode == 0 else p
                ok = c.returncode == 0
                err = (c.stderr or c.stdout).strip()[-240:] if not ok else ""

    final_sha = run_git(["rev-parse", "HEAD"], cwd=dest).stdout.strip()[:12] if (dest / ".git").exists() else ""
    return {
        "slug": slug,
        "result": "OK" if ok else "FAILED",
        "sha": final_sha,
        "sec": round(time.time() - t0, 2),
        "error": err,
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Sync GitHub-anchored upstream repositories from upstream.lock.json")
    ap.add_argument("--all", action="store_true", help="Sync optional ecosystem tools in addition to pipeline-core")
    ap.add_argument("--latest", action="store_true", help="Track latest upstream HEAD instead of pinned commit SHA")
    ap.add_argument("--workers", type=int, default=6, help="Parallel git workers")
    args = ap.parse_args(argv)

    lock = json.loads(LOCK_FILE.read_text(encoding="utf-8"))
    targets = [
        r for r in lock["repositories"]
        if args.all or r.get("role") == "pipeline-core"
    ]

    print(f"Syncing {len(targets)} GitHub-anchored repositories ({'latest HEAD' if args.latest else 'pinned commit SHAs'})...")
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(sync_repo, item, args.latest): item["slug"] for item in targets}
        for fut in concurrent.futures.as_completed(futs):
            res = fut.result()
            results.append(res)
            print(f"  [{res['result']:15s}] {res['slug']:40s} @ {res['sha']:12s} ({res['sec']:5.2f}s) {res['error']}")
            sys.stdout.flush()

    failed = [r for r in results if r["result"] == "FAILED"]
    print(f"\nCompleted: {len(results) - len(failed)}/{len(results)} ready.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
