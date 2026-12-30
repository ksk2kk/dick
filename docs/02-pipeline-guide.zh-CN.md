[English](./02-pipeline-guide.md) · **简体中文**

# `/dick` 超级 Skill：从想法到挣钱的 1→8 全自动串联手册

> **核心机制**：用户只输入 **`/dick <一句话想法>`**。Agent 仅挂载唯一总控 [`skills/dick/SKILL.md`](../skills/dick/SKILL.md)，由确定性状态机 [`dick_state.py`](../skills/dick/scripts/dick_state.py) 读取 [`upstream.lock.json`](../upstream.lock.json)，在每个阶段**渐进式按需引用**本地已同步的上游开源 `SKILL.md`（及对应 GitHub Commit 锚定链接）——平时零上下文污染，全程只停 **4 次人类拍板点**，其余环节靠退出码自动闯关直达收钱。

---

## 全链路 1→8 自动调度图

```mermaid
flowchart TD
    IN["用户输入：/dick + 一句话想法"] --> S1

    S1["Stage 1 · 意图诊断、商业变现与形态裁决<br/>whawkinsiv/solo-founder-skills: is-this-an-app + validate + pricing"]
    S2["Stage 2 · 架构拷问、领域建模、Spec 与约束底座<br/>mattpocock/skills + Fission-AI/OpenSpec + addyosmani/agent-skills + ksk2kk/real"]
    S3["Stage 3 · 前端定向、真素材盘点与首屏冷审<br/>Nutlope/hallmark | alchaincyf/huashu-design | pbakaus/impeccable"]
    S4["Stage 4 · 极简架构编码、公共接缝 TDD 与并行建造<br/>DietrichGebert/ponytail + mattpocock/tdd + addyosmani/doubt-driven-development"]
    S5["Stage 5 · 确定性反偷懒硬拦截（零 LLM 退出码审判）<br/>obra/superpowers: verification-before-completion + floor_and_diff_guard.py"]
    S6["Stage 6 · 前端反 AI 味精修与真浏览器狗粮验收<br/>pbakaus/impeccable + EveryInc/compound-engineering-plugin: ce-dogfood"]
    S7["Stage 7 · 双轴盲审、红蓝对抗与真卡收款上线门禁<br/>mattpocock/code-review + ksk2kk/real ship + solo-founder-skills/go-live"]
    S8["Stage 8 · 赚钱闭环：产品定位、CRO转化与前 10 个付费客户<br/>coreyhaines31/marketingskills + solo-founder-skills/first-customers"]

    S1 -->|"⏸ 暂停点 #1: 拍板形态与怎么收钱<br/>.dick/01-product-brief.md"| S2
    S2 -->|"⏸ 暂停点 #2: 确认架构/Seams/切片<br/>AGENTS.md + CONSTRAINTS.md + docs/SPEC.md"| S3
    S2 -->|"纯后端/CLI (--skip-ui)"| S4
    S3 -->|"⏸ 暂停点 #3: 首屏/3方向真稿截图拍板<br/>docs/FRONTEND_BRIEF.md"| S4
    S4 -->|"自动直通"| S5
    S5 -->|"floor_and_diff_guard.py exit 0 自动直通"| S6
    S5 -->|"纯后端/CLI (--skip-ui)"| S7
    S6 -->|"真浏览器 + 单测双绿自动直通<br/>.dick/06-dogfood-report.md"| S7
    S7 -->|"⏸ 暂停点 #4: VERDICT: GO + 真卡首单支付退款实测<br/>.dick/07-ship-gate.md"| S8
    S8 -->|"交付线上收款产品 + .dick/08-money-playbook.md"| OUT["首周拿前 10 单 + 每周 real audit 抗腐化"]
```

---

## Stage 1 → Stage 8 详细运转说明

