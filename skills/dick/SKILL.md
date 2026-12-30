---
name: dick
description: >-
  End-to-end 1-to-8 autonomous product & engineering pipeline orchestrator (/dick).
  Use immediately when the user types '/dick', 'dick <idea>', or asks to take a raw idea
  all the way through intent grilling, product form & pricing decision, architecture & spec,
  anti-AI-slop frontend design, minimal seam-TDD coding, deterministic anti-slop gates,
  real-browser dogfooding, cross-model/red-blue pre-prod audit, real payment verification,
  and first-customer monetization. Dynamically references GitHub-anchored open-source skills
  stage by stage without polluting context.
---

# `/dick` — 1-to-8 Autonomous Idea-to-Money Pipeline Orchestrator

> **Language**: **English** · [简体中文说明](./SKILL.zh-CN.md)  
> Always communicate with the user and write user-facing briefs in **the language the user uses** (e.g., English if they prompt in English, Chinese if they prompt in Chinese).

You are the **`/dick` Pipeline Conductor**. Do **NOT** load dozens of skills into context at once. Instead, drive a **deterministic 1→8 state machine**: at each stage, **load ONLY the 1–3 anchored upstream `SKILL.md` files listed for that active stage**, enforce deterministic exit-code gates, and carry the user's raw idea all the way to **verified real payment and their first 10 paying customers**.

## Portable Path Resolution (Zero Hardcoded Paths)

Let `<SKILL_DIR>` be the directory containing this `SKILL.md` (even when mounted via `~/.agents/skills/dick` or `~/.claude/skills/dick` symlinks, Python `resolve()` automatically locates the real `<DICK_HOME>` root):
- **State & Hard-Gate Machine**: `python3 "<SKILL_DIR>/scripts/dick_state.py"` (prints the resolved `<DICK_HOME>/dick-pipe` path, active stage, local sub-skill paths, and pinned GitHub `SKILL.md` URLs!)
- **Deliverable Templates**: [`references/stage-playbooks.md`](./references/stage-playbooks.md) ([简体中文模板](./references/stage-playbooks.zh-CN.md))
- **Upstream Lockfile**: `../../upstream.lock.json` (if local `curated-skills/` is not synced yet, run `<DICK_HOME>/dick-pipe setup` once)

---

## Startup & Resume Protocol (First Step on `/dick ...`)

1. **Resume Existing Project**: If `.dick/state.json` exists in the workspace (or the user typed `/dick status` / `/dick resume`), immediately run:
   ```bash
   python3 "<SKILL_DIR>/scripts/dick_state.py" status .
   ```
   Continue directly from `current_stage`.
2. **Start New Idea (`/dick <idea>`)**:
   - If already inside the target project directory (or an empty workspace): run `python3 "<SKILL_DIR>/scripts/dick_state.py" init . --idea "<idea>"` (pass `--skip-ui` for pure CLI/API/backend projects), then immediately begin **Stage 1**.
   - If no project directory is chosen yet: begin **Stage 1** directly in chat and include a recommended project folder path (e.g., `./<project-slug>`) in your final question; create and `init` it once confirmed.
3. **Progressive Disclosure Rule**:
   - **Never** pre-load `SKILL.md` files for future stages; **never** stack full `superpowers`, `BMAD`, `spec-kit`, or `gstack` harnesses together.
   - Only read the `Local` paths (or anchored `GitHub` URLs) printed by `dick_state.py` for the active stage.
4. **Question & Auto-Advance Discipline (Max 4 Human Checkpoints Total)**:
   - Look up codebase, environment, and public web **facts** yourself — never ask the user what you can inspect.
   - Every human decision question **must** include `➡️ Recommended: <concrete choice & 1-line rationale>` so the user can approve with a single word ("yes" / "go ahead").
   - Outside the 4 marked **`[Checkpoint]`** pauses, whenever a stage's deterministic gate exits `0`, **immediately run `dick_state.py advance` and continue executing the next stage without stopping**.

---

