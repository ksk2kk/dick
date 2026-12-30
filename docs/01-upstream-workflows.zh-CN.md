[English](./01-upstream-workflows.md) · **简体中文**

# 上游开源项目原生工作流拆解图鉴（GitHub 锚定版）

本文拆解 [`upstream.lock.json`](../upstream.lock.json) 锚定的全部开源项目的**真实源码工作流（`SKILL.md`、子命令与脚本）**。  
**架构总则**：绝不把 `superpowers`、`spec-kit`、`BMAD-METHOD`、`gstack` 整套叠加装进同一个会话（A/B 实测成本暴涨 2.8 倍、耗时 2.1 倍且指令互搏）。由 **`/dick` 超级 Skill** 在 Stage 1 → Stage 8 按阶段**单点按需引用**。

---

## 一、核心工程纪律、需求拷问与规格底座

### 1. [ksk2kk/real](https://github.com/ksk2kk/real/tree/298b343b8433e1c0cf85ee1a5a4ddd8f67672fff)（MIT）—— 证据优先纪律与红蓝双队上线门禁
- **原生 5 档工作流**：
  1. **`real`（默认开发档）**：规模分流（`small / medium / large`）→ 反迎合四段式（`问题 file:line → 后果 → 替代方案 → 自担风险`）→ 前端原型转落地前先做**全量交互盘点表**（不做的入口直接隐藏，严禁留假按钮）→ 主 Agent 短超时只读 SSH 直查远端真实配置（`.env` 只提键名禁打明文）→ 遇高耦合无测试祖传雷区幂等登记 `SHIT.md` → Red-Green + 驱动真实入口验证。
  2. **`real ship`（上线双队门禁）**：先跑 `scripts/ship_context.py` 锁死真实 SHA → 全程只读并行拉起 **`real-red`**（逐行查条件反转/资金溢出/被删守护不变量/越权注入/缺幂等键）与 **`real-blue`**（配置 fail-fast / 5 分钟回滚 + 数据备份真恢复演练 / 前向兼容迁移 / 超时退避 / 探针告警 / 容量基线）→ 任一命中 P0 即 `NO-GO`；打回修完必须拉**全新红队复审**（最多 2 轮，禁同会话自审放行）。
  3. **`real_sleep`（托管档）**：先画 24h 依赖拓扑进度图 → 自主推进边界清晰可本地验证的任务 → 触及钱/费率、架构取舍、P0 风险、缺凭据、写远端一律标阻塞等待人工拍板。
  4. **`real audit`（闲时只读体检）**：跑 `scripts/audit_scan.py`（接 `gitleaks`/`osv-scanner`/`semgrep` + 本地扫硬编码密钥、≥4 层堆叠 `if-else`、`TODO`）+ 抽查 `AGENTS.md` 陈腐度与未登记雷区，只出报告不改代码。
  5. **`real blame`（`where is the shit`）**：跑 `scripts/blame_report.py` 查引入 Commit、波及调用链与最小安全切入点。

### 2. [mattpocock/skills](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581)（MIT）—— 设计树追问、公共接缝 TDD 与双轴盲审
- **全仓 39 个 Skill，精选最硬的 8 个组成 `/dick` 开发主轴**：
  1. **[`grill-with-docs`](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/grill-with-docs/SKILL.md)（联动 [`grilling`](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/productivity/grilling/SKILL.md) + [`domain-modeling`](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/domain-modeling/SKILL.md)）**：把需求当作**设计决策树（Design Tree）**，每轮只问前置条件已定的 **Frontier 问题**（附推荐答案；代码事实派子代理自己查）；同步把领域术语收敛进根目录 `GLOSSARY.md`，不可逆真实权衡写 `docs/adr/`。
  2. **[`to-spec`](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/to-spec/SKILL.md)**：把追问共识合成为标准 Spec，并**预先锁定最高层公共测试接缝（Seams，越少越好，理想为 1 个）**。
  3. **[`to-tickets`](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/to-tickets/SKILL.md)**：把 Spec 拆成**垂直切片（Tracer Bullet）**工单（穿透 Schema→API→UI→Test，标明 `Blocked by` 依赖边；全局重构走 `Expand → Migrate Batches → Contract`）。
  4. **[`implement`](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/implement/SKILL.md) + [`tdd`](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/tdd/SKILL.md)**：**只在预确认的公共 Seam 测试外部行为**，严禁水平切片先堆一堆测试，严禁 mock 内部协作者（防 Mock Drift），严禁同义反复断言（Tautological）。
  5. **[`code-review`](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/skills/engineering/code-review/SKILL.md)**：锁死 `merge-base` → 并行启动 **2 个全新上下文只读子 Agent**：**Standards 轴**（仓库规范 + 12 项 Fowler 代码坏味道）与 **Spec 轴**（引述 Spec 原文查漏做、夹带私货、做错），两轴独立汇报不合并降级。
