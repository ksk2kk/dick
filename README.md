**English** · [简体中文](./README.zh-CN.md)

# `/dick` — End-to-End 1-to-8 Idea-to-Money AI Engineering Pipeline

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Upstreams: MIT & Apache-2.0](https://img.shields.io/badge/Upstreams-MIT%20%7C%20Apache--2.0-success.svg)](./upstream.lock.json)

> **Do NOT stack `superpowers`, `spec-kit`, `BMAD`, and `gstack` together in the same agent session** — empirical A/B benchmarks show 2.1× slower runs, 2.8× higher token spend, and conflicting instructions.  
> **`/dick`** installs **only ONE ultra-lean orchestrator skill** globally. When you type **`/dick <your idea>`**, a **deterministic finite-state machine** progressively loads **36 cherry-picked sub-skills across 13 pinned open-source repositories** stage by stage (**Stage 1 → Stage 8**). Instead of trusting an LLM saying *"Should work now!"*, it enforces **deterministic exit-code gates** from product-form triage, architecture & public test seams, anti-AI-slop frontend craft, minimal TDD, diff floor guards, real-browser dogfooding, and Red/Blue pre-prod audits **all the way to real-card payment verification and your first 10 paying customers**.

---

## Quick Start (Zero Dependencies · Cross-Platform)

Requirements: `git` and `python3` (100% Python stdlib — zero `pip` packages required).

```bash
git clone https://github.com/ksk2kk/dick.git
cd dick

# One-shot setup:
# 1. Fetches the 13 MIT/Apache-2.0 core upstreams at their exact pinned commit SHAs in upstream.lock.json
# 2. Builds the conflict-free local sub-skill reference pool
# 3. Registers ONLY the single `/dick` entry skill into global agent directories
#    (~/.agents/skills/dick, ~/.gemini/config/skills/dick, ~/.claude/skills/dick, ~/.codex/skills/dick)
./install.sh
```

> Want to also sync the 10 optional multi-agent & cross-vendor review ecosystem repositories (23 repos total)? Run `./install.sh --all`.

---

## Usage

In Claude Code, OpenAI Codex, Google Antigravity, Gemini CLI, or Cursor, simply run:

```text
/dick Build a micro-SaaS that monitors competitor pricing & landing-page changes and sends Slack/email alerts
```

* **Resume or inspect active pipeline state**: `/dick status` or `/dick resume`
* **Pure CLI / API / backend projects (auto-skips UI Stages 3 & 6)**: tell the agent `--skip-ui`
* **Language-aware**: `/dick` automatically interviews you and writes project briefs in the language you speak (English, Chinese, etc.).

---

## Stage 1 → Stage 8 Pipeline & Pinned GitHub Anchors

Every upstream project is anchored by official GitHub URL and verified 40-char commit SHA in [`upstream.lock.json`](./upstream.lock.json) (see [**`ACKNOWLEDGMENTS.md`**](./ACKNOWLEDGMENTS.md) for full copyright and author credits):

| Stage | Flow Mode | Core Failure Prevented | Anchored Upstream GitHub Projects & Sub-Skills | Mechanical Exit Gate (Blocks Next Stage) |
|---|---|---|---|---|
| **Stage 1<br>Idea Triage, Form & Pricing** | `⏸ Checkpoint #1` | Prevents turning a 10-line automation into a bloated SaaS; locks buyer, pricing, and cuts \$0 vanity features on Day 1 | [whawkinsiv/solo-founder-skills](https://github.com/whawkinsiv/solo-founder-skills/tree/aae41a9810ff9e99c0187535963894db2c9778f2) (`is-this-an-app`, `validate`, `pricing`) | `.dick/01-product-brief.md` saved (**0 lines of code written**) |
| **Stage 2<br>Grilling, Domain Model & Spec** | `⏸ Checkpoint #2` | Prevents half-baked coding & lost interview decisions; locks public test Seams and numeric quality ratchets | [mattpocock/skills](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581) (`grill-with-docs`, `to-spec`, `to-tickets`) · [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec/tree/7c853de78c51fc31a2728296f38eae754b9798d5) (`openspec-propose`, brownfield option) · [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/abeb209c43eb9fff62ab078d48c16d8d11d6257c) (`constraint-driven-development`) · [ksk2kk/real](https://github.com/ksk2kk/real/tree/298b343b8433e1c0cf85ee1a5a4ddd8f67672fff) | `AGENTS.md` + `CONSTRAINTS.md` + `docs/SPEC.md` on disk |
| **Stage 3<br>Visual Direction & Hero Review** | `⏸ Checkpoint #3` | Eliminates purple-blue AI gradients, fake testimonials, fake logo walls, and un-wired dead UI buttons | [Nutlope/hallmark](https://github.com/Nutlope/hallmark/tree/04977e15f3dfd6ee4b74c887dac3eb52665d6c92) (new landing sites) · [alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design/tree/186aea4961e30b8104580717fddaa034828336b8) (3-direction comps & multi-media) · [pbakaus/impeccable](https://github.com/pbakaus/impeccable/tree/98b3a9d307d5e2477bac5fba66b557c8728bf3ad) (existing UI / dashboards) · [anthropics/skills](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/frontend-design) (`frontend-design`) | `docs/FRONTEND_BRIEF.md` (5-state interaction table) + rendered Hero screenshot approved |
| **Stage 4<br>Minimal Coding & Seam TDD** | `⚡ Auto-Advance` | Stops speculative abstractions, thousands of mock-only tautological unit tests, unlogged silent edits, and broken parallel worktree merges | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail/tree/c01848810e995f356b91dfcf5d1d24fa8c5dda67) (`ponytail`) · [mattpocock/skills](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581) (`implement`, `tdd`) · [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/abeb209c43eb9fff62ab078d48c16d8d11d6257c) (`doubt-driven-development`) | Vertical slices committed + timestamped entry written to `DevNote/YYYY-MM-DD.md` |
| **Stage 5<br>Deterministic Anti-Slop Gate** | `⚡ Auto-Advance` | Zero-LLM static diff gate catching `@ts-ignore`/`eslint-disable`/`.skip`, stripped assertions, `TODO`s, loosened configs, and disguised commits | [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195) (`verification-before-completion` iron law) + built-in [`floor_and_diff_guard.py`](./pipeline/gates/floor_and_diff_guard.py) & [`verify_regression.sh`](./pipeline/gates/verify_regression.sh) | `dick_state.py` mechanically runs `floor_and_diff_guard.py` and requires exit code `0` |
| **Stage 6<br>UI Hardening & Browser Dogfood** | `⚡ Auto-Advance` | Prevents "unit tests pass, but the real browser overflows, white-screens on empty state, or errors in console" | [pbakaus/impeccable](https://github.com/pbakaus/impeccable/tree/98b3a9d307d5e2477bac5fba66b557c8728bf3ad) (`audit → critique → harden → polish`) · [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/tree/0352f7cf2ca479365503629f964d7b67432e6375) (`ce-dogfood`) · [anthropics/skills](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/webapp-testing) (`webapp-testing`) | Both real-browser matrix AND automated test suite green; `.dick/06-dogfood-report.md` saved |
| **Stage 7<br>Blind Review, Red/Blue & Go-Live** | `⏸ Checkpoint #4` | Defeats same-model blind spots; enforces <5-min rollback, tested backup restore, real-card payment + refund, and 2-account data isolation | [mattpocock/skills](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581) (`code-review`) · [ksk2kk/real](https://github.com/ksk2kk/real/tree/298b343b8433e1c0cf85ee1a5a4ddd8f67672fff) (`real ship`) · [whawkinsiv/solo-founder-skills](https://github.com/whawkinsiv/solo-founder-skills/tree/aae41a9810ff9e99c0187535963894db2c9778f2) (`go-live`, `secure`) · optional [openai/codex-plugin-cc](https://github.com/openai/codex-plugin-cc/tree/db52e28f4d9ded852ab3942cea316258ae4ef346) | `.dick/07-ship-gate.md` contains explicit `VERDICT: GO` |
| **Stage 8<br>Monetization & First 10 Customers** | `🚀 Revenue Loop` | Solves the "shipped in 24h, earned \$0" distribution trap and stops post-launch codebase rot | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/47035bbd89c1b472dc54c011189d234d68e9c234) (`product-marketing`, `copywriting`, `cro`, `ai-seo`, `launch`) · [whawkinsiv/solo-founder-skills](https://github.com/whawkinsiv/solo-founder-skills/tree/aae41a9810ff9e99c0187535963894db2c9778f2) (`first-customers`) · [ksk2kk/real](https://github.com/ksk2kk/real/tree/298b343b8433e1c0cf85ee1a5a4ddd8f67672fff) (`real audit`) | `.agents/product-marketing.md` + `.dick/08-money-playbook.md` delivered |

---

## Built-In Deterministic Anti-Slop Gates (`pipeline/gates/`)

Once models can edit tests or lint configs, CI alone stops being a gate. This repository ships 4 zero-LLM deterministic gate scripts (injectable into any repo via `./dick-pipe bootstrap <project> --with-claude-hook`):

1. **[`floor_and_diff_guard.py`](./pipeline/gates/floor_and_diff_guard.py)** — Diff-scoped static scanner inspecting committed, staged, unstaged, and untracked files against your base branch. Blocks new `@ts-ignore`/`eslint-disable`/`# noqa`, `.skip`/`.only`, deleted test files, **net assertion drops**, `TODO`s/stubs/empty `catch {}`, hardcoded secrets (always redacted), loosened `CONSTRAINTS.md` thresholds, **missing chronological daily logs in `DevNote/YYYY-MM-DD.md`**, mass (>200-line) production UI deletions, and disguised commits (`docs:`/`translations:` commits secretly editing tests or gate configs).
2. **[`stop_hook.sh`](./pipeline/gates/stop_hook.sh)** — Dual-protocol Stop Hook supporting both **Claude Code** (`exit 2` + stderr to force remediation, with a `stop_hook_active` single-retry circuit breaker to prevent runaway overnight loops) and the **Agent Plugins standard** (`--protocol agent-plugins` emitting `{"decision":"continue"}`). Auto-detects Node, Rust, Go, and Python stacks.
3. **[`verify_regression.sh`](./pipeline/gates/verify_regression.sh)** — Three-step Red-Green-Revert prover for bug fixes: passes with fix → reverts implementation files (purging `.pyc` bytecode caches) and proves the test **must fail** → restores fix and passes again. Eliminates tautological mock-only tests.
4. **[`worktree_merge_verify.py`](./pipeline/gates/worktree_merge_verify.py)** — Sequentially merges parallel agent worktree branches onto a clean integration branch, running your full build/test suite + `floor_and_diff_guard.py` after each merge and automatically rolling back any branch that breaks combined compilation or tests.

---

## CLI Reference (`./dick-pipe`)

```bash
./dick-pipe setup                  # Sync pinned GitHub upstreams + build pool + register /dick
./dick-pipe status                 # Verify global symlinks, pinned upstreams, 36 sub-skills & gates
./dick-pipe stages                 # Print the 1-to-8 workflow in terminal (optional: --stage 1..8)
./dick-pipe bootstrap <project> --with-claude-hook
                                   # Inject English templates & 4 deterministic gates (add --lang zh-CN for Chinese)
./dick-pipe gate <project> --base main
                                   # Run deterministic Floor/Diff Guard + Real static security scan
./dick-pipe sync --latest          # Advance local upstream cache to latest default-branch HEAD
```

---

## Documentation

- [**`docs/01-upstream-workflows.md`**](./docs/01-upstream-workflows.md) ([简体中文](./docs/01-upstream-workflows.zh-CN.md)) — Source-level workflow anatomy, strengths, and pitfalls of every anchored upstream repository.
- [**`docs/02-pipeline-guide.md`**](./docs/02-pipeline-guide.md) ([简体中文](./docs/02-pipeline-guide.zh-CN.md)) — Complete Stage 1 → Stage 8 execution guide and architecture diagram.
- [**`ACKNOWLEDGMENTS.md`**](./ACKNOWLEDGMENTS.md) ([简体中文](./ACKNOWLEDGMENTS.zh-CN.md)) — Full attribution, license links, pinned commit SHAs, and community engineering credits.

---

## Acknowledgments

`/dick` stands on the shoulders of extraordinary open-source work:  
[mattpocock/skills](https://github.com/mattpocock/skills) · [pbakaus/impeccable](https://github.com/pbakaus/impeccable) · [ksk2kk/real](https://github.com/ksk2kk/real) · [Nutlope/hallmark](https://github.com/Nutlope/hallmark) · [alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design) · [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) · [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) · [obra/superpowers](https://github.com/obra/superpowers) · [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin) · [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec) · [whawkinsiv/solo-founder-skills](https://github.com/whawkinsiv/solo-founder-skills) · [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) · [anthropics/skills](https://github.com/anthropics/skills) (`frontend-design` & `webapp-testing`), alongside optional ecosystem tools [openai/codex-plugin-cc](https://github.com/openai/codex-plugin-cc) · [frankbria/ralph-claude-code](https://github.com/frankbria/ralph-claude-code) · [garrytan/gstack](https://github.com/garrytan/gstack) · [github/spec-kit](https://github.com/github/spec-kit) · [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) · [stablyai/orca](https://github.com/stablyai/orca) · [pingdotgg/t3code](https://github.com/pingdotgg/t3code) · [gastownhall/beads](https://github.com/gastownhall/beads) · [generalaction/emdash](https://github.com/generalaction/emdash) · [nimbalyst/nimbalyst](https://github.com/nimbalyst/nimbalyst).  
See [**`ACKNOWLEDGMENTS.md`**](./ACKNOWLEDGMENTS.md) for detailed author credits, pinned SHAs, and license links.

## License

Original orchestration engine, state machine, deterministic gate scripts, templates, and documentation are released under the **[MIT License](./LICENSE)**. All anchored upstream repositories remain under their respective permissive licenses (MIT or Apache-2.0).
