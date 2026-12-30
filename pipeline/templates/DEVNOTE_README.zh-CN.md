# DevNote — 按日期时间排序的每日开发日志

每次完成功能切片、Bug 修复、重构或部署上线后，Agent **必须**在项目根目录 `DevNote/YYYY-MM-DD.md` 中按时间顺序追加当日记录（多 Agent 并行跑 Git Worktree 时可写 `DevNote/YYYY-MM-DD-<分支名>.md` 以避免合并冲突，合入后再归档或保持日期前缀排序）。

> **确定性硬门禁强制执行**：只要本次 Diff 修改了业务或项目文件但未更新 `DevNote/YYYY-MM-DD*.md`，`scripts/floor_and_diff_guard.py` 与 `scripts/stop_hook.sh` 将直接报 `[BLOCK] missing-devnote-entry` 并以退出码阻断结束。

## 每日日志格式规范（`DevNote/YYYY-MM-DD.md`）

```markdown
# 2026-12-30

### 16:20 — <一句话改动标题>（`<分支名或模块范围>`）
- **完成了什么**：
  - <本次交付的具体功能、接口、界面或修复根因>
- **关键决策与取舍**：
  - <为什么选方案 X 而非 Y；明确跳过了什么非必要项>
- **真实验证证据**：
  - `<实际执行的验证命令>` -> `exit 0`（<测试通过数或结果摘要>）
- **遗留与下一步**：
  - <未完成项、待人工拍板项或 `无`>
```
