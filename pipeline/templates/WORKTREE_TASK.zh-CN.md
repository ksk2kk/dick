# Worktree 子任务与交接卡

- **唯一任务来源**：`<Issue 编号或 Ticket 文件路径>`
- **负责 Agent / Worktree 路径 / 分支名**：`<agent-name> / ../wt-<slug> / feat/<slug>`
- **允许修改的文件或目录**：`<精确列表>`
- **严禁触碰的共享边界**：`数据库迁移目录 / 公共基础组件 / 全局鉴权 / CONSTRAINTS.md / CI 配置`
- **本 Worktree 独立运行环境**：`PORT=<3101>  DATABASE_URL=<独立测试库>`
- **提交规则**：仅提交到本分支 `feat/<slug>`，**严禁合并或推送到 `main`**
- **每日开发日志（DevNote）**：完工时写入 `DevNote/YYYY-MM-DD-<slug>.md`（保持日期前缀按时间归档，同时避免多分支写同一文件冲突）

## 目标与公共接缝（Seam）验收
- [ ] 需求切片 1 → 验证方式：
- [ ] 需求切片 2 → 验证方式：
- **必跑验收命令**：`npm run typecheck && npm run lint && npm test && python3 scripts/floor_and_diff_guard.py --base main`

## 循环熔断上限
- 独立审查（双轴 + Codex 跨厂商）最多 **2 轮**；第 3 次同类分歧立即停手写入下方「待人工拍板」。

## 交接记录（完工或熔断时必填，保持 4–6 行极简）
- **实际改动摘要**：
- **本轮新鲜验证命令与退出码**：
- **未完成项 / `UNKNOWN`**：
- **待人工拍板项**：
