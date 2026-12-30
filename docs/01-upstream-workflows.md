**English** · [简体中文](./01-upstream-workflows.zh-CN.md)

# Upstream Open-Source Workflows Anatomy (GitHub-Anchored Edition)

This guide dissects the **actual source workflows (`SKILL.md`, sub-commands, and scripts)** of the open-source repositories anchored in [`upstream.lock.json`](../upstream.lock.json).  
**Architectural Rule**: Never stack full `superpowers`, `spec-kit`, `BMAD-METHOD`, and `gstack` harnesses together in one session (empirical benchmarks confirm 2.1× slower runtime, 2.8× higher cost, and conflicting rules). **`/dick`** references only the sharpest individual sub-skills on demand across Stages 1 → 8.

---

## 1. Core Engineering Discipline, Requirements Grilling & Specs

### 1.1 [ksk2kk/real](https://github.com/ksk2kk/real/tree/298b343b8433e1c0cf85ee1a5a4ddd8f67672fff) (MIT) — Evidence-First Hygiene & Red/Blue Pre-Prod Gate
- **Native 5-Gear Workflow**:
  1. **`real` (Default Build Gear)**: Size triage (`small / medium / large`) → 4-part anti-sycophancy pushback (`issue file:line → consequence → alternative → risk`) → full **5-state UI interaction inventory** before wiring backends (hide out-of-scope buttons; never ship dead buttons) → main-agent non-interactive read-only SSH inspection of uncertain server configs (`.env` key names only, never plaintext secrets) → idempotent `SHIT.md` hazard ledger for fragile coupled legacy code → Red-Green + real surface verification.
  2. **`real ship` (Pre-Prod Dual-Team Gate)**: Locks exact HEAD SHA via `scripts/ship_context.py` → spawns parallel read-only **`real-red`** (inverted conditions, arithmetic/money overflow, deleted guard invariants, auth/injection/idempotency gaps) and **`real-blue`** (fail-fast config, <5-min rollback + tested backup restore, expand-and-contract DB migrations, timeouts/retries, health probes) → any `P0` triggers `NO-GO`; fixes require a **fresh read-only Red re-review** (capped at 2 rounds; no self-approval).
  3. **`real_sleep` (Autonomous Handoff)**: Outputs a 24h dependency DAG without fake time estimates → completes bounded local slices → pauses and flags anything touching money/pricing, architecture trade-offs, missing credentials, or remote writes.
  4. **`real audit` (Scheduled Read-Only Health Check)**: Runs `scripts/audit_scan.py` (`gitleaks`/`osv-scanner`/`semgrep` + stdlib scan for hardcoded secrets, ≥4-branch `if-else` chains, `TODO`s) and reports `AGENTS.md` drift without editing files.
  5. **`real blame` (`where is the shit`)**: Runs `scripts/blame_report.py` to trace technical debt commits, blast radius, and safe entry seams.

### 1.2 [mattpocock/skills](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581) (MIT) — Design-Tree Grilling, Public-Seam TDD & Two-Axis Review
- **8 Surgical Skills Selected from 39 Total**:
  1. **[`grill-with-docs`](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/grill-with-docs/SKILL.md) ([`grilling`](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/productivity/grilling/SKILL.md) + [`domain-modeling`](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/domain-modeling/SKILL.md))**: Models ambiguity as a **Design Tree**, asking only unblocked **Frontier** questions per round (each with a recommended answer; codebase facts are researched autonomously by subagents) while updating `GLOSSARY.md` and `docs/adr/` inline.
  2. **[`to-spec`](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/to-spec/SKILL.md)**: Synthesizes interview decisions into a durable Spec and **agrees on the highest-level Public Test Seams up front (ideally 1)**.
  3. **[`to-tickets`](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/to-tickets/SKILL.md)**: Slices specs into end-to-end **Tracer Bullet** vertical tickets with explicit `Blocked by` edges (using `Expand → Migrate → Contract` for wide refactors).
  4. **[`implement`](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/implement/SKILL.md) + [`tdd`](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/tdd/SKILL.md)**: Enforces vertical-slice `Red → Green` **exclusively at pre-agreed Public Seams**, banning internal-collaborator mocks (mock drift), tautological assertions, and horizontal test dumping.
  5. **[`code-review`](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/code-review/SKILL.md)**: Pins `merge-base` and spawns **2 parallel fresh-context read-only subagents** — **Standards Axis** (repo conventions + 12 Fowler code smells) and **Spec Axis** (missing/partial requirements, scope creep, wrong behavior) — reporting both side-by-side without masking.

