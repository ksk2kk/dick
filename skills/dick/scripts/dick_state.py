#!/usr/bin/env python3
"""
Portable 1-to-8 Stage State & Hard-Gate Machine for `/dick` (`dick_state.py`).
Zero hardcoded machine paths. Resolves `DICK_HOME` dynamically through symlinks
and prints both local cached paths and pinned GitHub URLs from `upstream.lock.json`.

Usage:
  python3 dick_state.py init <project_dir> --idea "<idea>" [--skip-ui]
  python3 dick_state.py status [project_dir]
  python3 dick_state.py advance <project_dir> --stage <1..8> [--note "<summary>"] [--allow-protected]
"""
import argparse
import datetime
import json
import subprocess
import sys
from pathlib import Path

DICK_HOME = Path(__file__).resolve().parents[3]
LOCK_FILE = DICK_HOME / "upstream.lock.json"
CURATED = DICK_HOME / "pipeline" / "curated-skills"
FLOOR_GUARD = DICK_HOME / "pipeline" / "gates" / "floor_and_diff_guard.py"
DICK_PIPE = DICK_HOME / "dick-pipe"


def build_skill_lookup() -> dict:
    if not LOCK_FILE.exists():
        return {}
    lock = json.loads(LOCK_FILE.read_text(encoding="utf-8"))
    out = {}
    for repo in lock.get("repositories", []):
        slug = repo["slug"]
        sha = repo["commit"]
        for sk in repo.get("skills", []):
            sub = sk["subpath"]
            gh_path = "SKILL.md" if sub == "." else f"{sub}/SKILL.md"
            out[sk["name"]] = {
                "local": CURATED / sk["name"] / "SKILL.md",
                "github": f"https://github.com/{slug}/blob/{sha}/{gh_path}",
                "repo": slug,
            }
    return out


STAGE_META = {
    1: {
        "title": "Idea Triage, Monetization & Product Form Decision",
        "skill_names": ["is-this-an-app", "validate", "pricing"],
        "required_files": [".dick/01-product-brief.md"],
    },
    2: {
        "title": "Design-Tree Grilling, Domain Modeling, Spec & Quality Constraints",
        "skill_names": ["grill-with-docs", "to-spec", "to-tickets", "openspec-propose", "constraint-driven-development", "real"],
        "required_files": ["AGENTS.md", "CONSTRAINTS.md"],
    },
    3: {
        "title": "Frontend Visual Direction, Real Assets & Hero Review",
        "skill_names": ["hallmark", "huashu-design", "impeccable", "frontend-design"],
        "required_files": ["docs/FRONTEND_BRIEF.md"],
        "ui_only": True,
    },
    4: {
        "title": "Minimal Coding, Public-Seam TDD & Parallel Worktree Build",
        "skill_names": ["ponytail", "implement", "tdd", "doubt-driven-development"],
        "required_files": [],
    },
    5: {
        "title": "Deterministic Anti-Slop Hard Gate (Floor Guard + Fresh Evidence)",
        "skill_names": ["verification-before-completion"],
        "required_files": [],
    },
    6: {
        "title": "Anti-AI-Slop UI Hardening & Real-Browser Dogfooding",
        "skill_names": ["impeccable", "ce-dogfood", "browser-testing-with-devtools", "webapp-testing"],
        "required_files": [".dick/06-dogfood-report.md"],
        "ui_only": True,
    },
    7: {
        "title": "Two-Axis Blind Review, Red/Blue Gate & Real-Card Go-Live Check",
        "skill_names": ["code-review", "real", "go-live", "secure"],
        "required_files": [".dick/07-ship-gate.md"],
    },
    8: {
        "title": "Monetization Loop: Positioning, CRO & First 10 Paying Customers",
        "skill_names": ["product-marketing", "first-customers", "copywriting", "cro", "ai-seo", "launch"],
        "required_files": [".agents/product-marketing.md", ".dick/08-money-playbook.md"],
    },
}


