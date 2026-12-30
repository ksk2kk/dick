#!/usr/bin/env python3
"""
Unified `/dick` 1-to-8 Open-Source Pipeline CLI (`pipeline/cli.py` / `./dick-pipe`).
Zero hardcoded machine paths. Driven entirely by `upstream.lock.json`.

Commands:
  setup [--all] [--latest]         One-shot open-source install: sync pinned GitHub upstreams,
                                   build local reference pool, and register `/dick` globally
  sync [--all] [--latest]          Sync pinned GitHub upstream repositories from upstream.lock.json
  build-bundle                     Build conflict-free sub-skills reference symlinks in pipeline/curated-skills/
  status                           Check /dick registration, pinned upstreams, sub-skills pool, and gates
  stages [--stage 1..8]            Print the 1-to-8 Idea-to-Money pipeline & anchored GitHub links
  bootstrap <target-dir> [--lang en|zh-CN] [--force] [--with-claude-hook]
                                   Inject AGENTS.md, CLAUDE.md, CONSTRAINTS.md, .worktreeinclude,
                                   FRONTEND_BRIEF.md, WORKTREE_TASK.md, and deterministic gate scripts
  gate <target-dir> [--base main]  Run deterministic Floor/Diff Guard + Real Audit Scan on target repo
  install-dick [--apply]           Symlink ONLY the single `/dick` super-skill into global agent skill dirs
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOCK_FILE = ROOT / "upstream.lock.json"
REPOS_DIR = ROOT / "repos"
PIPELINE_DIR = ROOT / "pipeline"
GATES_DIR = PIPELINE_DIR / "gates"
TEMPLATES_DIR = PIPELINE_DIR / "templates"
CURATED_DIR = PIPELINE_DIR / "curated-skills"
DICK_SKILL_DIR = ROOT / "skills" / "dick"
SYNC_SCRIPT = ROOT / "scripts" / "sync_upstreams.py"


def load_lock() -> dict:
    return json.loads(LOCK_FILE.read_text(encoding="utf-8"))


def iter_curated_skills(lock: dict):
    for repo in lock["repositories"]:
        slug = repo["slug"]
        cat = repo["category"]
        sha = repo["commit"]
        for sk in repo.get("skills", []):
            sub = sk["subpath"]
            rel_local = Path("repos") / cat / slug.replace("/", "__") / ("" if sub == "." else sub)
            gh_path = "SKILL.md" if sub == "." else f"{sub}/SKILL.md"
            gh_blob = f"https://github.com/{slug}/blob/{sha}/{gh_path}"
            yield {
                "name": sk["name"],
                "repo": slug,
                "repo_url": repo["url"],
                "license": repo["license"],
                "commit": sha,
                "stages": sk["stages"],
                "local_rel": str(rel_local),
                "github_skill_url": gh_blob,
            }


STAGES = [
    {
        "stage": 1,
        "name": "Idea Triage, Monetization & Product Form Decision",
        "anchors": [
            "whawkinsiv/solo-founder-skills (`is-this-an-app`, `validate`, `pricing`)",
        ],
        "flow": "Score raw idea on 14-dimension form matrix -> ask <=4 focused questions (each with a recommended default: buyer, product form, first-dollar payment channel, $0 vanity features to cut) -> write .dick/01-product-brief.md.",
        "gate": "[Checkpoint #1] User confirms product form & monetization; .dick/01-product-brief.md written (0 code edits).",
    },
    {
        "stage": 2,
        "name": "Design-Tree Grilling, Domain Modeling, Spec & Quality Constraints",
        "anchors": [
            "mattpocock/skills (`grill-with-docs`, `to-spec`, `to-tickets`)",
            "Fission-AI/OpenSpec (`openspec-propose`, brownfield alternative)",
            "addyosmani/agent-skills (`constraint-driven-development`)",
            "ksk2kk/real (`rules.md`)",
        ],
        "flow": "Interview open frontier architecture decisions -> write GLOSSARY.md & ADRs -> write docs/SPEC.md locking public test Seams & tracer-bullet tickets -> bootstrap CONSTRAINTS.md, AGENTS.md, and 4 deterministic gates.",
        "gate": "[Checkpoint #2] User approves architecture, public Seams & slice tickets; AGENTS.md + CONSTRAINTS.md + docs/SPEC.md on disk.",
    },
    {
        "stage": 3,
        "name": "Frontend Visual Direction, Real Material Inventory & Hero Review (skipped on --skip-ui)",
        "anchors": [
            "Nutlope/hallmark (greenfield landing/marketing sites)",
            "alchaincyf/huashu-design (3-direction visual comps & multi-media)",
            "pbakaus/impeccable (existing UI & Operate dashboards)",
            "anthropics/skills (`frontend-design`)",
        ],
        "flow": "Complete docs/FRONTEND_BRIEF.md (real references, real assets, full 5-state UI interaction table; hide out-of-scope buttons) -> render & screenshot Hero or 3 distinct visual directions before building full pages.",
        "gate": "[Checkpoint #3] Zero invented testimonials/logos/metrics; Hero/direction screenshot approved by user.",
    },
    {
        "stage": 4,
        "name": "Minimal Coding, Public-Seam TDD & Parallel Worktree Construction",
        "anchors": [
            "DietrichGebert/ponytail (`ponytail`)",
            "mattpocock/skills (`implement`, `tdd`)",
            "addyosmani/agent-skills (`doubt-driven-development`)",
            "ksk2kk/real (`SHIT.md`, `real_sleep`)",
        ],
        "flow": "Apply ponytail 6-step subtraction funnel -> vertical-slice Red->Green strictly at agreed public Seams -> adversarial doubt review on high-stakes logic -> log timestamped daily progress in DevNote/YYYY-MM-DD.md -> sequential worktree_merge_verify.py integration.",
        "gate": "All vertical slices implemented, committed, and logged in DevNote/YYYY-MM-DD.md; auto-advances to Stage 5.",
    },
    {
        "stage": 5,
        "name": "Deterministic Anti-Slop Hard Gate (Exit-Code Enforcement)",
        "anchors": [
            "obra/superpowers (`verification-before-completion`)",
            "addyosmani/agent-skills (`floor-guard` contract -> `floor_and_diff_guard.py`)",
        ],
        "flow": "Run fresh typecheck/lint/test/build in current turn + dick-pipe gate scanning for suppressions, skipped tests, assertion drops, TODOs, secrets, missing DevNote/YYYY-MM-DD.md updates, and disguised commits + Red-Green-Revert proof for bug fixes.",
        "gate": "dick_state.py mechanically verifies floor_and_diff_guard.py exits 0; auto-advances to Stage 6.",
    },
    {
        "stage": 6,
        "name": "Anti-AI-Slop UI Hardening & Real-Browser Dogfooding",
        "anchors": [
            "pbakaus/impeccable (`audit`, `critique`, `harden`, `polish`)",
            "EveryInc/compound-engineering-plugin (`ce-dogfood`)",
            "addyosmani/agent-skills (`browser-testing-with-devtools`)",
            "anthropics/skills (`webapp-testing`)",
        ],
        "flow": "Clear deterministic UI & a11y rules and harden all 5 UI edge states -> boot local server and drive real browser across signup, core action, and checkout flows -> write .dick/06-dogfood-report.md.",
        "gate": "Both real-browser matrix AND automated test suite green; auto-advances to Stage 7.",
    },
    {
        "stage": 7,
        "name": "Two-Axis Blind Review, Red/Blue Gate & Real-Card Go-Live Verification",
        "anchors": [
            "mattpocock/skills (`code-review`)",
            "ksk2kk/real (`real ship`)",
            "whawkinsiv/solo-founder-skills (`go-live`, `secure`)",
            "openai/codex-plugin-cc (`/codex:review`, optional cross-vendor audit)",
        ],
        "flow": "Spawn 2 fresh read-only subagents for Standards + Spec review -> run real ship Red/Blue audit (<5m rollback + tested backup restore) -> run go-live stranger flow, real card payment + refund, and 2-account data isolation -> write .dick/07-ship-gate.md.",
        "gate": "[Checkpoint #4] .dick/07-ship-gate.md records VERDICT: GO and production payment + refund verified.",
    },
    {
        "stage": 8,
        "name": "Monetization Loop: Positioning, CRO & First 10 Paying Customers",
        "anchors": [
            "coreyhaines31/marketingskills (`product-marketing`, `copywriting`, `cro`, `ai-seo`, `launch`)",
            "whawkinsiv/solo-founder-skills (`first-customers`, `pricing`)",
            "ksk2kk/real (`real audit` weekly anti-rot hygiene)",
        ],
        "flow": "Generate .agents/product-marketing.md -> tune landing copy, paywall CRO, AI-SEO schema & 3 core revenue metrics -> deliver .dick/08-money-playbook.md (target communities, outreach copy, launch directories, weekly real audit).",
        "gate": "Live revenue funnel active + .dick/08-money-playbook.md delivered.",
    },
]


def global_skill_roots():
    home = Path.home()
    candidates = [
        home / ".agents" / "skills",
        home / ".gemini" / "config" / "skills",
        home / ".claude" / "skills",
        home / ".codex" / "skills",
    ]
    out = []
    for idx, c in enumerate(candidates):
        if idx == 0 or c.parent.exists():
            out.append(c)
    return out


def cmd_sync(args) -> int:
    cmd = [sys.executable, str(SYNC_SCRIPT)]
    if getattr(args, "all", False):
        cmd.append("--all")
    if getattr(args, "latest", False):
        cmd.append("--latest")
    return subprocess.run(cmd).returncode


def cmd_build_bundle(_args) -> int:
    lock = load_lock()
    skills = list(iter_curated_skills(lock))
    CURATED_DIR.mkdir(parents=True, exist_ok=True)

    valid_names = {s["name"] for s in skills}
    for existing in list(CURATED_DIR.iterdir()):
        if existing.name in ("index.json", ".gitkeep"):
            continue
        if existing.name not in valid_names:
            if existing.is_symlink() or existing.is_file():
                existing.unlink()
            else:
                shutil.rmtree(existing)

    ok, missing = 0, 0
    for item in skills:
        src = ROOT / item["local_rel"]
        link = CURATED_DIR / item["name"]
        if not (src / "SKILL.md").exists():
            print(f"[NOT SYNCED YET] {item['name']:32s} -> {item['github_skill_url']}")
            missing += 1
            continue
        if link.is_symlink() or link.exists():
            if link.is_symlink():
                link.unlink()
            else:
                shutil.rmtree(link)
        link.symlink_to(os.path.relpath(src, CURATED_DIR))
        ok += 1

    (CURATED_DIR / "index.json").write_text(json.dumps(skills, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Curated reference pool built at {CURATED_DIR}: {ok}/{len(skills)} sub-skills linked ({missing} uncached).")
    return 0 if missing == 0 else 1


def cmd_install_dick(args) -> int:
    if not (DICK_SKILL_DIR / "SKILL.md").exists():
        print(f"ERROR: {DICK_SKILL_DIR / 'SKILL.md'} not found.", file=sys.stderr)
        return 1

    roots = global_skill_roots()
    mode = "APPLY" if args.apply else "DRY-RUN"
    print(f"=== Registering Single Super-Skill `/dick` ({mode}) ===")
    for root in roots:
        root.mkdir(parents=True, exist_ok=True)
        dst = root / "dick"
        print(f"  {'[LINK]' if args.apply else '[PLAN]'} {dst} -> {DICK_SKILL_DIR}")
        if args.apply:
            if dst.is_symlink() or dst.is_file():
                dst.unlink()
            elif dst.exists():
                shutil.rmtree(dst)
            dst.symlink_to(DICK_SKILL_DIR)
    if not args.apply:
        print("\nPass `--apply` to create these symlinks.")
    return 0


def cmd_setup(args) -> int:
    rc = cmd_sync(args)
    if rc != 0:
        return rc
    rc = cmd_build_bundle(args)
    if rc != 0:
        return rc
    args.apply = True
    return cmd_install_dick(args)


def cmd_status(_args) -> int:
    lock = load_lock()
    core_repos = [r for r in lock["repositories"] if r.get("role") == "pipeline-core"]
    opt_repos = [r for r in lock["repositories"] if r.get("role") != "pipeline-core"]
    skills = list(iter_curated_skills(lock))

    def repo_present(r):
        return (REPOS_DIR / r["category"] / r["slug"].replace("/", "__") / ".git").exists()

    core_ready = sum(1 for r in core_repos if repo_present(r))
    opt_ready = sum(1 for r in opt_repos if repo_present(r))
    curated_ready = sum(
        1 for d in (sorted(CURATED_DIR.iterdir()) if CURATED_DIR.exists() else [])
        if d.is_dir() and (d / "SKILL.md").exists()
    )
    gates = ["floor_and_diff_guard.py", "stop_hook.sh", "verify_regression.sh", "worktree_merge_verify.py"]
    gates_ready = sum(1 for g in gates if (GATES_DIR / g).exists())
    dick_ok = (DICK_SKILL_DIR / "SKILL.md").exists() and (DICK_SKILL_DIR / "scripts" / "dick_state.py").exists()

    roots = global_skill_roots()
    installed_roots = [
        str(r / "dick") for r in roots
        if (r / "dick").is_symlink() and (r / "dick" / "SKILL.md").exists()
    ]

    print("=== /dick Open-Source Pipeline Status ===")
    print(f"1. Super-Skill Entry (/dick)      : {'READY' if dick_ok else 'MISSING'} ({DICK_SKILL_DIR})")
    print(f"2. Global /dick Symlinks          : {len(installed_roots)}/{len(roots)} active")
    print(f"3. Anchored Core GitHub Upstreams : {core_ready}/{len(core_repos)} cached locally (optional ecosystem: {opt_ready}/{len(opt_repos)})")
    print(f"4. Referenced Sub-Skills Pool     : {curated_ready}/{len(skills)} linked in {CURATED_DIR}")
    print(f"5. Deterministic Gate Scripts     : {gates_ready}/{len(gates)} verified in {GATES_DIR}")
    return 0 if (dick_ok and core_ready == len(core_repos) and curated_ready == len(skills) and gates_ready == len(gates)) else 1


def cmd_stages(args) -> int:
    selected = [s for s in STAGES if args.stage is None or s["stage"] == args.stage]
    for s in selected:
        print(f"\n==================== Stage {s['stage']}: {s['name']} ====================")
        print(f"  GitHub Anchors : {', '.join(s['anchors'])}")
        print(f"  Workflow       : {s['flow']}")
        print(f"  Exit Gate      : {s['gate']}")
    return 0


def cmd_bootstrap(args) -> int:
    target = Path(args.target).resolve()
    target.mkdir(parents=True, exist_ok=True)
    scripts_dir = target / "scripts"
    docs_dir = target / "docs"
    devnote_dir = target / "DevNote"
    scripts_dir.mkdir(exist_ok=True)
    docs_dir.mkdir(exist_ok=True)
    devnote_dir.mkdir(exist_ok=True)

    suffix = ".zh-CN.md" if args.lang == "zh-CN" else ".md"
    copies = [
        (TEMPLATES_DIR / f"AGENTS{suffix}", target / "AGENTS.md"),
        (TEMPLATES_DIR / "CLAUDE.md", target / "CLAUDE.md"),
        (TEMPLATES_DIR / "CONSTRAINTS.md", target / "CONSTRAINTS.md"),
        (TEMPLATES_DIR / ".worktreeinclude", target / ".worktreeinclude"),
        (TEMPLATES_DIR / f"DEVNOTE_README{suffix}", devnote_dir / "README.md"),
        (TEMPLATES_DIR / f"FRONTEND_BRIEF{suffix}", docs_dir / "FRONTEND_BRIEF.md"),
        (TEMPLATES_DIR / f"WORKTREE_TASK{suffix}", docs_dir / "WORKTREE_TASK.md"),
        (GATES_DIR / "floor_and_diff_guard.py", scripts_dir / "floor_and_diff_guard.py"),
        (GATES_DIR / "stop_hook.sh", scripts_dir / "stop_hook.sh"),
        (GATES_DIR / "verify_regression.sh", scripts_dir / "verify_regression.sh"),
        (GATES_DIR / "worktree_merge_verify.py", scripts_dir / "worktree_merge_verify.py"),
    ]

    written, skipped = [], []
    for src, dst in copies:
        if dst.exists() and not args.force:
            skipped.append(str(dst.relative_to(target)))
            continue
        shutil.copy2(src, dst)
        if dst.suffix in (".sh", ".py"):
            dst.chmod(0o755)
        written.append(str(dst.relative_to(target)))

    if args.with_claude_hook:
        claude_dir = target / ".claude"
        claude_dir.mkdir(exist_ok=True)
        settings_path = claude_dir / "settings.json"
        hook_cfg = {
            "hooks": {
                "Stop": [
                    {
                        "hooks": [
                            {
                                "type": "command",
                                "command": "bash \"$CLAUDE_PROJECT_DIR/scripts/stop_hook.sh\" --protocol claude-code",
                                "timeout": 600,
                            }
                        ]
                    }
                ]
            }
        }
        if not settings_path.exists() or args.force:
            settings_path.write_text(json.dumps(hook_cfg, indent=2) + "\n", encoding="utf-8")
            written.append(".claude/settings.json")
        else:
            skipped.append(".claude/settings.json")

    print(f"Bootstrapped {target} (lang={args.lang}):")
    print(f"  Created/Updated ({len(written)}): {', '.join(written) or 'none'}")
    if skipped:
        print(f"  Skipped existing ({len(skipped)}, pass --force to overwrite): {', '.join(skipped)}")
    return 0


def cmd_gate(args) -> int:
    target = Path(args.target).resolve()
    print(f">>> [1/2] Running Floor & Anti-Slop Diff Guard on {target} (base={args.base})...")
    p1 = subprocess.run(
        [sys.executable, str(GATES_DIR / "floor_and_diff_guard.py"), "--repo", str(target), "--base", args.base]
        + (["--allow-protected"] if args.allow_protected else [])
    )
    real_audit = CURATED_DIR / "real" / "scripts" / "audit_scan.py"
    rc2 = 0
    if real_audit.exists():
        print(f"\n>>> [2/2] Running ksk2kk/real Deterministic Audit Scan on {target}...")
        p2 = subprocess.run([sys.executable, str(real_audit), str(target), "--fail-on-findings"])
        rc2 = p2.returncode
    return 1 if (p1.returncode != 0 or rc2 != 0) else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="/dick 1-to-8 Open-Source Idea-to-Money Pipeline CLI")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_su = sub.add_parser("setup", help="One-shot setup: sync GitHub upstreams, build reference pool, install /dick")
    p_su.add_argument("--all", action="store_true", help="Also sync optional ecosystem repositories")
    p_su.add_argument("--latest", action="store_true", help="Pull latest upstream HEAD instead of pinned SHA")

    p_sy = sub.add_parser("sync", help="Sync GitHub-anchored upstream repositories from upstream.lock.json")
    p_sy.add_argument("--all", action="store_true", help="Also sync optional ecosystem repositories")
    p_sy.add_argument("--latest", action="store_true", help="Pull latest upstream HEAD instead of pinned SHA")

    sub.add_parser("build-bundle", help="Build conflict-free sub-skills reference pool")
    sub.add_parser("status", help="Show /dick super-skill, upstreams, sub-skills, and gates status")

    p_st = sub.add_parser("stages", help="Show 1-to-8 /dick Idea-to-Money workflow")
    p_st.add_argument("--stage", type=int, default=None, help="Filter to stage 1..8")

    p_bs = sub.add_parser("bootstrap", help="Inject anti-slop gates and templates into a target project")
    p_bs.add_argument("target", help="Target project directory")
    p_bs.add_argument("--lang", choices=["en", "zh-CN"], default="en", help="Template language (default: en)")
    p_bs.add_argument("--force", action="store_true", help="Overwrite existing template/gate files")
    p_bs.add_argument("--with-claude-hook", action="store_true", help="Also write .claude/settings.json Stop hook")

    p_gt = sub.add_parser("gate", help="Run deterministic anti-slop & security audit gates on a target repo")
    p_gt.add_argument("target", nargs="?", default=".", help="Target git repo directory")
    p_gt.add_argument("--base", default="main", help="Base branch (default: main)")
    p_gt.add_argument("--allow-protected", action="store_true", help="Allow edits to protected check/config files")

    p_id = sub.add_parser("install-dick", help="Symlink ONLY the single /dick super-skill into global skill roots")
    p_id.add_argument("--apply", action="store_true", help="Actually create symlinks")

    args = ap.parse_args(argv)
    dispatch = {
        "setup": cmd_setup,
        "sync": cmd_sync,
        "build-bundle": cmd_build_bundle,
        "status": cmd_status,
        "stages": cmd_stages,
        "bootstrap": cmd_bootstrap,
        "gate": cmd_gate,
        "install-dick": cmd_install_dick,
    }
    return dispatch[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
