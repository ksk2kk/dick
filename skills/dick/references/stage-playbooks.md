**English** · [简体中文](./stage-playbooks.zh-CN.md)

# `/dick` Stage 1→8 Deliverable Templates (On-Demand Reference)

These 4 checkpoint templates match the mechanical checks in `dick_state.py advance`. Read only the template needed for your current stage.

---

## Stage 1 Deliverable: `.dick/01-product-brief.md`

```markdown
# Product Form & Monetization Brief

- **Raw Idea**:
- **Paying Customer & #1 Painful Job**:
- **14-Dimension Matrix Form Verdict**: <Lean Web App / Mini-Program / Browser Extension / CLI / Agent Skill / Automation> (key dimension drivers)
- **Day-1 Pricing & Payment Channel**: <$X/mo Subscription | $X One-Time | Usage Credit> · <Stripe / Paddle / App Store IAP / WeChat-Alipay>
- **Single Core Monetizable Loop (In-Scope MVP)**:
- **Cut $0 Vanity Features (Out of Scope)**:
  - Cut 1:
  - Cut 2:
```

---

## Stage 6 Deliverable: `.dick/06-dogfood-report.md`

```markdown
# Anti-AI-Slop UI & Real-Browser Dogfood Report

- **Deterministic UI Check & Verdict**: <impeccable audit/harden or hallmark sloplint --render, 0 FAIL>
- **Multi-Width & 5-State Verification**:
  - [x] Desktop (1280/1440) & Mobile (375/390) zero horizontal overflow
  - [x] Loading / Empty / Error / Long-text overflow / Keyboard `:focus-visible` states verified
  - [x] 0 fabricated testimonials, 0 invented metrics, 0 fake logo walls, 0 un-wired dead buttons
- **Real-Browser End-to-End Matrix**:
  | Scenario | Journey | Result (Pass/Fixed) | Screenshot / Evidence |
  |---|---|---|---|
  | 1. Stranger landing comprehension & sign-up | | Pass | |
  | 2. Core value action end-to-end | | Pass | |
  | 3. Paywall / checkout trigger | | Pass | |
- **Simultaneous Automated Test Suite Output**: `<exact command & N/N Pass result>`
```

---

## Stage 7 Deliverable: `.dick/07-ship-gate.md`

> Note: Write `VERDICT: GO` only after zero P0 issues remain (`dick_state.py` enforces this string mechanically).

```markdown
# Pre-Prod Two-Axis Review + Red/Blue Audit + Go-Live Payment Gate

- **Base Branch & Pinned HEAD SHA**: `<git rev-parse HEAD>`

## 1. Two-Axis Blind Review (Standards + Spec) & Cross-Model Check
- **Standards Axis**: <0 blocking violations>
- **Spec Axis Line-by-Line**: <100% requirements met, 0 missing, 0 scope creep>
- **Cross-Vendor Diff Audit (if run)**: <rounds <= 2, outcome>

## 2. `real ship` Red / Blue Gate
- **Red Team (financial loss / auth bypass / injection / races / deleted invariants)**: <0 P0>
- **Blue Team (fail-fast config / forward-compatible migration / timeouts / probes)**: <Pass>
- **Under-5-Minute Rollback Command**: `<exact executable rollback command>`
- **Automated Backup & Test-Restore Proof**: `<timestamp & restore verification result>`

## 3. `go-live` Commercial Showstoppers
- [x] Stranger completes core flow in a fresh incognito window
- [x] One automated smoke test committed and green
- [x] Real payment made with a real card and refunded successfully
- [x] Two independent accounts (A vs. B) verified strictly isolated (zero cross-tenant read/write)
- [x] Production custom-domain HTTPS, error tracking, and uptime alert verified

VERDICT: GO
```

---

## Stage 8 Deliverable: `.dick/08-money-playbook.md`

```markdown
# First-Week Revenue & First 10 Paying Customers Playbook

## 1. Live Funnel & 3 Core Revenue Metrics
- **Tracked**: Visits · Sign-ups / Purchases · Acquisition Source (Referrer / UTM)
- **Landing & Paywall CRO / AI-SEO**: Title, Meta, OG image, JSON-LD Schema, and CTA aligned with `.agents/product-marketing.md`

## 2. Manual First-10-Customers Outreach Plan (`first-customers`)
- **Top 3 High-Intent Communities / Channels**:
  1.
  2.
  3.
- **Ready-to-Send Direct Outreach / Launch Post Copy**:
  > <zero-fluff copy anchored to the single painful problem and concrete outcome>
- **Launch & Directory Submission Checklist**:

## 3. Week-1 Daily Cadence & Anti-Rot Hygiene
- **Check Daily (Week 1)**: New error logs, sign-up/payment completion rate, uptime status
- **Long-Term Anti-Rot**: Weekly `real audit`; any bug class seen twice becomes a `CONSTRAINTS.md` script/lint rule; keep root `AGENTS.md` <= 150 lines.
```