- **避坑**：跳过其 `/wizard`（易因第三方页面改版卡死），且 `grill` 后必须紧跟 `to-spec` 落盘防结论丢失。

### 3. [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec/tree/7c853de78c51fc31a2728296f38eae754b9798d5)（MIT）vs [github/spec-kit](https://github.com/github/spec-kit/tree/571736d35db0f0611f2faf90bc0703f2eb632670)（MIT）
- **`OpenSpec`**（[`openspec-propose`](https://github.com/Fission-AI/OpenSpec/blob/7c853de78c51fc31a2728296f38eae754b9798d5/skills/openspec-propose/SKILL.md) → `openspec-apply-change` → `openspec-verify-change`）：比 `spec-kit` 轻，适合**存量成熟仓库**改功能，一次产出 `proposal / specs / design / tasks` 且严格禁止在规划回合改代码。因它自身不强制 TDD，在 `/dick` 中与 Stage 4 的 `tdd` 和 Stage 5 的 `floor_and_diff_guard.py` 组合使用。

---

## 二、前端设计与反 AI 味层（Stage 3 & Stage 6 按场景三选一）

### 4. [pbakaus/impeccable](https://github.com/pbakaus/impeccable/tree/98b3a9d307d5e2477bac5fba66b557c8728bf3ad)（Apache-2.0）—— 存量界面精修与工作台首选
- **原生工作流**：按表面定 4 种模式（`Persuade` 落地页 / `Operate` 工作台 / `Read` 文档 / `Experience` 展陈）→ `shape` 定 UX 骨架 → 实现 → **`audit`**（63 条确定性反 AI 味、无障碍与响应式扫描，零大模型幻觉）→ **`critique`** → **`harden`**（补接口报错、空状态、长文本溢出、i18n 与极端边界）→ **`polish`**。

### 5. [Nutlope/hallmark](https://github.com/Nutlope/hallmark/tree/04977e15f3dfd6ee4b74c887dac3eb52665d6c92)（MIT）—— 从零建高质感落地页首选
- **原生 8 步工作流**：16 条不可豁免底线（所有颜色字体走 `:root` Token、禁 `transition: all`、禁紫蓝渐变/卡片套卡片/Emoji 图标/全大写小眉标、**严禁编造指标/客户评价/Logo 墙**）→ 一次问清真实素材与调性 → `theme.mjs deal` 从 50 套主题发牌选型 → **Hero First**（只写导航+首屏，跑 `sloplint.mjs --render --stage hero` 渲染截图过冷审后才准铺整页）→ `sloplint.mjs --render` 多宽度渲染清零 `FAIL`。

### 6. [alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design/tree/186aea4961e30b8104580717fddaa034828336b8)（MIT）—— 中文多方向提案与多媒介设计
- **原生 6 道窄桥**：`hd.py start` → 先联网核实产品事实并取官方真 Logo/真截图 → **三方向真稿门**（6 选 3 做成真实初稿截图停下让用户选，绝不盲选风格）→ 画面先行（不拿灰色色块或 Emoji 糊弄）→ `polish.py shot` 逐屏原尺寸看图重做平庸屏 → `hd.py finish` 记外观账本防撞脸。

### 7. [anthropics/skills](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070)（仅取独立 Apache-2.0 子目录）与 [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill/tree/033b4aa63209158a6a8dd90c8a20bc2e782efbca)（MIT）
- [`skills/frontend-design`](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/frontend-design) 点破了生成式 UI 默认脸（暖奶油底 `#F4F1EA` + 陶土点缀 `#D97757` + 单斜体词标题 + 中点分隔符），适合做排版克制校准；[`skills/webapp-testing`](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/webapp-testing) 提供 `with_server.py` 托管前后端双服务跑 Playwright `networkidle` 实测。

---

## 三、反偷懒、量化约束与真浏览器验收层

### 8. [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/abeb209c43eb9fff62ab078d48c16d8d11d6257c)（MIT）—— 量化质量契约与中途证伪
- **[`constraint-driven-development`](https://github.com/addyosmani/agent-skills/blob/abeb209c43eb9fff62ab078d48c16d8d11d6257c/skills/constraint-driven-development/SKILL.md)**：最多 4 问生成根文件 `CONSTRAINTS.md`（Floor 底线 + 带真实检查命令的量化表 + **Ratchets 棘轮：测出当前覆盖率/体积并锁死不准倒退** + 90 天过期例外表），按耗时切分 `check:fast`（<5s）/ `check:task`（<90s）/ `check:full`（CI），并用 `floor-guard` 抓 5 种偷降标准行为。
- **[`doubt-driven-development`](https://github.com/addyosmani/agent-skills/blob/abeb209c43eb9fff62ab078d48c16d8d11d6257c/skills/doubt-driven-development/SKILL.md)**：针对高危非平凡决策（并发、账本、不可逆迁移），在提交前走 `CLAIM → EXTRACT（只抽最小 Artifact + Contract，剥离作者推理与结论）→ DOUBT（全新上下文证伪挑刺）→ RECONCILE → STOP（≤3 轮熔断）`。
- **[`browser-testing-with-devtools`](https://github.com/addyosmani/agent-skills/blob/abeb209c43eb9fff62ab078d48c16d8d11d6257c/skills/browser-testing-with-devtools/SKILL.md)**：Chrome DevTools 真浏览器实测。

### 9. [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail/tree/c01848810e995f356b91dfcf5d1d24fa8c5dda67)（MIT）—— 专治过度设计
- **6 层减法漏斗**：① 需要存在吗？→ ② 仓库已有 helper/组件吗？→ ③ 标准库或平台原生能做吗？→ ④ 已装依赖能做吗（不为几行逻辑加新包）？→ ⑤ 一眼看懂的一行代码？→ ⑥ 最小可工作 Diff。**硬底线：绝不砍信任边界校验、防丢数错误处理、安全与可访问性。**

### 10. [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195)（MIT）—— 只单点摘取 `verification-before-completion`
- 整套 `superpowers` 流程过重且易产冗余单测；`/dick` 仅单点引用其 [`verification-before-completion`](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/verification-before-completion/SKILL.md)：`NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE`，封杀一切无本轮命令输出的 "Should work now"。

### 11. [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/tree/0352f7cf2ca479365503629f964d7b67432e6375)（MIT）—— 真浏览器狗粮验收
- **[`ce-dogfood`](https://github.com/EveryInc/compound-engineering-plugin/blob/0352f7cf2ca479365503629f964d7b67432e6375/skills/ce-dogfood/SKILL.md)**：`Scope → 读 Diff → 画用户流 → 派生场景矩阵 → 落盘检查点报告 → 驱动真实浏览器逐条实测 → 小故障自修补 Red-Green 回归测 → 重跑自动化测试套件`。核心铁律：**真浏览器全绿但自动化测试红灯 = 未就绪**。

### 12. 可选跨厂商盲审与自治循环
- **[openai/codex-plugin-cc](https://github.com/openai/codex-plugin-cc/tree/db52e28f4d9ded852ab3942cea316258ae4ef346)**（Apache-2.0）：`/codex:review --base main` 与 `/codex:adversarial-review` 跨模型盲审（限制最多 2–3 轮防死循环）。
- **[frankbria/ralph-claude-code](https://github.com/frankbria/ralph-claude-code/tree/02d7609eeaf78c924fd36fd0dd5ee6aea8fb39ea)**（MIT）：带双条件退出门、限流熔断与沙箱成本上限的单任务干净上下文自治循环。
- **[garrytan/gstack](https://github.com/garrytan/gstack/tree/c6a67fe2c4ac0c2654f3573db77e96920d28e376)**（MIT）：`/office-hours` 零代码产品诊断与 `/review` 实证触发路径硬阻断参考。

---

## 四、独立商业化、上线收款与获客增长层（Stage 1, Stage 7 & Stage 8）

### 13. [whawkinsiv/solo-founder-skills](https://github.com/whawkinsiv/solo-founder-skills/tree/aae41a9810ff9e99c0187535963894db2c9778f2)（MIT）—— 独立开发者从想法到首单闭环
- **Stage 1 立项三件套**：[`is-this-an-app`](https://github.com/whawkinsiv/solo-founder-skills/blob/aae41a9810ff9e99c0187535963894db2c9778f2/skills/is-this-an-app/SKILL.md)（14 维权重矩阵判最佳产品形态）+ [`validate`](https://github.com/whawkinsiv/solo-founder-skills/blob/aae41a9810ff9e99c0187535963894db2c9778f2/skills/validate/SKILL.md) + [`pricing`](https://github.com/whawkinsiv/solo-founder-skills/blob/aae41a9810ff9e99c0187535963894db2c9778f2/skills/pricing/SKILL.md)。
- **Stage 7 商业收款死线**：[`go-live`](https://github.com/whawkinsiv/solo-founder-skills/blob/aae41a9810ff9e99c0187535963894db2c9778f2/skills/go-live/SKILL.md) + [`secure`](https://github.com/whawkinsiv/solo-founder-skills/blob/aae41a9810ff9e99c0187535963894db2c9778f2/skills/secure/SKILL.md)（无痕窗口陌生人跑通核心流、1 条自动化冒烟测试、**真卡实付 1 笔再退款**、**双测试账号数据隔离零越权**、真域名 HTTPS、**备份在测试库真实恢复成功过 1 次**、5 分钟内回滚）。
- **Stage 8 破冰获客**：[`first-customers`](https://github.com/whawkinsiv/solo-founder-skills/blob/aae41a9810ff9e99c0187535963894db2c9778f2/skills/first-customers/SKILL.md) 手工拿下前 10 个真实付费用户。

### 14. [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/47035bbd89c1b472dc54c011189d234d68e9c234)（MIT）—— 转化率与增长工程
- **强制起点**：[`product-marketing`](https://github.com/coreyhaines31/marketingskills/blob/47035bbd89c1b472dc54c011189d234d68e9c234/skills/product-marketing/SKILL.md) 建立 `.agents/product-marketing.md` 共享定位底稿；
- **Stage 8 变现组合**：[`copywriting`](https://github.com/coreyhaines31/marketingskills/blob/47035bbd89c1b472dc54c011189d234d68e9c234/skills/copywriting/SKILL.md)（落地页/定价页文案）+ [`cro`](https://github.com/coreyhaines31/marketingskills/blob/47035bbd89c1b472dc54c011189d234d68e9c234/skills/cro/SKILL.md)（注册与付费漏斗转化率优化）+ [`ai-seo`](https://github.com/coreyhaines31/marketingskills/blob/47035bbd89c1b472dc54c011189d234d68e9c234/skills/ai-seo/SKILL.md)（传统搜索与 ChatGPT/Perplexity 引用优化）+ [`launch`](https://github.com/coreyhaines31/marketingskills/blob/47035bbd89c1b472dc54c011189d234d68e9c234/skills/launch/SKILL.md)。
