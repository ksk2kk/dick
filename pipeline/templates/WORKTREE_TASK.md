# Worktree Slice & Handoff Card

- **Single Source of Truth**: `<Issue URL or Ticket file path>`
- **Assigned Agent / Worktree Path / Branch**: `<agent-name> / ../wt-<slug> / feat/<slug>`
- **Allowed Files / Modules**: `<explicit allowlist>`
- **Off-Limits Shared Boundaries**: `DB migrations / shared UI primitives / global auth / CONSTRAINTS.md / CI configs`
- **Isolated Runtime Environment**: `PORT=<3101>  DATABASE_URL=<isolated test DB>`
- **Commit Rule**: Commit only to `feat/<slug>`; **never auto-merge or push to `main`**
- **Chronological DevNote**: Record completed work in `DevNote/YYYY-MM-DD-<slug>.md` (date-prefixed to avoid parallel merge conflicts while enforcing daily chronological tracking)

## Objectives & Public Seam Acceptance
- [ ] Slice 1 → Verification:
- [ ] Slice 2 → Verification:
- **Mandatory Verification Command**: `npm run typecheck && npm run lint && npm test && python3 scripts/floor_and_diff_guard.py --base main`

## Loop Circuit Breaker
- Independent review (two-axis + optional cross-model) capped at **2 rounds**; escalate to human on 3rd recurrence.

## Handoff Summary (4–6 concise lines upon completion or block)
- **Changes Made**:
- **Fresh Verification Commands & Exit Codes**:
- **Unfinished / `UNKNOWN` Items**:
- **Decisions Needed from Human**:
