**English** · [简体中文](./02-pipeline-guide.zh-CN.md)

# `/dick` Super-Skill: 1-to-8 Idea-to-Money Pipeline Manual

> **How It Works**: You type **`/dick <one-line idea>`**. Your coding agent loads only [`skills/dick/SKILL.md`](../skills/dick/SKILL.md), while [`dick_state.py`](../skills/dick/scripts/dick_state.py) reads [`upstream.lock.json`](../upstream.lock.json) to **progressively load** only the 1–3 anchored upstream `SKILL.md` files required at the active stage — keeping your context razor-sharp, pausing at **at most 4 human decision checkpoints**, and enforcing deterministic exit-code gates all the way to live revenue.

---

## End-to-End 1→8 Architecture Flowchart

```mermaid
flowchart TD
    IN["User Prompt: /dick + Raw Idea"] --> S1

    S1["Stage 1 · Idea Triage, Monetization & Form<br/>whawkinsiv/solo-founder-skills: is-this-an-app + validate + pricing"]
    S2["Stage 2 · Grilling, Domain Model, Spec & Constraints<br/>mattpocock/skills + Fission-AI/OpenSpec + addyosmani/agent-skills + ksk2kk/real"]
    S3["Stage 3 · Visual Direction, Real Assets & Hero Review<br/>Nutlope/hallmark | alchaincyf/huashu-design | pbakaus/impeccable"]
    S4["Stage 4 · Minimal Coding, Public-Seam TDD & Parallel Build<br/>DietrichGebert/ponytail + mattpocock/tdd + addyosmani/doubt-driven-development"]
    S5["Stage 5 · Deterministic Anti-Slop Hard Gate (Zero-LLM Exit Code)<br/>obra/superpowers: verification-before-completion + floor_and_diff_guard.py"]
    S6["Stage 6 · Anti-AI-Slop UI Hardening & Real-Browser Dogfooding<br/>pbakaus/impeccable + EveryInc/compound-engineering-plugin: ce-dogfood"]
    S7["Stage 7 · Two-Axis Blind Review, Red/Blue & Real-Card Go-Live<br/>mattpocock/code-review + ksk2kk/real ship + solo-founder-skills/go-live"]
    S8["Stage 8 · Monetization Loop: Positioning, CRO & First 10 Customers<br/>coreyhaines31/marketingskills + solo-founder-skills/first-customers"]

    S1 -->|"⏸ Checkpoint #1: Approve Form & Pricing<br/>.dick/01-product-brief.md"| S2
    S2 -->|"⏸ Checkpoint #2: Approve Arch, Seams & Tickets<br/>AGENTS.md + CONSTRAINTS.md + docs/SPEC.md"| S3
    S2 -->|"CLI/Backend (--skip-ui)"| S4
    S3 -->|"⏸ Checkpoint #3: Approve Rendered Hero Screenshot<br/>docs/FRONTEND_BRIEF.md"| S4
    S4 -->|"Auto-Advance"| S5
    S5 -->|"floor_and_diff_guard.py exit 0"| S6
    S5 -->|"CLI/Backend (--skip-ui)"| S7
    S6 -->|"Browser + Test Suite Both Green<br/>.dick/06-dogfood-report.md"| S7
    S7 -->|"⏸ Checkpoint #4: VERDICT: GO + Real Payment & Refund<br/>.dick/07-ship-gate.md"| S8
    S8 -->|"Live Funnel + .dick/08-money-playbook.md"| OUT["First 10 Paying Customers + Weekly real audit"]
```

---

## Stage-by-Stage Execution Guide