def now_iso() -> str:
    return datetime.datetime.now(datetime.timezone.utc).astimezone().isoformat(timespec="seconds")


def state_file(project: Path) -> Path:
    return project / ".dick" / "state.json"


def load_state(project: Path) -> dict:
    sf = state_file(project)
    if not sf.exists():
        print(f"[DICK-STATE] No .dick/state.json found in {project}. Run `init` first.", file=sys.stderr)
        sys.exit(2)
    return json.loads(sf.read_text(encoding="utf-8"))


def save_state(project: Path, data: dict):
    sf = state_file(project)
    sf.parent.mkdir(parents=True, exist_ok=True)
    data["updated_at"] = now_iso()
    sf.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def print_active_guidance(state: dict):
    cur = state["current_stage"]
    lookup = build_skill_lookup()
    print(f"\n=== /dick Pipeline Status: {state['idea']} ===")
    print(f"    Pipeline CLI : {DICK_PIPE}")
    for n in range(1, 9):
        st = state["stages"][str(n)]["status"]
        icon = "[DONE]" if st == "done" else ("[SKIP]" if st == "skipped" else ("[NEXT]" if n == cur else "[WAIT]"))
        print(f"  {icon:6s} Stage {n}: {STAGE_META[n]['title']}")

    if cur <= 8:
        meta = STAGE_META[cur]
        print(f"\n>>> Active Stage {cur}: {meta['title']}")
        print("    Load ONLY these anchored sub-skills on demand (do NOT pre-load future stages):")
        for name in meta["skill_names"]:
            info = lookup.get(name)
            if not info:
                continue
            loc = str(info["local"]) if info["local"].exists() else f"[Not cached locally yet; run `{DICK_PIPE} sync`]"
            print(f"      - {name} ({info['repo']})")
            print(f"        Local : {loc}")
            print(f"        GitHub: {info['github']}")
        if meta["required_files"]:
            print(f"    Required stage deliverables: {', '.join(meta['required_files'])}")
    else:
        print("\n[COMPLETE] All Stages 1->8 passed! Proceed with customer acquisition & weekly `real audit` runs.")


def cmd_init(args) -> int:
    project = Path(args.project).resolve()
    project.mkdir(parents=True, exist_ok=True)
    (project / ".dick" / "tickets").mkdir(parents=True, exist_ok=True)

    sf = state_file(project)
    if sf.exists() and not args.force:
        state = load_state(project)
        print(f"[DICK-STATE] Existing pipeline found in {project} (pass --force to reset).")
        print_active_guidance(state)
        return 0

    stages = {}
    for n in range(1, 9):
        is_skipped = bool(args.skip_ui and STAGE_META[n].get("ui_only"))
        stages[str(n)] = {
            "status": "skipped" if is_skipped else ("in_progress" if n == 1 else "pending"),
            "note": "Skipped (--skip-ui)" if is_skipped else "",
            "completed_at": now_iso() if is_skipped else "",
        }

    state = {
        "idea": args.idea,
        "project_dir": str(project),
        "skip_ui": bool(args.skip_ui),
        "current_stage": 1,
        "created_at": now_iso(),
        "updated_at": now_iso(),
        "stages": stages,
    }
    save_state(project, state)
    print(f"[DICK-STATE] Initialized /dick 1-8 pipeline in {project}")
    print_active_guidance(state)
    return 0


def cmd_status(args) -> int:
    project = Path(args.project).resolve()
    state = load_state(project)
    print_active_guidance(state)
    return 0