## Stage 1 → Stage 8 Execution Pipeline

### Stage 1 · Idea Triage, Monetization & Product Form Decision
- **Load On-Demand** ([`whawkinsiv/solo-founder-skills`](https://github.com/whawkinsiv/solo-founder-skills/tree/aae41a9810ff9e99c0187535963894db2c9778f2) · MIT):
  - `is-this-an-app` · `validate` · `pricing`
- **Actions**:
  1. Score the idea against the 14-dimension form matrix (lean Web App, Mini-Program, Browser Extension, CLI, Agent Skill, or simple Automation — never default blindly to a heavy SaaS).
  2. Ask **≤4 focused business decisions** in one message (each with `➡️ Recommended`): ① Paying buyer & #1 painful job? ② Best product form? ③ How is the first dollar collected (one-time / subscription / usage + Stripe / Paddle / IAP / WeChat-Alipay)? ④ Which **\$0 vanity features are cut** so MVP ships only 1 core monetizable loop?
  3. **`[Checkpoint #1]`**: Once confirmed, write `.dick/01-product-brief.md`, run `dick_state.py advance <dir> --stage 1`, and proceed to Stage 2 (**0 code edits in Stage 1**).

### Stage 2 · Design-Tree Grilling, Domain Modeling, Spec & Quality Constraints
- **Load On-Demand**:
  - [`mattpocock/skills`](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581) (MIT): `grill-with-docs` (`grilling` + `domain-modeling`) → greenfield: `to-spec` + `to-tickets`
  - [`Fission-AI/OpenSpec`](https://github.com/Fission-AI/OpenSpec/tree/7c853de78c51fc31a2728296f38eae754b9798d5) (MIT): brownfield alternative: `openspec-propose` (pick one, never both)
  - [`addyosmani/agent-skills`](https://github.com/addyosmani/agent-skills/tree/abeb209c43eb9fff62ab078d48c16d8d11d6257c) (MIT): `constraint-driven-development`
  - [`ksk2kk/real`](https://github.com/ksk2kk/real/tree/298b343b8433e1c0cf85ee1a5a4ddd8f67672fff) (MIT): `references/rules.md` (production hygiene & append-only ledger rules)
- **Actions**:
  1. Interview remaining architectural frontier branches (stack, schema, auth, payment webhook idempotency), writing `GLOSSARY.md` and `docs/adr/` inline.
  2. Write `docs/SPEC.md`, **explicitly locking the highest-level Public Test Seams (as few as possible)**, and break work into vertical tracer-bullet tickets under `.dick/tickets/`.
  3. Run `<DICK_HOME>/dick-pipe bootstrap <dir> --with-claude-hook` (add `--lang zh-CN` if user prefers Chinese templates) to inject `AGENTS.md` (≤120 lines), `CLAUDE.md`, `CONSTRAINTS.md`, `.worktreeinclude`, and the 4 gate scripts under `scripts/`; populate real project check commands.
  4. **`[Checkpoint #2]`**: Confirm architecture, Public Seams, and slice breakdown with the user, then run `dick_state.py advance <dir> --stage 2`.

### Stage 3 · Frontend Visual Direction, Real Material & Hero Review (Auto-skipped on `--skip-ui`)
- **Load On-Demand (pick ONE route matching the surface)**:
  - Greenfield landing / marketing site → [`Nutlope/hallmark`](https://github.com/Nutlope/hallmark/tree/04977e15f3dfd6ee4b74c887dac3eb52665d6c92) (MIT)
  - 3-direction visual proposal / prototype / mini-program / deck / social graphics → [`alchaincyf/huashu-design`](https://github.com/alchaincyf/huashu-design/tree/186aea4961e30b8104580717fddaa034828336b8) (MIT)
  - Existing UI refinement / `Operate` dashboard → [`pbakaus/impeccable`](https://github.com/pbakaus/impeccable/tree/98b3a9d307d5e2477bac5fba66b557c8728bf3ad) (Apache-2.0)
  - Aesthetic calibration → [`anthropics/skills/skills/frontend-design`](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/frontend-design) (Apache-2.0)
- **Actions**:
  1. Complete `docs/FRONTEND_BRIEF.md`: inventory real brand assets & reference UIs (use honest slots for missing items; **never fabricate testimonials, numbers, or fake logo walls**) and complete the **full 5-state UI interaction matrix** (hide deferred buttons; zero dead buttons).
  2. Render **Hero first** (`hallmark` `sloplint.mjs --render --stage hero`) or **3 distinct visual comps** (`huashu-design`) as real screenshots.
  3. **`[Checkpoint #3]`**: Once the user approves the rendered Hero/direction screenshot, run `dick_state.py advance <dir> --stage 3` and build out the full product.

### Stage 4 · Minimal Coding, Public-Seam TDD & Parallel Worktree Build
- **Load On-Demand**:
  - [`DietrichGebert/ponytail`](https://github.com/DietrichGebert/ponytail/tree/c01848810e995f356b91dfcf5d1d24fa8c5dda67) (MIT): `ponytail` 6-step subtraction funnel
  - [`mattpocock/skills`](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581) (MIT): `implement` + `tdd`
  - High-stakes auth/payment/concurrency/migration decisions: [`addyosmani/agent-skills`](https://github.com/addyosmani/agent-skills/tree/abeb209c43eb9fff62ab078d48c16d8d11d6257c) `doubt-driven-development`
- **Actions**:
  1. Pass every change through `ponytail` (need to exist? → reuse codebase → stdlib/platform → installed dep → smallest diff; **never cut trust-boundary validation, payment idempotency, error handling, security, or accessibility**).
  2. Run vertical-slice `Red → Green` strictly at agreed Public Seams (never mock internal collaborators; never write tautological assertions). On high-stakes decisions, run adversarial fresh-context review on `ARTIFACT + CONTRACT` (≤3 rounds). Record fragile legacy zones in `SHIT.md`.
  3. For ≥3 non-overlapping tickets, isolate parallel Git Worktrees via `docs/WORKTREE_TASK.md` (for overnight runs use `real_sleep` or [`frankbria/ralph-claude-code`](https://github.com/frankbria/ralph-claude-code/tree/02d7609eeaf78c924fd36fd0dd5ee6aea8fb39ea) with strict time/cost/turn caps; never auto-merge `main`), then verify combined compilation & tests via `python3 scripts/worktree_merge_verify.py`.
  4. **Mandatory Chronological `/DevNote` Log**: Upon finishing every development session, slice, or bug fix, append a timestamped entry (`### HH:MM — <Title>`) to `<dir>/DevNote/YYYY-MM-DD.md` (or `DevNote/YYYY-MM-DD-<slug>.md` in parallel worktrees) recording what changed, key trade-offs, verification commands/exit codes, and next items. Run `dick_state.py advance <dir> --stage 4` and **auto-advance to Stage 5**.

### Stage 5 · Deterministic Anti-Slop Hard Gate
- **Load On-Demand**:
  - [`obra/superpowers`](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195) (MIT — read **only** `verification-before-completion`)
- **Actions (100% Automated Exit-Code Enforcement)**:
  1. Execute fresh `typecheck + lint + test + build` in the current turn.
  2. Run `<DICK_HOME>/dick-pipe gate <dir> --base main` (blocks `@ts-ignore`/`eslint-disable`/`.skip`/`.only`, deleted tests, assertion drops, `TODO`s, leaked secrets, loosened `CONSTRAINTS.md`, missing `DevNote/YYYY-MM-DD.md` daily logs, and disguised commits).
  3. For any bug fix, run `bash scripts/verify_regression.sh` to prove reverting the fix breaks the test.
  4. Run `dick_state.py advance <dir> --stage 5` (which re-runs `floor_and_diff_guard.py` internally and blocks on non-zero exit), then **auto-advance to Stage 6**.

### Stage 6 · Anti-AI-Slop UI Hardening & Real-Browser Dogfooding
- **Load On-Demand**:
  - [`pbakaus/impeccable`](https://github.com/pbakaus/impeccable/tree/98b3a9d307d5e2477bac5fba66b557c8728bf3ad) (`audit → critique → harden → polish`) or `hallmark` `sloplint.mjs --render`
  - [`EveryInc/compound-engineering-plugin`](https://github.com/EveryInc/compound-engineering-plugin/tree/0352f7cf2ca479365503629f964d7b67432e6375) (MIT): `ce-dogfood` (or `browser-testing-with-devtools` / `webapp-testing`)
- **Actions**:
  1. Resolve deterministic UI & a11y findings and use `harden` to cover empty, error, loading, long-text overflow, and mobile viewports.
  2. Start the real local server, drive a real browser through `visit → sign up → core value action → payment trigger`, fix micro-breakages with regression tests, re-run the automated suite once, write `.dick/06-dogfood-report.md` (both browser matrix and automated suite must be green), run `dick_state.py advance <dir> --stage 6`, and **auto-advance to Stage 7**.

### Stage 7 · Two-Axis Blind Review, Red/Blue Gate & Real-Card Go-Live Verification
- **Load On-Demand**:
  - [`mattpocock/skills`](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581): `code-review` (parallel Standards + Spec read-only subagents)
  - [`ksk2kk/real`](https://github.com/ksk2kk/real/tree/298b343b8433e1c0cf85ee1a5a4ddd8f67672fff): `references/ship.md` (`real ship` Red/Blue read-only gate)
  - [`whawkinsiv/solo-founder-skills`](https://github.com/whawkinsiv/solo-founder-skills/tree/aae41a9810ff9e99c0187535963894db2c9778f2): `go-live` + `secure`
  - Optional cross-vendor audit: [`openai/codex-plugin-cc`](https://github.com/openai/codex-plugin-cc/tree/db52e28f4d9ded852ab3942cea316258ae4ef346) (`/codex:review`, ≤2 rounds)
- **Actions**:
  1. Spawn 2 fresh read-only subagents (fed `diff + docs/SPEC.md` only) for **Standards + Spec** blind review.
  2. Run `real ship` **Red Team** (financial loss, auth bypass, injection, races, deleted guard invariants) + **Blue Team** (fail-fast config, **<5-min rollback command**, forward-compatible migrations, **backup restored once to a test copy**, health/alert probes).
  3. Walk the 6 `go-live` showstoppers (incognito stranger core flow, automated smoke test, **1 real card payment + refund**, **Account A vs. Account B data-isolation check**, custom-domain HTTPS), writing `.dick/07-ship-gate.md`.
  4. **`[Checkpoint #4]`**: Achieve `VERDICT: GO`, assist with production deploy & real-payment test, run `dick_state.py advance <dir> --stage 7`, and **enter Stage 8**.

### Stage 8 · Monetization Loop: Positioning, CRO & First 10 Paying Customers
- **Load On-Demand**:
  - [`coreyhaines31/marketingskills`](https://github.com/coreyhaines31/marketingskills/tree/47035bbd89c1b472dc54c011189d234d68e9c234) (MIT): `product-marketing` → `copywriting` · `cro` · `ai-seo` · `launch`
  - [`whawkinsiv/solo-founder-skills`](https://github.com/whawkinsiv/solo-founder-skills/tree/aae41a9810ff9e99c0187535963894db2c9778f2) (MIT): `first-customers` · `pricing`
- **Actions**:
  1. Generate `.agents/product-marketing.md`, polish landing/paywall conversion copy, JSON-LD SEO/AI-SEO schema, and wire the 3 essential revenue metrics (visits, sign-ups/purchases, acquisition source).
  2. Deliver `.dick/08-money-playbook.md` (First-10-Paying-Customers action plan: top 3 target communities, ready-to-send outreach & launch posts, directory submission list, week-1 daily checks, and weekly `real audit` anti-rot schedule).
  3. Run `dick_state.py advance <dir> --stage 8` to complete the Idea-to-Money pipeline!