### Stage 1：意图诊断、商业变现与产品形态裁决
- **GitHub 上游锚点**：[whawkinsiv/solo-founder-skills](https://github.com/whawkinsiv/solo-founder-skills/tree/aae41a9810ff9e99c0187535963894db2c9778f2)（`is-this-an-app` · `validate` · `pricing`）
- **Agent 自动动作**：
  1. 跑 14 维权重矩阵判断你的想法该做成 **Web 应用、小程序、浏览器插件、CLI、还是 Agent Skill / 自动化脚本**（防止盲目把轻量工具做成重型 SaaS）。
  2. 一次只问 **≤4 个核心商业决策**，且**每问必附 `➡️ 推荐方案`**（回一句“按推荐走”即可拍板）：① 谁掏钱买单 & 最痛的单一场景？② 推荐承载形态？③ 第一笔钱怎么收（买断/订阅/按量 + Stripe/Paddle/微信支付宝/IAP）？④ 本期**砍掉哪些 \$0 虚荣副功能**，只留哪 1 个核心赚钱闭环？
- **确定性门禁**：生成 `.dick/01-product-brief.md` 后，`dick_state.py advance --stage 1` 放行。

### Stage 2：深度拷问、领域建模、架构 Spec 与量化约束底座
- **GitHub 上游锚点**：[mattpocock/skills](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581)（`grill-with-docs` · `to-spec` · `to-tickets`）· [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec/tree/7c853de78c51fc31a2728296f38eae754b9798d5)（存量仓二选一 `openspec-propose`）· [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/abeb209c43eb9fff62ab078d48c16d8d11d6257c)（`constraint-driven-development`）· [ksk2kk/real](https://github.com/ksk2kk/real/tree/298b343b8433e1c0cf85ee1a5a4ddd8f67672fff)
- **Agent 自动动作**：
  1. Frontier 决策树逐轮追问架构细节，写定 `GLOSSARY.md` 与 `docs/adr/`。
  2. 产出 `docs/SPEC.md`，**预锁定最高层公共测试接缝（Public Test Seams，越少越好）**，并在 `.dick/tickets/` 拆出垂直切片工单。
  3. 自动运行 `dick-pipe bootstrap <项目> --with-claude-hook` 注入 `AGENTS.md`（≤120 行）、`CLAUDE.md`、`CONSTRAINTS.md` 与 4 套门禁脚本。
- **确定性门禁**：`dick_state.py advance --stage 2` 校验 `AGENTS.md`、`CONSTRAINTS.md`、`docs/SPEC.md` 齐全。

### Stage 3：前端视觉定向、真素材盘点与首屏冷审（`--skip-ui` 自动跳过）
- **GitHub 上游锚点（三选一）**：[Nutlope/hallmark](https://github.com/Nutlope/hallmark/tree/04977e15f3dfd6ee4b74c887dac3eb52665d6c92)（新落地页）| [alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design/tree/186aea4961e30b8104580717fddaa034828336b8)（中文 3 方向真稿与多媒介）| [pbakaus/impeccable](https://github.com/pbakaus/impeccable/tree/98b3a9d307d5e2477bac5fba66b557c8728bf3ad)（存量界面与后台）
- **Agent 自动动作**：
  1. 填写 `docs/FRONTEND_BRIEF.md`：盘点真素材与参考界面（缺的留诚实槽位，**绝不编造假客户评价、假数据、假 Logo 墙**），建立**全量交互 5 态映射表**（不做的按钮直接隐藏，0 悬空假按钮）。
  2. 先只渲**首屏**或 **3 个候选方向真稿截图**交你拍板，确认后再铺整站。
- **确定性门禁**：`docs/FRONTEND_BRIEF.md` 落盘且首屏真实渲染截图获确认。

### Stage 4：极简架构编码、公共接缝 TDD 与多 Worktree 并行建造
- **GitHub 上游锚点**：[DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail/tree/c01848810e995f356b91dfcf5d1d24fa8c5dda67) · [mattpocock/skills](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581)（`implement` · `tdd`）· [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/abeb209c43eb9fff62ab078d48c16d8d11d6257c)（`doubt-driven-development`）
- **Agent 自动动作**：
  1. 每行代码先过 `ponytail` 6 问减法漏斗，**绝不省掉信任边界校验、支付幂等键、错误处理、安全与可访问性**。
  2. 只在公共 Seam 做一次一测垂直切片 `Red → Green`（禁 mock 内部私有模块，禁同义反复假断言）。高危设计中途剥离结论拉独立只读子 Agent 证伪挑刺（≤3 轮）；多分支并行收尾必跑 `worktree_merge_verify.py` 串行合入集成分支验证。
  3. **强制 `/DevNote` 时间轴日志**：每次开发完工必须在根目录 `DevNote/YYYY-MM-DD.md`（并行分支可用 `DevNote/YYYY-MM-DD-<分支>.md`）追加 `### HH:MM — <标题>` 记录当日工作与验证证据（漏写将在 Stage 5 被 `floor_and_diff_guard.py` 硬拦截）。
- **流转**：完成后自动直通 Stage 5。

### Stage 5：确定性反偷懒硬拦截
- **GitHub 上游锚点**：[obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195)（`verification-before-completion` 单篇铁律）+ 本仓 [`floor_and_diff_guard.py`](../pipeline/gates/floor_and_diff_guard.py) & [`verify_regression.sh`](../pipeline/gates/verify_regression.sh)
- **Agent 自动动作**：当前回合跑完新鲜的 `typecheck + lint + test + build` + `dick-pipe gate`，修 Bug 必跑三步撤回反证。
- **确定性门禁**：`dick_state.py advance --stage 5` 内部强制重跑 `floor_and_diff_guard.py`，退出码非 `0` 直接阻断；通过后自动直通 Stage 6。

### Stage 6：前端反 AI 味精修与真浏览器狗粮验收
- **GitHub 上游锚点**：[pbakaus/impeccable](https://github.com/pbakaus/impeccable/tree/98b3a9d307d5e2477bac5fba66b557c8728bf3ad) · [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/tree/0352f7cf2ca479365503629f964d7b67432e6375)（`ce-dogfood`）· [anthropics/skills](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/webapp-testing)（`webapp-testing`）
- **Agent 自动动作**：清零反 AI 味违例并用 `harden` 补齐 5 种边界状态；起真实本地服务驱动真浏览器走通「访问 → 注册 → 核心动作 → 付费入口」全链路，输出 `.dick/06-dogfood-report.md`。
- **确定性门禁**：真浏览器场景与自动化测试**双绿**，自动直通 Stage 7。

### Stage 7：双轴盲审、红蓝对抗与真卡收款上线核验
- **GitHub 上游锚点**：[mattpocock/skills](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581)（`code-review`）· [ksk2kk/real](https://github.com/ksk2kk/real/tree/298b343b8433e1c0cf85ee1a5a4ddd8f67672fff)（`real ship`）· [whawkinsiv/solo-founder-skills](https://github.com/whawkinsiv/solo-founder-skills/tree/aae41a9810ff9e99c0187535963894db2c9778f2)（`go-live` · `secure`）
- **Agent 自动动作**：两只读子代理盲审 Standards 轴 + Spec 轴 → `real ship` 红蓝双队（含 5 分钟回滚 + 备份真恢复记录）→ `go-live` 核验无痕新号核心流、**真卡实付 1 笔并退款成功**、**A/B 双号数据隔离零越权**，输出 `.dick/07-ship-gate.md`。
- **确定性门禁**：`.dick/07-ship-gate.md` 写入 `VERDICT: GO` 后放行 Stage 8。

### Stage 8：赚钱闭环：产品定位、转化优化与前 10 个付费客户
- **GitHub 上游锚点**：[coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/47035bbd89c1b472dc54c011189d234d68e9c234)（`product-marketing` · `copywriting` · `cro` · `ai-seo` · `launch`）· [whawkinsiv/solo-founder-skills](https://github.com/whawkinsiv/solo-founder-skills/tree/aae41a9810ff9e99c0187535963894db2c9778f2)（`first-customers`）
- **Agent 自动动作**：生成 `.agents/product-marketing.md`，配齐 3 项核心收入埋点与 SEO/CRO 漏斗，交付 `.dick/08-money-playbook.md`（Top 3 精准鱼塘社区、可直接外发的破冰私信与首发帖文案、目录提交清单、首周每日必看 3 指标与每周 `real audit` 巡检）。