def verify_stage_gate(project: Path, stage: int, allow_protected: bool, base_ref: str):
    meta = STAGE_META[stage]
    missing = [rel for rel in meta["required_files"] if not (project / rel).exists()]
    if missing:
        return False, f"Missing required deliverable file(s): {', '.join(missing)}"

    if stage == 2:
        has_spec = (project / "docs" / "SPEC.md").exists() or (project / "SPEC.md").exists() or (project / "openspec").exists()
        if not has_spec:
            return False, "Stage 2 requires `docs/SPEC.md` (or `SPEC.md` / `openspec/`) locking architecture & test seams."

    if stage == 4:
        devnote_dir = project / "DevNote"
        daily_logs = sorted(devnote_dir.glob("[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]*.md")) if devnote_dir.is_dir() else []
        if not daily_logs:
            today = datetime.date.today().isoformat()
            return False, f"Stage 4 requires logging completed development work chronologically in `DevNote/{today}.md`."

    if stage == 5:
        if not (project / ".git").exists():
            return False, "Stage 5 requires an initialized git repository to run deterministic diff checks."
        cmd = [sys.executable, str(FLOOR_GUARD), "--repo", str(project), "--base", base_ref, "--require-devnote"]
        if allow_protected:
            cmd.append("--allow-protected")
        proc = subprocess.run(cmd, capture_output=True, text=True)
        if proc.returncode != 0:
            return False, f"Stage 5 Floor & Anti-Slop Guard FAILED (exit {proc.returncode}):\n{(proc.stdout or proc.stderr).strip()}"

    if stage == 7:
        gate_doc = (project / ".dick" / "07-ship-gate.md").read_text(encoding="utf-8", errors="replace")
        if "VERDICT: GO" not in gate_doc.upper():
            return False, "Stage 7 `.dick/07-ship-gate.md` must contain an explicit `VERDICT: GO` after Red/Blue + Go-Live checks."

    return True, "OK"


def cmd_advance(args) -> int:
    project = Path(args.project).resolve()
    state = load_state(project)
    st_num = args.stage

    if st_num < 1 or st_num > 8:
        print("ERROR: --stage must be between 1 and 8.", file=sys.stderr)
        return 2

    ok, reason = verify_stage_gate(project, st_num, args.allow_protected, args.base)
    if not ok:
        print(f"[GATE BLOCKED · Stage {st_num}] {reason}", file=sys.stderr)
        return 1

    state["stages"][str(st_num)]["status"] = "done"
    state["stages"][str(st_num)]["note"] = args.note or "Verified & passed gate"
    state["stages"][str(st_num)]["completed_at"] = now_iso()

    nxt = st_num + 1
    while nxt <= 8 and state["stages"][str(nxt)]["status"] == "skipped":
        nxt += 1
    state["current_stage"] = nxt
    if nxt <= 8 and state["stages"][str(nxt)]["status"] == "pending":
        state["stages"][str(nxt)]["status"] = "in_progress"

    save_state(project, state)
    print(f"[GATE PASSED] Stage {st_num} marked DONE.")
    print_active_guidance(state)
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="/dick 1-to-8 Deterministic Pipeline State Machine")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init", help="Initialize .dick/state.json for a project")
    p_init.add_argument("project", help="Project root directory")
    p_init.add_argument("--idea", required=True, help="One-line raw idea or goal")
    p_init.add_argument("--skip-ui", action="store_true", help="Skip frontend UI stages (3 & 6) for pure CLI/API projects")
    p_init.add_argument("--force", action="store_true", help="Overwrite existing .dick/state.json")

    p_st = sub.add_parser("status", help="Show current stage and referenced skills to load")
    p_st.add_argument("project", nargs="?", default=".", help="Project root directory")

    p_adv = sub.add_parser("advance", help="Verify stage gate and advance to next stage")
    p_adv.add_argument("project", help="Project root directory")
    p_adv.add_argument("--stage", type=int, required=True, help="Stage number completed (1..8)")
    p_adv.add_argument("--note", default="", help="Verification evidence summary")
    p_adv.add_argument("--base", default="main", help="Git base branch for Stage 5 diff guard")
    p_adv.add_argument("--allow-protected", action="store_true", help="Allow human-confirmed edits to protected gate files")

    args = ap.parse_args(argv)
    return {"init": cmd_init, "status": cmd_status, "advance": cmd_advance}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
