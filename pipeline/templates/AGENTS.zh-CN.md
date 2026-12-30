# AGENTS.md

> 根文件保持 ≤ 120 行薄路由索引。阅读 `CONSTRAINTS.md` 与 `GLOSSARY.md`（若存在）后再动手。

## 1. 核心验证命令（开工前确认全部可执行）
- 安装依赖：`npm install`（按项目栈替换）
- 类型检查：`npm run typecheck`
- 代码规范：`npm run lint`
- 单元/集成测试：`npm test`
- 反偷懒 Diff 门禁：`python3 scripts/floor_and_diff_guard.py --base main`

## 2. 完成铁律（NO COMPLETION CLAIMS WITHOUT FRESH EVIDENCE）
- 声明“已完成 / 已修好 / 可以上线”前，**必须在当前回合重新跑完上述验证命令并贴出真实退出码与输出**。“Should work now / 应该好了”一律视为未完成。
- 逐条核对本次任务的 Spec / Ticket，如实列出未完成项与 `UNKNOWN` 项。
- 修 Bug 必须补公共接口层（Seam）的回归测试，并满足 **Red-Green-Revert**：带修复通过 → 撤掉修复必失败 → 恢复修复通过（`bash scripts/verify_regression.sh`）。
- **强制每日开发日志（`/DevNote`）**：每次开发、修 Bug 或切片完成后，**必须**在根目录 `DevNote/YYYY-MM-DD.md`（并行 Worktree 可用 `DevNote/YYYY-MM-DD-<分支>.md`）按时间顺序追加 `### HH:MM — <标题>` 记录（完成了什么、关键取舍、验证命令与退出码、下一步）。未更新 `DevNote/` 将被 `floor_and_diff_guard.py` 直接拦截。

## 3. 编码极简顺序（Ponytail + Real）
1. 先问：这东西真需要存在吗？
2. 仓库里已有 helper / 组件 / 模式吗？照既有惯例复用。
3. 标准库或浏览器原生能力能做吗？
4. 已安装的依赖能做吗？绝不为几行逻辑引入新包。
5. 最后才写最小可工作代码。**绝不因此省掉信任边界校验、防丢数错误处理、幂等防重放、安全与可访问性。**
6. 触碰高耦合、无测试、改错会炸穿调用链的祖传代码时，幂等更新根目录 `SHIT.md`。

## 4. 严禁偷偷降低检查标准
- 严禁为凑绿灯新增 `@ts-ignore`、`eslint-disable`、`# noqa`、`.skip`、`.only`，严禁删除既有测试或断言，严禁放宽 `CONSTRAINTS.md`、lint 或 CI 配置。确需调整须先停下等人工确认。

## 5. 前端铁律
- 先读 `docs/FRONTEND_BRIEF.md`：只用真实素材与参考图，严禁编造客户评价、数字与假 Logo 墙。
- 先做全量交互盘点表（本期不做的按钮直接隐藏，严禁留假按钮上线）；新页面先做首屏截图确认，再铺整页。
- 交付前必须在真实浏览器检查多屏幕宽度及 5 态（加载中、空数据、错误、长文本溢出、键盘焦点），并跑确定性 UI 检查（`impeccable` 或 `sloplint --render`）。
