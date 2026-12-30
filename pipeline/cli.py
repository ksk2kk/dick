#!/usr/bin/env python3
"""
Unified `/dick` 1-to-8 Open-Source Pipeline CLI (`pipeline/cli.py` / `./dick-pipe`).
Zero hardcoded machine paths. Driven entirely by `upstream.lock.json`.

Commands:
  setup [--all]                    One-shot open-source install: sync pinned GitHub upstreams,
                                   build local reference pool, and register `/dick` globally
  sync [--all] [--latest]          Sync pinned GitHub upstream repositories from upstream.lock.json
  build-bundle                     Build conflict-free sub-skills reference symlinks in pipeline/curated-skills/
  status                           Check /dick registration, pinned upstreams, sub-skills pool, and gates
  stages [--stage 1..8]            Print the 1-to-8 Idea-to-Money pipeline & anchored GitHub links
  bootstrap <target-dir> [--force] [--with-claude-hook]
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
        "name": "意图诊断、商业变现与产品形态裁决 (Idea → Form & Money)",
        "anchors": [
            "whawkinsiv/solo-founder-skills (`is-this-an-app`, `validate`, `pricing`)",
        ],
        "flow": "对原始想法跑 14 维形态矩阵 -> 一次提 ≤4 问（每问带推荐方案：谁掏钱、最佳承载形态、怎么收第一笔钱、砍掉哪些$0虚荣功能）-> 落盘 .dick/01-product-brief.md。",
        "gate": "[暂停点 #1] 用户拍板形态与收费模式；.dick/01-product-brief.md 已落盘。",
    },
    {
        "stage": 2,
        "name": "深度拷问、领域建模、架构 Spec 与量化约束底座 (Architecture & Spec)",
        "anchors": [
            "mattpocock/skills (`grill-with-docs`, `to-spec`, `to-tickets`)",
            "Fission-AI/OpenSpec (`openspec-propose`, 存量项目二选一)",
            "addyosmani/agent-skills (`constraint-driven-development`)",
            "ksk2kk/real (`rules.md`)",
        ],
        "flow": "Frontier决策树追问架构边界 -> 写 GLOSSARY.md 与 ADR -> 产出 docs/SPEC.md（预锁死公共测试接缝 Seam）与垂直切片工单 -> dick-pipe bootstrap 注入 CONSTRAINTS.md、AGENTS.md 与 4 套门禁脚本。",
        "gate": "[暂停点 #2] 用户确认架构、Seams 与切片清单；AGENTS.md + CONSTRAINTS.md + docs/SPEC.md 已落盘。",
    },
    {
        "stage": 3,
        "name": "前端视觉定向、真素材盘点与首屏冷审 (Visual Direction · 无 UI 自动跳过)",
        "anchors": [
            "Nutlope/hallmark (新落地页/官网)",
            "alchaincyf/huashu-design (中文3方向真稿&多媒介)",
            "pbakaus/impeccable (存量界面&工作台)",
            "anthropics/skills (`frontend-design`)",
        ],
        "flow": "填 docs/FRONTEND_BRIEF.md（真参考图 + 真素材清单 + 全量交互5态映射表，不做的按钮直接隐藏）-> 先出首屏或 3 个候选方向真实渲染截图。",
        "gate": "[暂停点 #3] 0编造假数据/假Logo；首屏/候选方向真实渲染截图获拍板。",
    },
    {
        "stage": 4,
        "name": "极简架构编码、公共接缝 TDD 与多 Worktree 并行建造 (Build Loop)",
        "anchors": [
            "DietrichGebert/ponytail (`ponytail`)",
            "mattpocock/skills (`implement`, `tdd`)",
            "addyosmani/agent-skills (`doubt-driven-development`)",
            "ksk2kk/real (`SHIT.md`, `real_sleep`)",
        ],
        "flow": "过 ponytail 6问极简漏斗 -> 只在公共 Seam 做垂直 Red->Green -> 高危模块中途证伪挑刺 -> 多分支并行跑完由 worktree_merge_verify.py 串行合入验证。",
        "gate": "全部切片提交就绪，自动直通 Stage 5。",
    },
    {
        "stage": 5,
        "name": "确定性反偷懒硬拦截 (Deterministic Anti-Slop Gate)",
        "anchors": [
            "obra/superpowers (`verification-before-completion`)",
            "addyosmani/agent-skills (`floor-guard` contract -> `floor_and_diff_guard.py`)",
        ],
        "flow": "本轮真实执行完整 typecheck/lint/test/build + dick-pipe gate 扫 ignore/skip/删断言/TODO/密钥/伪装提交 + 修Bug跑 Red-Green-Revert 反证。",
        "gate": "dick_state.py 机械校验 floor_and_diff_guard.py 退出码 0，自动直通 Stage 6。",
    },
    {
        "stage": 6,
        "name": "前端反 AI 味精修与真浏览器狗粮验收 (Craft & Real Browser Dogfood)",
        "anchors": [
            "pbakaus/impeccable (`audit`, `critique`, `harden`, `polish`)",
            "EveryInc/compound-engineering-plugin (`ce-dogfood`)",
            "addyosmani/agent-skills (`browser-testing-with-devtools`)",
            "anthropics/skills (`webapp-testing`)",
        ],
        "flow": "清零确定性反AI味规则并用 harden 补齐空/错/溢出/焦点5态 -> 起真实本地服务驱动真浏览器走完注册/核心功能/付费全路径，输出 .dick/06-dogfood-report.md。",
        "gate": "真浏览器场景全 Pass 且自动化测试套件全绿，自动直通 Stage 7。",
    },
    {
        "stage": 7,
        "name": "双轴盲审、红蓝对抗与真卡收款上线核验 (Pre-Prod & Real Payment Gate)",
        "anchors": [
            "mattpocock/skills (`code-review`)",
            "ksk2kk/real (`real ship`)",
            "whawkinsiv/solo-founder-skills (`go-live`, `secure`)",
            "openai/codex-plugin-cc (`/codex:review`, 可选跨厂商盲审)",
        ],
        "flow": "两只读子代理盲审 Standards轴+Spec轴 -> real ship 红蓝双队（含5分钟回滚+备份真恢复）-> go-live 核验无痕新号核心流、真卡实付1笔并退款、双号数据隔离，输出 .dick/07-ship-gate.md。",
        "gate": "[暂停点 #4] .dick/07-ship-gate.md 达成 VERDICT: GO，完成生产部署与真卡首单收退款验证。",
    },
    {
        "stage": 8,
        "name": "赚钱闭环：产品定位、转化优化与前 10 个付费客户 (Monetization & Growth)",
        "anchors": [
            "coreyhaines31/marketingskills (`product-marketing`, `copywriting`, `cro`, `ai-seo`, `launch`)",
            "whawkinsiv/solo-founder-skills (`first-customers`, `pricing`)",
            "ksk2kk/real (`real audit` 每周抗腐化巡检)",
        ],
        "flow": "生成 .agents/product-marketing.md -> 优化落地页文案/付费墙/AI-SEO与3项核心收入埋点 -> 产出 .dick/08-money-playbook.md（前10单精准鱼塘、破冰成品文案、首发清单与每周 real audit 计划）。",
        "gate": "线上收款链路就绪 + .dick/08-money-playbook.md 交付执行。",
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
    # Include ~/.agents/skills always; include tool-specific ones if their parent dot-folder exists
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
        if existing.name == "index.json":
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
        print(f"  GitHub 锚定 : {', '.join(s['anchors'])}")
        print(f"  执行管线    : {s['flow']}")
        print(f"  准出门禁    : {s['gate']}")
    return 0


def cmd_bootstrap(args) -> int:
    target = Path(args.target).resolve()
    target.mkdir(parents=True, exist_ok=True)
    scripts_dir = target / "scripts"
    docs_dir = target / "docs"
    scripts_dir.mkdir(exist_ok=True)
    docs_dir.mkdir(exist_ok=True)

    copies = [
        (TEMPLATES_DIR / "AGENTS.md", target / "AGENTS.md"),
        (TEMPLATES_DIR / "CLAUDE.md", target / "CLAUDE.md"),
        (TEMPLATES_DIR / "CONSTRAINTS.md", target / "CONSTRAINTS.md"),
        (TEMPLATES_DIR / ".worktreeinclude", target / ".worktreeinclude"),
        (TEMPLATES_DIR / "FRONTEND_BRIEF.md", docs_dir / "FRONTEND_BRIEF.md"),
        (TEMPLATES_DIR / "WORKTREE_TASK.md", docs_dir / "WORKTREE_TASK.md"),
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

    print(f"Bootstrapped {target}:")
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