### Stage 1: Idea Triage, Monetization & Product Form Decision
- **GitHub Anchor**: [whawkinsiv/solo-founder-skills](https://github.com/whawkinsiv/solo-founder-skills/tree/aae41a9810ff9e99c0187535963894db2c9778f2) (`is-this-an-app` · `validate` · `pricing`)
- **What the Agent Does**:
  1. Evaluates the idea on the 14-dimension weighted matrix to pick the lightest viable form (**Web App, Mini-Program, Browser Extension, CLI, Agent Skill, or Automation**).
  2. Asks **≤4 business decisions** in one turn, each with `➡️ Recommended: ...`: ① Who pays & #1 painful problem? ② Best product form? ③ First-dollar pricing & payment rail (Stripe / Paddle / IAP / WeChat-Alipay)? ④ Which **\$0 vanity features are cut** to ship 1 core monetizable loop?
- **Mechanical Gate**: `.dick/01-product-brief.md` must exist before `dick_state.py advance --stage 1` unlocks Stage 2.

### Stage 2: Design-Tree Grilling, Domain Modeling, Spec & Quality Constraints
- **GitHub Anchors**: [mattpocock/skills](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581) (`grill-with-docs` · `to-spec` · `to-tickets`) · [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec/tree/7c853de78c51fc31a2728296f38eae754b9798d5) (brownfield `openspec-propose`) · [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/abeb209c43eb9fff62ab078d48c16d8d11d6257c) (`constraint-driven-development`) · [ksk2kk/real](https://github.com/ksk2kk/real/tree/298b343b8433e1c0cf85ee1a5a4ddd8f67672fff)
- **What the Agent Does**:
  1. Walks the architectural design-tree frontier, capturing canonical vocabulary in `GLOSSARY.md` and irreversible trade-offs in `docs/adr/`.
  2. Writes `docs/SPEC.md` **locking the highest-level Public Test Seams** and creates vertical tracer-bullet tickets under `.dick/tickets/`.
  3. Runs `dick-pipe bootstrap <project> --with-claude-hook` to install `AGENTS.md` (≤120 lines), `CLAUDE.md`, `CONSTRAINTS.md`, and the 4 deterministic gate scripts.
- **Mechanical Gate**: `dick_state.py advance --stage 2` verifies `AGENTS.md`, `CONSTRAINTS.md`, and `docs/SPEC.md`.

### Stage 3: Visual Direction, Real Material & Hero Review (`--skip-ui` auto-skips)
- **GitHub Anchors (pick one)**: [Nutlope/hallmark](https://github.com/Nutlope/hallmark/tree/04977e15f3dfd6ee4b74c887dac3eb52665d6c92) (new landing sites) | [alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design/tree/186aea4961e30b8104580717fddaa034828336b8) (3-direction comps & multi-media) | [pbakaus/impeccable](https://github.com/pbakaus/impeccable/tree/98b3a9d307d5e2477bac5fba66b557c8728bf3ad) (existing UI & dashboards)
- **What the Agent Does**:
  1. Populates `docs/FRONTEND_BRIEF.md` with real assets, real product UI references, and a **full 5-state UI interaction table** (hiding deferred buttons so zero dead buttons ship).
  2. Renders and screenshots **Hero first** (or 3 distinct visual directions) for your visual approval before building the rest of the UI.
- **Mechanical Gate**: `docs/FRONTEND_BRIEF.md` saved and rendered Hero approved.

### Stage 4: Minimal Coding, Public-Seam TDD & Parallel Worktree Construction
- **GitHub Anchors**: [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail/tree/c01848810e995f356b91dfcf5d1d24fa8c5dda67) · [mattpocock/skills](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581) (`implement` · `tdd`) · [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/abeb209c43eb9fff62ab078d48c16d8d11d6257c) (`doubt-driven-development`)
- **What the Agent Does**:
  1. Passes every edit through `ponytail`'s 6-step subtraction funnel without cutting boundary validation, payment idempotency, error handling, security, or accessibility.
  2. Executes vertical-slice `Red → Green` strictly at agreed Public Seams; stress-tests high-stakes auth/payment/concurrency decisions via fresh-context adversarial doubt review (≤3 cycles); integrates parallel worktrees sequentially via `worktree_merge_verify.py`.
  3. **Chronological `/DevNote` Logging**: Appends a timestamped entry (`### HH:MM — <Title>`) to `DevNote/YYYY-MM-DD.md` (or `DevNote/YYYY-MM-DD-<slug>.md` in parallel worktrees) documenting what changed, trade-offs, verification exit codes, and next items (`floor_and_diff_guard.py` blocks Stage 5 if omitted).
- **Transition**: Auto-advances directly into Stage 5.

### Stage 5: Deterministic Anti-Slop Hard Gate
- **GitHub Anchor**: [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195) (`verification-before-completion`) + [`floor_and_diff_guard.py`](../pipeline/gates/floor_and_diff_guard.py) & [`verify_regression.sh`](../pipeline/gates/verify_regression.sh)
- **What the Agent Does**: Runs fresh `typecheck + lint + test + build` + `dick-pipe gate`, plus Red-Green-Revert proof on bug fixes.
- **Mechanical Gate**: `dick_state.py advance --stage 5` re-executes `floor_and_diff_guard.py` internally and blocks on any non-zero exit code.

### Stage 6: Anti-AI-Slop UI Hardening & Real-Browser Dogfooding
- **GitHub Anchors**: [pbakaus/impeccable](https://github.com/pbakaus/impeccable/tree/98b3a9d307d5e2477bac5fba66b557c8728bf3ad) · [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/tree/0352f7cf2ca479365503629f964d7b67432e6375) (`ce-dogfood`) · [anthropics/skills](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/webapp-testing) (`webapp-testing`)
- **What the Agent Does**: Clears deterministic UI & a11y checks, hardens all 5 UI states, drives a real browser end-to-end across `visit → sign up → core action → checkout`, and saves `.dick/06-dogfood-report.md`.
- **Mechanical Gate**: Both real-browser matrix and automated test suite green; auto-advances to Stage 7.

### Stage 7: Two-Axis Blind Review, Red/Blue Gate & Real-Card Go-Live Check
- **GitHub Anchors**: [mattpocock/skills](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581) (`code-review`) · [ksk2kk/real](https://github.com/ksk2kk/real/tree/298b343b8433e1c0cf85ee1a5a4ddd8f67672fff) (`real ship`) · [whawkinsiv/solo-founder-skills](https://github.com/whawkinsiv/solo-founder-skills/tree/aae41a9810ff9e99c0187535963894db2c9778f2) (`go-live` · `secure`)
- **What the Agent Does**: Parallel Standards + Spec blind review → `real ship` Red/Blue audit (<5-min rollback + tested backup restore) → `go-live` showstoppers (incognito stranger test, **1 real card payment + refund**, **Account A vs. B data isolation**, HTTPS) → `.dick/07-ship-gate.md`.
- **Mechanical Gate**: `.dick/07-ship-gate.md` must contain `VERDICT: GO`.

### Stage 8: Monetization Loop: Positioning, CRO & First 10 Paying Customers
- **GitHub Anchors**: [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/47035bbd89c1b472dc54c011189d234d68e9c234) (`product-marketing` · `copywriting` · `cro` · `ai-seo` · `launch`) · [whawkinsiv/solo-founder-skills](https://github.com/whawkinsiv/solo-founder-skills/tree/aae41a9810ff9e99c0187535963894db2c9778f2) (`first-customers`)
- **What the Agent Does**: Generates `.agents/product-marketing.md`, wires the 3 core revenue metrics & SEO/CRO funnel, and delivers `.dick/08-money-playbook.md` (top 3 target communities, ready-to-send outreach & launch copy, directory checklist, and weekly `real audit` schedule).
