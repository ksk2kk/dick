# AGENTS.md

> Keep this root file ≤ 120 lines as a lean routing index. Read `CONSTRAINTS.md` and `GLOSSARY.md` (if present) before editing code.

## 1. Core Verification Commands (verify each runs before coding)
- Install: `npm install` (replace per stack)
- Typecheck: `npm run typecheck`
- Lint: `npm run lint`
- Tests: `npm test`
- Anti-Slop Diff Guard: `python3 scripts/floor_and_diff_guard.py --base main`

## 2. Completion Iron Law (NO COMPLETION CLAIMS WITHOUT FRESH EVIDENCE)
- Before claiming work is "done", "fixed", or "ready", you **must run the verification commands above in the current turn and include the real exit codes and output**. Phrases like "should work now" or "I'm confident" do not count.
- Reconcile line-by-line against the task's Spec / Ticket and explicitly list any unfinished or `UNKNOWN` items.
- Every bug fix requires a regression test at a public seam proven via **Red-Green-Revert**: passes with fix → **must fail** when fix is reverted → passes when restored (`bash scripts/verify_regression.sh`).
- **Mandatory Chronological `/DevNote` Log**: Upon finishing every development task, slice, or bug fix, append a timestamped entry (`### HH:MM — <Title>`) to `DevNote/YYYY-MM-DD.md` (or `DevNote/YYYY-MM-DD-<slug>.md` in parallel worktrees) recording what changed, key decisions, verification commands/exit codes, and open items. `floor_and_diff_guard.py` blocks completion if `DevNote/` is not updated.

## 3. Minimal Coding Funnel (Ponytail + Real)
1. Does it need to exist at all?
2. Does a helper, component, or pattern already exist in this codebase? Reuse it.
3. Can standard library or native browser/platform features do it?
4. Can an already-installed dependency do it? Never add a package for a few lines of code.
5. Write the smallest working diff. **Never cut trust-boundary validation, data-loss error handling, idempotency keys, security, or accessibility.**
6. When touching fragile, tightly-coupled legacy code with hidden blast radius, idempotently document it in `SHIT.md`.

## 4. Never Weaken the Quality Bar
- Never add `@ts-ignore`, `eslint-disable`, `# noqa`, `.skip`, or `.only`, delete tests or assertions, or loosen `CONSTRAINTS.md`, lint, or CI configs just to get a green build. Escalate to a human if a check genuinely needs changing.

## 5. Frontend Discipline
- Read `docs/FRONTEND_BRIEF.md` first: use real brand assets and reference screenshots; never invent testimonials, metrics, or fake logo walls.
- Complete the full UI interaction 5-state table up front (hide out-of-scope buttons; never ship dead buttons). Build and review the Hero screenshot before expanding full pages.
- Verify in a real browser across multiple viewport widths and all 5 states (loading, empty, error, long-text overflow, keyboard focus), and run deterministic UI checks (`impeccable` or `sloplint --render`).
