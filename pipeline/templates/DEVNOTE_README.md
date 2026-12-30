# DevNote — Chronological Daily Engineering Log

Every completed development session, vertical slice, bug fix, or deployment **must** append a timestamped entry to `DevNote/YYYY-MM-DD.md` (or `DevNote/YYYY-MM-DD-<branch-slug>.md` when running parallel Git Worktrees to avoid merge conflicts).

> **Enforced Mechanically**: `scripts/floor_and_diff_guard.py` and `scripts/stop_hook.sh` block completion claims (`[BLOCK] missing-devnote-entry`) whenever project files change without a corresponding `DevNote/YYYY-MM-DD*.md` update.

## File & Entry Format (`DevNote/YYYY-MM-DD.md`)

```markdown
# 2026-12-30

### 16:20 — <Short Imperative Title> (`<branch or commit-scope>`)
- **What Changed**:
  - <Concrete behavior, endpoint, UI surface, or fix delivered>
- **Key Decisions / Trade-offs**:
  - <Why approach X was chosen over Y; what was intentionally skipped>
- **Verification Evidence**:
  - `<command run>` -> `exit 0` (<pass counts / summary>)
- **Next / Open Items**:
  - <Remaining risks, follow-up tickets, or `NONE`>
```
