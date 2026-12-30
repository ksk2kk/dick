[English](./ACKNOWLEDGMENTS.md) · **简体中文**

# 致谢与上游开源项目声明 (Acknowledgments & Upstream Attribution)

`/dick` 的核心理念是**“站在社区最优秀的工程实践肩膀上做克制的编排，绝不重造臃肿轮子”**。  
本仓库不把第三方源码拷贝进自身 Git 历史，而是通过 [`upstream.lock.json`](./upstream.lock.json) 以 **GitHub 官方仓库直链 + 精确验证的 Commit SHA** 锚定上游项目，并在本地按需拉取与渐进式引用。

谨向以下所有开源项目的作者、维护者及分享一线踩坑实证的开发者致以诚挚感谢！

---

## 一、核心管线直接锚定的 13 个开源项目（Stage 1 → Stage 8）

以下所有被 `/dick` 生产管线直接锚定引用的项目（或指定子目录）均采用允许商用的宽松开源许可证（**MIT** 或 **Apache-2.0**）：

| 上游 GitHub 仓库 | 作者 / 团队 | 许可证 | 锚定版本 (Commit SHA) | 在 `/dick` 1→8 管线中的核心贡献 |
|---|---|---|---|---|
| **[mattpocock/skills](https://github.com/mattpocock/skills)** | Matt Pocock (`@mattpocock`) | [MIT](https://github.com/mattpocock/skills/blob/558baad362af1352fb24c7998d758ba15ed8d581/LICENSE) | [`558baad`](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581) | Stage 2/4/7 主干骨架：设计决策树 Frontier 追问（`grill-with-docs` / `grilling`）、限界上下文建模（`domain-modeling`）、锁定最高层公共测试接缝与垂直切片工单（`to-spec` / `to-tickets`）、接缝 `tdd` / `implement`、以及规范轴 + Spec 轴并行盲审（`code-review`） |
| **[pbakaus/impeccable](https://github.com/pbakaus/impeccable)** | Paul Bakaus (`@pbakaus`) | [Apache-2.0](https://github.com/pbakaus/impeccable/blob/98b3a9d307d5e2477bac5fba66b557c8728bf3ad/LICENSE) | [`98b3a9d`](https://github.com/pbakaus/impeccable/tree/98b3a9d307d5e2477bac5fba66b557c8728bf3ad) | Stage 3/6 存量界面与工作台设计核心：四表面模式（`Persuade / Operate / Read / Experience`）、63 条确定性反 AI 味扫描规则，以及 `shape → audit → critique → harden → polish` 工程化 UI 精修词汇表 |
| **[ksk2kk/real](https://github.com/ksk2kk/real)** | ksk2kk (`@ksk2kk`) | [MIT](https://github.com/ksk2kk/real/blob/298b343b8433e1c0cf85ee1a5a4ddd8f67672fff/LICENSE) | [`298b343`](https://github.com/ksk2kk/real/tree/298b343b8433e1c0cf85ee1a5a4ddd8f67672fff) | Stage 2/3/4/7/8 工程纪律与终极门禁：先证后言、前端全量交互 5 态盘点防假按钮、`SHIT.md` 高耦合雷区台账、`real_sleep` 边界托管、`real ship` 红蓝双队只读上线门禁、以及 `real audit` 确定性安全体检（`floor_and_diff_guard.py` 亦借鉴了其密钥脱敏正则设计） |
| **[Nutlope/hallmark](https://github.com/Nutlope/hallmark)** | Hassan El Mghari (`@Nutlope`) & Together AI | [MIT](https://github.com/Nutlope/hallmark/blob/04977e15f3dfd6ee4b74c887dac3eb52665d6c92/LICENSE) | [`04977e1`](https://github.com/Nutlope/hallmark/tree/04977e15f3dfd6ee4b74c887dac3eb52665d6c92) | Stage 3/6 从零构建高质感落地页：16 条不可豁免反默认审美硬底线（The Floor）、50 套主题发牌防撞脸、强制索要真实素材、首屏先行冷审（Hero First）与 `sloplint --render` 多宽度渲染扫描 |
| **[alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design)** | 花叔 (`@alchaincyf`) | [MIT](https://github.com/alchaincyf/huashu-design/blob/186aea4961e30b8104580717fddaa034828336b8/LICENSE) | [`186aea4`](https://github.com/alchaincyf/huashu-design/tree/186aea4961e30b8104580717fddaa034828336b8) | Stage 3/8 中文多方向视觉提案与多媒介交付：事实先核与官方真资产窄桥、“三方向真稿门”（拒绝盲选风格）、`polish.py` 逐屏切片看图重做，覆盖网页、小程序原型、PPTX 与宣发图文 |
| **[addyosmani/agent-skills](https://github.com/addyosmani/agent-skills)** | Addy Osmani (`@addyosmani`) | [MIT](https://github.com/addyosmani/agent-skills/blob/abeb209c43eb9fff62ab078d48c16d8d11d6257c/LICENSE) | [`abeb209`](https://github.com/addyosmani/agent-skills/tree/abeb209c43eb9fff62ab078d48c16d8d11d6257c) | Stage 2/4/5/6 生产级质量契约：`constraint-driven-development`（量化 `CONSTRAINTS.md`、棘轮 Ratchets 与 Floor Guard 五类偷降标准检测契约，直接启发了本仓库的 `floor_and_diff_guard.py`）、`doubt-driven-development`（剥离作者推理的中途对抗性证伪）、以及 `browser-testing-with-devtools` |
| **[DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)** | Dietrich Gebert (`@DietrichGebert`) | [MIT](https://github.com/DietrichGebert/ponytail/blob/c01848810e995f356b91dfcf5d1d24fa8c5dda67/LICENSE) | [`c018488`](https://github.com/DietrichGebert/ponytail/tree/c01848810e995f356b91dfcf5d1d24fa8c5dda67) | Stage 4/7 反过度设计心法：“最懒资深工程师” 6 层减法漏斗（先问需不需要 → 复用仓库 → 标准库/原生 → 已装包 → 最小可工作代码，且绝不削减边界校验与安全）与 `ponytail-review` |
| **[obra/superpowers](https://github.com/obra/superpowers)** | Jesse Vincent (`@obra`) | [MIT](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/LICENSE) | [`522986d`](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195) | Stage 5 完成证据铁律：单点致敬并引用 `verification-before-completion`（`NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE` 与借口粉碎对照表） |
| **[EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin)** | Every Inc. | [MIT](https://github.com/EveryInc/compound-engineering-plugin/blob/0352f7cf2ca479365503629f964d7b67432e6375/LICENSE) | [`0352f7c`](https://github.com/EveryInc/compound-engineering-plugin/tree/0352f7cf2ca479365503629f964d7b67432e6375) | Stage 6 真浏览器狗粮验收：`ce-dogfood` Diff 作用域用户旅程真浏览器实测、小故障自修补回归测，以及“浏览器矩阵绿但自动化测试红 = 未就绪”的硬性准则 |
| **[Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec)** | Fission-AI | [MIT](https://github.com/Fission-AI/OpenSpec/blob/7c853de78c51fc31a2728296f38eae754b9798d5/LICENSE) | [`7c853de`](https://github.com/Fission-AI/OpenSpec/tree/7c853de78c51fc31a2728296f38eae754b9798d5) | Stage 2/4/5 存量项目规格流：`openspec-propose / apply-change / verify-change` 轻量四件套与规划阶段零代码改动边界 |
| **[whawkinsiv/solo-founder-skills](https://github.com/whawkinsiv/solo-founder-skills)** | William Hawkins IV (`@whawkinsiv`) | [MIT](https://github.com/whawkinsiv/solo-founder-skills/blob/aae41a9810ff9e99c0187535963894db2c9778f2/LICENSE) | [`aae41a9`](https://github.com/whawkinsiv/solo-founder-skills/tree/aae41a9810ff9e99c0187535963894db2c9778f2) | Stage 1/3/6/7/8 独立商业闭环：`is-this-an-app`（14 维产品形态矩阵）、`validate`、`pricing`、`beautify`、`go-live`（无痕新号测试、真卡支付并退款、备份真恢复、5 分钟回滚）、`secure`（双账号数据隔离）与 `first-customers`（前 10 单手工破冰） |
| **[coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)** | Corey Haines (`@coreyhaines31`) | [MIT](https://github.com/coreyhaines31/marketingskills/blob/47035bbd89c1b472dc54c011189d234d68e9c234/LICENSE) | [`47035bb`](https://github.com/coreyhaines31/marketingskills/tree/47035bbd89c1b472dc54c011189d234d68e9c234) | Stage 8 增长与变现漏斗：`product-marketing` 共享定位底稿，以及 `copywriting`、`cro`、`ai-seo`、`launch` 转化与获客工程方法论 |
| **[anthropics/skills](https://github.com/anthropics/skills)** | Anthropic | [Apache-2.0](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/frontend-design/LICENSE.txt) *(子目录独立授权)* | [`719bc4d`](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070) | Stage 3/6 前端与动态页面实测：仅引用其各自带独立 Apache-2.0 `LICENSE.txt` 的 [`skills/frontend-design`](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/frontend-design) 与 [`skills/webapp-testing`](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/webapp-testing) |

---

## 二、可选配套生态与多 Agent 工具致谢（`./dick-pipe sync --all`）

以下 10 个优秀开源项目在 `upstream.lock.json` 中作为可选生态锚定（同样全部为 MIT 或 Apache-2.0），供跨厂商审查、单任务自治循环或多工作区并行时按需选用：

- **[openai/codex-plugin-cc](https://github.com/openai/codex-plugin-cc)**（OpenAI · [Apache-2.0](https://github.com/openai/codex-plugin-cc/blob/db52e28f4d9ded852ab3942cea316258ae4ef346/LICENSE) · [`db52e28`](https://github.com/openai/codex-plugin-cc/tree/db52e28f4d9ded852ab3942cea316258ae4ef346)）：Claude Code 内调用 Codex 进行跨厂商只读盲审（`/codex:review`）与施压挑刺（`/codex:adversarial-review`）。
- **[frankbria/ralph-claude-code](https://github.com/frankbria/ralph-claude-code)**（Frank Bria · [MIT](https://github.com/frankbria/ralph-claude-code/blob/02d7609eeaf78c924fd36fd0dd5ee6aea8fb39ea/LICENSE) · [`02d7609`](https://github.com/frankbria/ralph-claude-code/tree/02d7609eeaf78c924fd36fd0dd5ee6aea8fb39ea)）：带双条件退出检测、限流熔断与沙箱成本上限的自治循环实现；同时致敬 **Geoffrey Huntley** 提出的 [Ralph Wiggum Loop](https://ghuntley.com/ralph/) 干净上下文单任务循环范式。
- **[garrytan/gstack](https://github.com/garrytan/gstack)**（Garry Tan · [MIT](https://github.com/garrytan/gstack/blob/c6a67fe2c4ac0c2654f3573db77e96920d28e376/LICENSE) · [`c6a67fe`](https://github.com/garrytan/gstack/tree/c6a67fe2c4ac0c2654f3573db77e96920d28e376)）：`/office-hours` 零代码产品诊断门禁与 `/review` 实证触发路径 `CRITICAL` 硬阻断机制参考。
- **[github/spec-kit](https://github.com/github/spec-kit)**（GitHub · [MIT](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/LICENSE) · [`571736d`](https://github.com/github/spec-kit/tree/571736d35db0f0611f2faf90bc0703f2eb632670)）：结构化规格驱动开发流程与预设扩展体系参考。
- **[Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill)**（Leon · [MIT](https://github.com/Leonxlnx/taste-skill/blob/033b4aa63209158a6a8dd90c8a20bc2e782efbca/LICENSE) · [`033b4aa`](https://github.com/Leonxlnx/taste-skill/tree/033b4aa63209158a6a8dd90c8a20bc2e782efbca)）：前端艺术指导与文案品味备选工具包。
- **多 Agent 并行工作区与任务图生态**：**[stablyai/orca](https://github.com/stablyai/orca)**（MIT · [`a8c7560`](https://github.com/stablyai/orca/tree/a8c7560a55785257182247d9901cca5541c2ac1a)）、**[pingdotgg/t3code](https://github.com/pingdotgg/t3code)**（MIT · [`2093c11`](https://github.com/pingdotgg/t3code/tree/2093c11489739e0be73e97dfe2adf0ce3514dfff)）、**[gastownhall/beads](https://github.com/gastownhall/beads)**（MIT · [`0c7c593`](https://github.com/gastownhall/beads/tree/0c7c59330f4d47d492923af2575eee1e7051941f)）、**[generalaction/emdash](https://github.com/generalaction/emdash)**（Apache-2.0 · [`5da4280`](https://github.com/generalaction/emdash/tree/5da4280a3144473bbb83305906cabe6038774876)）、**[nimbalyst/nimbalyst](https://github.com/nimbalyst/nimbalyst)**（MIT · [`4b1df79`](https://github.com/nimbalyst/nimbalyst/tree/4b1df791b2a83d3356b9ab0ccdb0eb3ce1425162)）。

---

## 三、社区实证评测与工程防偷懒经验致谢

本管线的 4 套确定性门禁脚本（`floor_and_diff_guard.py`、`stop_hook.sh`、`verify_regression.sh`、`worktree_merge_verify.py`）以及“单点按需引用、严禁整套叠加重型 Harness”的架构原则，还得益于以下开发者的公开实测与经验分享：

- **多重 Harness 成本与质量实证评测**：**Colin Eberhardt**（Scott Logic 评测）、**Randal Olson**（42 个真实 Issue 基准对比）、**Greg Herlein**（Claude Code A/B 耗时与成本实测）、**FAUN** 技术评测。
- **确定性门禁与防篡改实践**：
  - `@reercetin`：厘清 Claude Code Stop Hook 退出码 `2` 与 Agent Plugins 标准 JSON `{"decision":"continue"}` 的协议差异；
  - `@ali7ep`：揭示“一旦模型能修改检查配置与测试本身，CI 就不再是门禁”（启发了本仓库对受保护配置、大段生产代码删除及伪装 Commit 标题的静态拦截）；
  - `@dockery1212`、`@LDT0545`、`@MikeSadofyev`、`@ivanjurashere`：只读盲审不喂作者推理、跨厂商审 Diff 轮次上限（2–3 轮防死循环）、`CLAUDE.md` 首行 `@AGENTS.md` 桥接，以及回归测试“撤掉修复必须失败”的反证纪律；
  - `@0xGently`、`@mnotpedo`、`@pranav6226`、`@iliakarpenkoai`、`@webnowdev`、`@surlymochan`、`@davidmasino1`：Git Worktree `.worktreeinclude` 环境变量同步、端口/测试库隔离、集成分支串行合并回退（启发了 `worktree_merge_verify.py`）、过夜任务三上限与“同一错误踩两次立刻改成脚本检查”；
  - `@wenlanbo`、`@Xusniddin_Q`：根 `AGENTS.md` 150 行瘦身法、“先看 3 张真实产品界面再写 UI”，以及独立开发者“砍掉 \$0 虚荣功能、直面分发获客”的实战复盘。

---

## 四、开源合规边界说明

为确保本开源仓库及下游使用者的商业合规性，以下在调研中被对比过的项目**未被纳入** `upstream.lock.json` 与生产管线：
- 无开源许可证或禁止商用的项目（如 `multica-ai/andrej-karpathy-skills` 无许可证、`hesreallyhim/awesome-claude-code` 采用 CC BY-NC-ND 仅可作外部书签索引浏览）；
- 具有强传染性条款的工具（如 `smtg-ai/claude-squad` 采用 AGPL-3.0）；
- 已归档或停止官方维护的项目（如 `gsd-build/get-shit-done`、`dagger/container-use`、`BloopAI/vibe-kanban`、`snarktank/ralph`）。

如上游作者对链接方式、署名格式或版本锚点有任何调整建议，欢迎随时提交 Issue 或 Pull Request！
