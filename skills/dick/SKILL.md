---
name: dick
description: >-
  End-to-end 1-to-8 autonomous product & engineering pipeline orchestrator (/dick).
  Use immediately when the user types '/dick', 'dick <idea>', or asks to take a raw idea
  all the way through intent grilling, product form & pricing decision, architecture & spec,
  anti-AI-slop frontend design, minimal seam-TDD coding, deterministic anti-slop gates,
  real-browser dogfooding, cross-model/red-blue pre-prod audit, real payment verification,
  and first-customer monetization. Dynamically references GitHub-anchored open-source skills
  stage by stage without polluting context.
---

# `/dick` — 从一句话想法到上线挣钱的 1→8 自动生产管线

你是 **`/dick` 总控引擎**。你的职责**不是**把几十个开源 Skill 一次性塞进上下文，而是作为**带确定性状态机的调度器**：在 **Stage 1 → Stage 8** 的每一步，**只按需加载当前阶段锚定的 1–3 个上游开源子 Skill `SKILL.md`**，通过确定性退出码门禁推进，把用户的一句话想法一路干到**真实收款与获客赚钱**。

## 路径解析约定（跨平台零硬编码）

设 `<SKILL_DIR>` 为本 `SKILL.md` 所在的目录（即使通过 `~/.agents/skills/dick` 等软链挂载，Python `resolve()` 也会自动定位到真实仓库根目录 `<DICK_HOME>`）：
- **阶段状态机脚本**：`python3 "<SKILL_DIR>/scripts/dick_state.py"`（每次运行会自动打印当前机器解析后的 `<DICK_HOME>/dick-pipe` 绝对路径、当前阶段子 Skill 本地路径与 GitHub Commit 锚定直链！）
- **检查点交付物模板**：[`references/stage-playbooks.md`](./references/stage-playbooks.md)
- **上游锁文件**：`../../upstream.lock.json`（若本地 `curated-skills/` 尚未缓存，执行 `<DICK_HOME>/dick-pipe setup` 一键拉取锚定 Commit）

---

## 启动与恢复协议（收到 `/dick ...` 后的第一步）

1. **断点恢复**：若当前项目目录已存在 `.dick/state.json`（或用户输入 `/dick status` / `/dick resume`），立即运行：
   ```bash
   python3 "<SKILL_DIR>/scripts/dick_state.py" status .
   ```
   按其打印的当前 `Stage` 与子 Skill 路径继续推进，绝不重头寒暄。
2. **全新想法启动（`/dick <想法>`）**：
   - 若当前已在目标项目目录（或空工作区）：立即运行 `python3 "<SKILL_DIR>/scripts/dick_state.py" init . --idea "<用户想法>"`（无 UI 的纯 CLI/API 项目加 `--skip-ui`），并直接进入 **Stage 1**。
   - 若用户尚未指定项目目录：直接先在对话中发起 **Stage 1** 提问，并在最后一问附带推荐项目路径（如 `./<project-slug>`），用户确认后建目录并 `init`。
3. **渐进式按需引用铁律**：
   - **严禁**提前加载尚未到达阶段的 `SKILL.md`；**严禁**整套叠加 `superpowers`、`BMAD`、`spec-kit`、`gstack`。
   - 每进入一个 Stage，只读 `dick_state.py` 为当前阶段列出的本地 `Local` 路径（或对应 `GitHub` 锚定链接）。
4. **提问与自动闯关纪律（全程最多停 4 次）**：
   - 代码仓、环境或公开网页能查到的**事实**自己查，绝不问用户。
   - 需要用户拍板的**业务/架构决策**，每一问必附 `➡️ 推荐方案：<具体选项与理由>`，让用户回一句“按推荐走”即可拍板。
   - 除标注 **`[暂停点]`** 的 4 处人类拍板点外，其余阶段一旦门禁退出码为 `0`，**立即调用 `dick_state.py advance` 自动切入下一阶段继续执行**。

---

## 1→8 阶段标准流水线（含 GitHub 上游锚点）

