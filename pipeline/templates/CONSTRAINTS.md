# Constraints

Last reviewed: 2026-12-30 by @owner

## Floor (always enforced on every diff, zero setup required)

- No new suppression comments: `@ts-ignore`, `@ts-nocheck`, `eslint-disable`, `biome-ignore`, `# noqa`, `# type: ignore`
- No unimplemented stubs: `throw new Error("Not implemented")`, `NotImplementedError`, empty `catch {}`, `TODO` in shipped paths
- No skipped, `.only`-focused, or deleted tests; no net assertion drop in existing test files
- No secrets or credentials in source, config, or logs
- Every completed code/project change must append a timestamped chronological entry to `DevNote/YYYY-MM-DD.md` (or `DevNote/YYYY-MM-DD-<slug>.md` in parallel worktrees)
- This file, lint configs, CI workflows, and Stop hooks must never be weakened to make a change pass

## Enforced with numbers

| Dimension | Rule | Checked by | Runs at |
|-----------|------|------------|---------|
| Floor Guard | Zero anti-slop diff violations | `python3 scripts/floor_and_diff_guard.py --base main` | every task end, CI |
| Types | Zero type errors | `npm run typecheck` | every edit |
| Lint | Zero lint errors | `npm run lint` | every edit |
| Secrets | Zero leaked credentials | `gitleaks dir . --redact --no-banner` | task end, CI |
| Tests | 0 failures; changed seams covered | `npm test` | task end, CI |
| Accessibility | Zero critical or serious violations | `impeccable audit` / `axe` | preview deploy |

## Measured, not yet enforced (Ratchets — hold the line, never regress)

| Metric | Today | Direction |
|--------|-------|-----------|
| Test suite pass count | record baseline | must not fall |
| Main bundle size | record baseline | must not grow |

## Exceptions (must carry owner + 90-day max expiry)

| ID | Rule | Path | Reason | Owner | Expires |
|----|------|------|--------|-------|---------|