### 1.3 [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec/tree/7c853de78c51fc31a2728296f38eae754b9798d5) (MIT) vs. [github/spec-kit](https://github.com/github/spec-kit/tree/571736d35db0f0611f2faf90bc0703f2eb632670) (MIT)
- **`OpenSpec`** ([`openspec-propose`](https://github.com/Fission-AI/OpenSpec/blob/7c853de78c51fc31a2728296f38eae754b9798d5/skills/openspec-propose/SKILL.md) → `openspec-apply-change` → `openspec-verify-change`) generates `proposal / specs / design / tasks` for existing codebases under a hard zero-code planning boundary. Because OpenSpec does not enforce TDD by itself, `/dick` pairs it with Stage 4 Seam TDD and Stage 5 `floor_and_diff_guard.py`.

---

## 2. Frontend Craft & Anti-AI-Slop Layer (Pick One Route per Surface)

### 2.1 [pbakaus/impeccable](https://github.com/pbakaus/impeccable/tree/98b3a9d307d5e2477bac5fba66b557c8728bf3ad) (Apache-2.0) — Existing UI & `Operate` Dashboards
- Selects surface mode (`Persuade` / `Operate` / `Read` / `Experience`) → `shape` UX before code → **`audit`** (63 deterministic anti-AI-slop, a11y, and responsive rules without LLM guesswork) → **`critique`** → **`harden`** (error states, empty states, i18n text overflow, edge cases) → **`polish`**.

### 2.2 [Nutlope/hallmark](https://github.com/Nutlope/hallmark/tree/04977e15f3dfd6ee4b74c887dac3eb52665d6c92) (MIT) — Greenfield Landing & Marketing Pages
- Enforces 16 non-waivable **Floor** rules (`:root` tokens, no `transition: all`, no purple-blue gradients, no cards-in-cards, no tracked uppercase eyebrows, **zero invented metrics/testimonials/logos**) → asks once for real materials → deals from 50 themes → **Hero First** (builds nav + hero only, runs `sloplint.mjs --render --stage hero` + fresh-context hero review before building below the fold) → multi-width `sloplint.mjs --render` sweep.

### 2.3 [alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design/tree/186aea4961e30b8104580717fddaa034828336b8) (MIT) — 3-Direction Visual Comps & Multi-Media
- Verifies product facts & official brand logos first → **3-Direction Comp Gate** (brainstorms 6 candidates, renders the 3 most distinct as real visual drafts with screenshots so users never pick styles blindly) → `polish.py shot` per-screen visual inspection across web, mobile prototypes, PPTX decks, and social graphics.

### 2.4 [anthropics/skills](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070) (Standalone Apache-2.0 Subdirectories)
- [`skills/frontend-design`](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/frontend-design) calibrates against common LLM visual tells (`#F4F1EA` cream + `#D97757` terracotta + single italic word headings); [`skills/webapp-testing`](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/webapp-testing) manages multi-server lifecycles via `with_server.py` for Playwright `networkidle` verification.

---

## 3. Anti-Slop Quality Contracts, Minimalism & Browser QA

### 3.1 [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/abeb209c43eb9fff62ab078d48c16d8d11d6257c) (MIT)
- **[`constraint-driven-development`](https://github.com/addyosmani/agent-skills/blob/abeb209c43eb9fff62ab078d48c16d8d11d6257c/skills/constraint-driven-development/SKILL.md)**: Establishes `CONSTRAINTS.md` (Floor + command-backed numeric gates + **Ratchets** that lock current coverage/bundle size against regression), splits `check:fast` (<5s) / `check:task` (<90s) / `check:full` (CI), and guards the bar against 5 weakening moves.
- **[`doubt-driven-development`](https://github.com/addyosmani/agent-skills/blob/abeb209c43eb9fff62ab078d48c16d8d11d6257c/skills/doubt-driven-development/SKILL.md)**: In-flight adversarial review (`CLAIM → EXTRACT minimal ARTIFACT + CONTRACT stripped of author reasoning → adversarial DOUBT → RECONCILE → STOP ≤ 3 cycles`).

### 3.2 [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail/tree/c01848810e995f356b91dfcf5d1d24fa8c5dda67) (MIT)
- **6-Step Subtraction Funnel**: ① Does it need to exist? → ② Already in codebase? → ③ Stdlib/platform native? → ④ Installed dependency? → ⑤ Clear one-liner? → ⑥ Minimum working diff — while **never** cutting boundary validation, data-loss error handling, security, or accessibility.

### 3.3 [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195) (MIT) & [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/tree/0352f7cf2ca479365503629f964d7b67432e6375) (MIT)
- Surgically takes [`verification-before-completion`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/verification-before-completion/SKILL.md) (`NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE`) and [`ce-dogfood`](https://github.com/EveryInc/compound-engineering-plugin/blob/0352f7cf2ca479365503629f964d7b67432e6375/skills/ce-dogfood/SKILL.md) (diff-scoped real-browser QA where a green browser over a red test suite remains `Not Ready`).

---

## 4. Solo Monetization, Real-Payment Go-Live & Growth (Stages 1, 7 & 8)

### 4.1 [whawkinsiv/solo-founder-skills](https://github.com/whawkinsiv/solo-founder-skills/tree/aae41a9810ff9e99c0187535963894db2c9778f2) (MIT)
- **Stage 1**: [`is-this-an-app`](https://github.com/whawkinsiv/solo-founder-skills/blob/aae41a9810ff9e99c0187535963894db2c9778f2/skills/is-this-an-app/SKILL.md) (14-dimension form matrix) + `validate` + `pricing`.
- **Stage 7**: [`go-live`](https://github.com/whawkinsiv/solo-founder-skills/blob/aae41a9810ff9e99c0187535963894db2c9778f2/skills/go-live/SKILL.md) + `secure` (incognito stranger test, automated smoke test, **1 real card payment + refund**, **2-account data isolation**, HTTPS, **backup restored once to a test copy**, <5-min rollback).
- **Stage 8**: [`first-customers`](https://github.com/whawkinsiv/solo-founder-skills/blob/aae41a9810ff9e99c0187535963894db2c9778f2/skills/first-customers/SKILL.md) manual playbook for landing your first 10 paying users.

### 4.2 [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/47035bbd89c1b472dc54c011189d234d68e9c234) (MIT)
- Anchors [`product-marketing`](https://github.com/coreyhaines31/marketingskills/blob/47035bbd89c1b472dc54c011189d234d68e9c234/skills/product-marketing/SKILL.md) (`.agents/product-marketing.md` foundation) → `copywriting` + `cro` + `ai-seo` + `launch` to convert traffic into revenue after deployment.