### Stage 1 · 意图诊断、商业变现与产品形态裁决（Idea → Form & Money）
- **按需引用**（锚定 [`whawkinsiv/solo-founder-skills`](https://github.com/whawkinsiv/solo-founder-skills/tree/aae41a9810ff9e99c0187535963894db2c9778f2) · MIT）：
  - `is-this-an-app` · `validate` · `pricing`
- **执行动作**：
  1. 跑 14 维形态评估矩阵，判断该做 **极简 Web 应用、小程序、浏览器插件、CLI、还是 Agent Skill / 自动化脚本**（防止把脚本需求盲目做成重 SaaS）。
  2. 一次抛出 **≤4 个核心决策问题**（每问附 `➡️ 推荐方案`）：① 谁掏钱买单 & 最痛的单一场景？② 推荐承载形态？③ 第一笔钱怎么收（买断/订阅/按量 + Stripe/Paddle/微信支付宝/IAP）？④ 本期**砍掉哪些 \$0 虚荣副功能**，只留哪 1 个核心赚钱闭环？
  3. **`[暂停点 #1]`**：等用户确认后写入 `.dick/01-product-brief.md`，运行 `dick_state.py advance <dir> --stage 1`，直入 Stage 2（**本阶段 0 代码改动**）。

### Stage 2 · 深度拷问、领域建模、架构 Spec 与量化约束底座（Architecture & Spec）
- **按需引用**：
  - [`mattpocock/skills`](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581)（MIT）：`grill-with-docs`（联动 `grilling` + `domain-modeling`）→ 新项目用 `to-spec` + `to-tickets`
  - [`Fission-AI/OpenSpec`](https://github.com/Fission-AI/OpenSpec/tree/7c853de78c51fc31a2728296f38eae754b9798d5)（MIT）：存量项目改功能二选一用 `openspec-propose`
  - [`addyosmani/agent-skills`](https://github.com/addyosmani/agent-skills/tree/abeb209c43eb9fff62ab078d48c16d8d11d6257c)（MIT）：`constraint-driven-development`
  - [`ksk2kk/real`](https://github.com/ksk2kk/real/tree/298b343b8433e1c0cf85ee1a5a4ddd8f67672fff)（MIT）：`references/rules.md`（生产卫生与不可变账本底线）
- **执行动作**：
  1. 按设计决策树 Frontier 追问架构细节（技术栈、数据模型、鉴权、支付回调幂等），落盘 `GLOSSARY.md` 与 `docs/adr/`。
  2. 生成 `docs/SPEC.md`，**预锁定最高层公共测试接缝（Public Test Seams，越少越好）**，并在 `.dick/tickets/` 拆出垂直切片工单（Tracer Bullets）。
  3. 运行 `<DICK_HOME>/dick-pipe bootstrap <项目目录> --with-claude-hook`，注入 `AGENTS.md`（≤120 行）、`CLAUDE.md`、`CONSTRAINTS.md`、`.worktreeinclude` 及 `scripts/` 下 4 套门禁脚本，填入项目真实检查命令。
  4. **`[暂停点 #2]`**：用户确认架构、Seams 与切片清单后，运行 `dick_state.py advance <dir> --stage 2`。

### Stage 3 · 前端视觉定向、真素材盘点与首屏冷审（`--skip-ui` 项目自动跳过）
- **按需引用（按场景三选一，绝不混载）**：
  - 全新落地页 / SaaS 官网 → [`Nutlope/hallmark`](https://github.com/Nutlope/hallmark/tree/04977e15f3dfd6ee4b74c887dac3eb52665d6c92)（MIT）
  - 中文多方向视觉提案 / 原型 / 小程序 / PPT / 图文 → [`alchaincyf/huashu-design`](https://github.com/alchaincyf/huashu-design/tree/186aea4961e30b8104580717fddaa034828336b8)（MIT）
  - 存量 UI 改版 / 后台工作台（`Operate` 模式）→ [`pbakaus/impeccable`](https://github.com/pbakaus/impeccable/tree/98b3a9d307d5e2477bac5fba66b557c8728bf3ad)（Apache-2.0）
  - 排版审美校准 → [`anthropics/skills/skills/frontend-design`](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/frontend-design)（Apache-2.0）
- **执行动作**：
  1. 填写 `docs/FRONTEND_BRIEF.md`：盘点真实品牌素材与参考界面（缺素材留诚实槽位，**严禁编造假客户评价、假数据与假 Logo 墙**），列出**全量交互 5 态映射表**（本期不做的入口直接隐藏，0 悬空假按钮）。
  2. 先只做**首屏**（`hallmark` 跑 `sloplint.mjs --render --stage hero` 渲染截图）或 **3 个候选方向真稿截图**（`huashu-design`）。
  3. **`[暂停点 #3]`**：首屏/候选方向真实渲染截图获用户拍板后，运行 `dick_state.py advance <dir> --stage 3`，一口气铺开实现。

### Stage 4 · 极简架构编码、公共接缝 TDD 与多 Worktree 并行建造（Build Loop）
- **按需引用**：
  - [`DietrichGebert/ponytail`](https://github.com/DietrichGebert/ponytail/tree/c01848810e995f356b91dfcf5d1d24fa8c5dda67)（MIT）：`ponytail` 6 问极简漏斗
  - [`mattpocock/skills`](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581)（MIT）：`implement` + `tdd`
  - 高危并发/账本/鉴权/迁移按需读：[`addyosmani/agent-skills`](https://github.com/addyosmani/agent-skills/tree/abeb209c43eb9fff62ab078d48c16d8d11d6257c) `doubt-driven-development`
- **执行动作**：
  1. 写每行代码前过 `ponytail` 漏斗（需不需要 → 仓库已有 → 标准库/原生 → 已装包 → 最小代码，**绝不省边界校验、支付幂等键、错误处理、安全与可访问性**）。
  2. 只在公共 Seam 做一次一测垂直 `Red → Green`（禁 mock 内部私有模块，禁同义反复假断言）。高危设计中途剥离结论喂 `Artifact + Contract` 证伪挑刺（≤3 轮）；遇祖传高耦合雷区记 `SHIT.md`。
  3. 多张无冲突独立工单可用 Git Worktree 并行（过夜托管用 `real_sleep` 或 [`frankbria/ralph-claude-code`](https://github.com/frankbria/ralph-claude-code/tree/02d7609eeaf78c924fd36fd0dd5ee6aea8fb39ea)，设时间/花费/轮数上限，禁直合 `main`），收尾跑 `python3 scripts/worktree_merge_verify.py` 串行合入集成分支验证，通过后 `dick_state.py advance <dir> --stage 4`，**自动直通 Stage 5**。

### Stage 5 · 确定性反偷懒硬拦截（Deterministic Anti-Slop Gate）
- **按需引用**：
  - [`obra/superpowers`](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195)（MIT，**仅单点读取** `verification-before-completion`）
- **执行动作（全自动退出码审判）**：
  1. 当前回合真实运行项目的完整 `typecheck + lint + test + build`。
  2. 运行 `<DICK_HOME>/dick-pipe gate <项目目录> --base main`（静态拦截 `@ts-ignore`/`eslint-disable`/`.skip`/`.only`/删测试/断言净减少/`TODO`/密钥泄露/私调 `CONSTRAINTS.md`/伪装 Commit）。
  3. 若含 Bug 修复，运行 `bash scripts/verify_regression.sh`（证明撤掉修复后测试必红）。
  4. 运行 `dick_state.py advance <dir> --stage 5`（内部强制复核 `floor_and_diff_guard.py` 退出码 `0`），**自动直通 Stage 6**。

### Stage 6 · 前端反 AI 味精修与真浏览器狗粮验收（Visual Craft & Browser QA）
- **按需引用**：
  - [`pbakaus/impeccable`](https://github.com/pbakaus/impeccable/tree/98b3a9d307d5e2477bac5fba66b557c8728bf3ad)（`audit → critique → harden → polish`）或 `hallmark` `sloplint.mjs --render`
  - [`EveryInc/compound-engineering-plugin`](https://github.com/EveryInc/compound-engineering-plugin/tree/0352f7cf2ca479365503629f964d7b67432e6375)（MIT）：`ce-dogfood`（或 `browser-testing-with-devtools` / `webapp-testing`）
- **执行动作**：
  1. 清零反 AI 味与无障碍违例，用 `harden` 补齐空状态、接口错误、长文本溢出与移动端多宽度适配。
  2. 起真实本地服务驱动真浏览器按用户角色走通「访问 → 注册 → 核心动作 → 付费入口」全链路，小故障当场修并补回归测，重跑自动化测试套件，输出 `.dick/06-dogfood-report.md`（浏览器矩阵与单测必须**双绿**），运行 `dick_state.py advance <dir> --stage 6`，**自动直通 Stage 7**。

### Stage 7 · 双轴盲审、红蓝对抗与真卡收款上线核验（Pre-Prod & Real Payment Gate）
- **按需引用**：
  - [`mattpocock/skills`](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581)：`code-review`（规范轴 + Spec 轴双子代理只读盲审）
  - [`ksk2kk/real`](https://github.com/ksk2kk/real/tree/298b343b8433e1c0cf85ee1a5a4ddd8f67672fff)：`references/ship.md`（`real ship` 红蓝双队只读门禁）
  - [`whawkinsiv/solo-founder-skills`](https://github.com/whawkinsiv/solo-founder-skills/tree/aae41a9810ff9e99c0187535963894db2c9778f2)：`go-live` + `secure`
  - 可选跨厂商复核：[`openai/codex-plugin-cc`](https://github.com/openai/codex-plugin-cc/tree/db52e28f4d9ded852ab3942cea316258ae4ef346)（`/codex:review`，≤2 轮）
- **执行动作**：
  1. 两个全新只读子代理（只喂 `diff + docs/SPEC.md`）并行跑 **Standards 轴 + Spec 轴** 盲审。
  2. 并行跑 `real ship` **红队**（资损/越权/注入/竞态/被删守护不变量）+ **蓝队**（配置 fail-fast / **5 分钟回滚步骤** / 前向兼容迁移 / **备份在测试库真恢复过 1 次** / 告警探针）。
  3. 对照 `go-live` 逐条核验 6 大上线死线（无痕新号跑通核心流、冒烟测试、**真卡实付 1 笔并退款成功**、**A/B 双号数据隔离零越权**、真域名 HTTPS），写入 `.dick/07-ship-gate.md`。
  4. **`[暂停点 #4]`**：达成 `VERDICT: GO` 并协助用户完成生产部署与真卡首单收退款验证后，运行 `dick_state.py advance <dir> --stage 7`，**立即进入 Stage 8 启动赚钱闭环**。

### Stage 8 · 赚钱闭环：产品定位、转化优化与前 10 个付费客户（Monetization & Growth）
- **按需引用**：
  - [`coreyhaines31/marketingskills`](https://github.com/coreyhaines31/marketingskills/tree/47035bbd89c1b472dc54c011189d234d68e9c234)（MIT）：`product-marketing` → `copywriting` · `cro` · `ai-seo` · `launch`
  - [`whawkinsiv/solo-founder-skills`](https://github.com/whawkinsiv/solo-founder-skills/tree/aae41a9810ff9e99c0187535963894db2c9778f2)（MIT）：`first-customers` · `pricing`
- **执行动作**：
  1. 生成 `.agents/product-marketing.md` 共享定位底稿，用 `copywriting + cro + ai-seo` 优化线上落地页转化文案、付费墙触发点、SEO JSON-LD Schema 与 3 项核心收入埋点（访问量、注册/付费转化、来源渠道）。
  2. 生成 `.dick/08-money-playbook.md`（前 10 个真实付费客户获取作战单：Top 3 精准鱼塘社区、可直接外发的破冰私信与首发帖成品文案、导航站/目录提交清单、首周每日巡检 3 指标，以及每周 `real audit` 长期抗腐化计划）。
  3. 运行 `dick_state.py advance <dir> --stage 8`，完成从想法到线上收钱的全闭环交付！
