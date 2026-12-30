[English](./README.md) · **简体中文**

# `/dick` — 从一句话想法到上线挣钱的 1→8 开源 AI 工程管线

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Upstreams: MIT & Apache-2.0](https://img.shields.io/badge/Upstreams-MIT%20%7C%20Apache--2.0-success.svg)](./upstream.lock.json)

> **不要把 `superpowers`、`spec-kit`、`BMAD`、`gstack` 整套同时塞进你的 Agent**（实测耗时翻倍、Token 成本暴涨 2.8 倍且规则互搏）。  
> **`/dick`** 只向你的全局环境注册 **1 个超轻量总控 Skill**。当你输入 **`/dick <你的想法>`** 时，Agent 通过**确定性状态机**按 **Stage 1 → Stage 8** 渐进式单点引用 **13 个顶尖开源仓库中的 36 个精选子 Skill**，靠**退出码门禁**（而非相信模型嘴上说的 "Should work now"）把一个想法从商业形态裁决、架构 Spec、反 AI 味前端设计、公共接缝 TDD、反偷懒静态拦截、真浏览器狗粮验收、红蓝双队上线门禁，**一路推到真卡收款与拿下前 10 个付费客户**。

---

## 快速安装（跨平台零硬编码）

要求：`git`、`python3`（纯标准库，零 `pip` 第三方依赖）。

```bash
git clone https://github.com/ksk2kk/dick.git
cd dick

# 一键拉取 upstream.lock.json 锚定的 13 个 MIT/Apache-2.0 核心上游仓库（精确锁定 Commit SHA）、
# 构建本地无冲突子 Skill 引用池，并将唯一入口 `/dick` 注册到全局 Agent 目录
# (~/.agents/skills/dick, ~/.gemini/config/skills/dick, ~/.claude/skills/dick, ~/.codex/skills/dick)
./install.sh
```

> 如需同步可选的多 Agent / 跨厂商审查生态仓库（共 23 个仓库），运行 `./install.sh --all`。

---

## 一句话开干

在 Claude Code、OpenAI Codex、Google Antigravity、Gemini CLI 或 Cursor 中直接输入：

```text
/dick 我想做一个帮独立开发者自动监控竞品价格与落地页变动并推送告警的微 SaaS
```

* **断点续跑 / 查看当前阶段**：在项目目录输入 `/dick status` 或 `/dick resume`
* **纯后端 / CLI / API 项目（自动跳过前端 UI 阶段 3 与 6）**：告诉 Agent 走 `--skip-ui`

---

## Stage 1 → Stage 8 全链路与 GitHub 上游锚定表

所有上游项目均通过 [`upstream.lock.json`](./upstream.lock.json) 锚定官方 GitHub 仓库与精确 Commit SHA（完整版权与作者致谢见 [**`ACKNOWLEDGMENTS.zh-CN.md`**](./ACKNOWLEDGMENTS.zh-CN.md)）：

| 阶段 | 流转方式 | 解决什么核心问题 | 直接锚定的上游 GitHub 项目 & 子 Skill | 机械准出门禁（不过直接阻断） |
|---|---|---|---|---|
| **Stage 1<br>意图诊断与变现形态裁决** | `⏸ 拍板点 #1` | 防止把 10 行脚本需求盲目做成重 SaaS；第一天就定谁买单、怎么收钱、砍掉 \$0 虚荣功能 | [whawkinsiv/solo-founder-skills](https://github.com/whawkinsiv/solo-founder-skills/tree/aae41a9810ff9e99c0187535963894db2c9778f2) (`is-this-an-app`, `validate`, `pricing`) | `.dick/01-product-brief.md` 落盘（**0 行代码改动**） |
| **Stage 2<br>深度拷问、领域建模与架构 Spec** | `⏸ 拍板点 #2` | 防“做一半想一半”与追问结论丢失；预锁死公共测试接缝（Seam）与量化质量棘轮 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581) (`grill-with-docs`, `to-spec`, `to-tickets`) · [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec/tree/7c853de78c51fc31a2728296f38eae754b9798d5) (`openspec-propose`, 老仓二选一) · [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/abeb209c43eb9fff62ab078d48c16d8d11d6257c) (`constraint-driven-development`) · [ksk2kk/real](https://github.com/ksk2kk/real/tree/298b343b8433e1c0cf85ee1a5a4ddd8f67672fff) | `AGENTS.md` + `CONSTRAINTS.md` + `docs/SPEC.md` 落盘 |
| **Stage 3<br>前端定向、真素材与首屏冷审** | `⏸ 拍板点 #3` | 拒绝紫蓝渐变 AI 默认脸、假评价、假 Logo 墙与点不动的悬空假按钮 | [Nutlope/hallmark](https://github.com/Nutlope/hallmark/tree/04977e15f3dfd6ee4b74c887dac3eb52665d6c92) (新落地页) · [alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design/tree/186aea4961e30b8104580717fddaa034828336b8) (中文3方向真稿&多媒介) · [pbakaus/impeccable](https://github.com/pbakaus/impeccable/tree/98b3a9d307d5e2477bac5fba66b557c8728bf3ad) (存量UI/工作台) · [anthropics/skills](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/frontend-design) (`frontend-design`) | `docs/FRONTEND_BRIEF.md`（含全量交互 5 态表）+ 首屏真实渲染截图获批 |
| **Stage 4<br>极简编码、接缝 TDD 与并行建造** | `⚡ 自动直通` | 防过度设计乱造抽象层、防写几千个只测内部 Mock 的废单测、防无日志黑盒改动与多分支合并炸编译 | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail/tree/c01848810e995f356b91dfcf5d1d24fa8c5dda67) (`ponytail`) · [mattpocock/skills](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581) (`implement`, `tdd`) · [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/abeb209c43eb9fff62ab078d48c16d8d11d6257c) (`doubt-driven-development`) | 垂直切片提交完成 + 根目录 `DevNote/YYYY-MM-DD.md` 按时间记录当日改动 |
| **Stage 5<br>确定性反偷懒硬拦截** | `⚡ 自动直通` | 零 LLM 幻觉，静态封杀偷加 `ignore`/`.skip`、删断言、留 `TODO`、放宽配置与伪装 Commit | [obra/superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195) (`verification-before-completion` 单篇铁律) + 本仓 [`floor_and_diff_guard.py`](./pipeline/gates/floor_and_diff_guard.py) & [`verify_regression.sh`](./pipeline/gates/verify_regression.sh) | `dick_state.py` 亲自复核 `floor_and_diff_guard.py` 退出码 `0` |
| **Stage 6<br>前端反 AI 味精修与真浏览器狗粮** | `⚡ 自动直通` | 防“单测全绿但打开浏览器白屏/溢出/点不动” | [pbakaus/impeccable](https://github.com/pbakaus/impeccable/tree/98b3a9d307d5e2477bac5fba66b557c8728bf3ad) (`audit → critique → harden → polish`) · [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin/tree/0352f7cf2ca479365503629f964d7b67432e6375) (`ce-dogfood`) · [anthropics/skills](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/webapp-testing) (`webapp-testing`) | 真浏览器全链路与自动化测试**双绿**，落盘 `.dick/06-dogfood-report.md` |
| **Stage 7<br>双轴盲审、红蓝门禁与真卡收款核验** | `⏸ 拍板点 #4` | 防同模型自审放水 70% 缺陷；强制验证 5 分钟回滚、备份真恢复、真卡付款退款与双号隔离 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581) (`code-review`) · [ksk2kk/real](https://github.com/ksk2kk/real/tree/298b343b8433e1c0cf85ee1a5a4ddd8f67672fff) (`real ship`) · [whawkinsiv/solo-founder-skills](https://github.com/whawkinsiv/solo-founder-skills/tree/aae41a9810ff9e99c0187535963894db2c9778f2) (`go-live`, `secure`) · 可选 [openai/codex-plugin-cc](https://github.com/openai/codex-plugin-cc/tree/db52e28f4d9ded852ab3942cea316258ae4ef346) | `.dick/07-ship-gate.md` 达成 `VERDICT: GO` |
| **Stage 8<br>赚钱闭环：转化优化与前 10 个付费客户** | `🚀 持续变现` | 解决“24 小时能做出产品但 96% 收入 \$0”的分发难题，并防止项目半年变屎山 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/47035bbd89c1b472dc54c011189d234d68e9c234) (`product-marketing`, `copywriting`, `cro`, `ai-seo`, `launch`) · [whawkinsiv/solo-founder-skills](https://github.com/whawkinsiv/solo-founder-skills/tree/aae41a9810ff9e99c0187535963894db2c9778f2) (`first-customers`) · [ksk2kk/real](https://github.com/ksk2kk/real/tree/298b343b8433e1c0cf85ee1a5a4ddd8f67672fff) (`real audit`) | `.agents/product-marketing.md` + `.dick/08-money-playbook.md` 落盘 |

---

## 本仓库自带的 4 套零大模型确定性门禁（`pipeline/gates/`）

除了编排上游开源 Skill 外，本仓库内置 4 个纯标准库/Shell 确定性门禁工具（可通过 `./dick-pipe bootstrap <项目路径> --with-claude-hook` 一键注入任意项目）：

1. **[`floor_and_diff_guard.py`](./pipeline/gates/floor_and_diff_guard.py)**：对比基准分支扫描已提交、暂存、未暂存与未跟踪新文件，拦截新增 `@ts-ignore`/`eslint-disable`/`# noqa`、`.skip`/`.only`、删测试文件、**测试断言净减少**、`TODO`/未实现 stub/空 `catch`、硬编码密钥（自动脱敏）、`CONSTRAINTS.md` 阈值偷降、**未按时间更新 `DevNote/YYYY-MM-DD.md` 每日开发日志**、大段生产代码静默删除，以及顶着 `docs:`/`translations:` 标题偷改测试或配置的伪装 Commit。
2. **[`stop_hook.sh`](./pipeline/gates/stop_hook.sh)**：同时兼容 Claude Code（失败返回 `exit 2` + `stop_hook_active` 单轮熔断防过夜死循环）与 Agent Plugins 标准（`--protocol agent-plugins` 输出 `{"decision":"continue"}`），自动识别 Node / Rust / Go / Python 项目检查命令。
3. **[`verify_regression.sh`](./pipeline/gates/verify_regression.sh)**：修 Bug 三步反证器（带修复运行必绿 → 自动回退实现文件并清理字节码缓存后运行**必红** → 恢复修复运行必绿），彻底杜绝只测 Mock 的无效回归测试。
4. **[`worktree_merge_verify.py`](./pipeline/gates/worktree_merge_verify.py)**：多 Agent Git Worktree 分支串行合入临时集成分支，每合入一个分支即跑全套构建测试 + `floor_and_diff_guard.py`，失败自动回退问题分支，从不自动污染 `main`。

---

## CLI 速查（`./dick-pipe`）

```bash
./dick-pipe setup                  # 一键同步锚定上游 + 构建引用池 + 注册全局 /dick
./dick-pipe status                 # 检查全局软链、上游缓存、36 个子 Skill 与门禁状态
./dick-pipe stages                 # 终端打印 1→8 阶段管线详情（可加 --stage 1..8）
./dick-pipe bootstrap <project> --with-claude-hook
                                   # 给任意新/旧业务仓库注入规范模板与 4 套反偷懒门禁
./dick-pipe gate <project> --base main
                                   # 对任意 Git 仓库立即执行确定性反偷懒 + 安全静态扫描
./dick-pipe sync --latest          # （可选）将本地上游缓存推进到最新默认分支 HEAD
```

---

## 深入阅读

- [**`docs/01-upstream-workflows.zh-CN.md`**](./docs/01-upstream-workflows.zh-CN.md) ([English](./docs/01-upstream-workflows.md)) —— 全部锚定开源项目的源码级原生工作流解剖、优缺点与避坑指南。
- [**`docs/02-pipeline-guide.zh-CN.md`**](./docs/02-pipeline-guide.zh-CN.md) ([English](./docs/02-pipeline-guide.md)) —— `/dick` 状态机从想法到前 10 个付费客户的完整运转图解。
- [**`ACKNOWLEDGMENTS.zh-CN.md`**](./ACKNOWLEDGMENTS.zh-CN.md) ([English](./ACKNOWLEDGMENTS.md)) —— 完整的上游开源项目版权链接、Commit SHA 锚点与社区工程实践致谢。

---

## 致谢 (Acknowledgments)

本项目核心管线直接锚定并致敬了以下开源作品（排名不分先后）：  
[mattpocock/skills](https://github.com/mattpocock/skills) · [pbakaus/impeccable](https://github.com/pbakaus/impeccable) · [ksk2kk/real](https://github.com/ksk2kk/real) · [Nutlope/hallmark](https://github.com/Nutlope/hallmark) · [alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design) · [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) · [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) · [obra/superpowers](https://github.com/obra/superpowers) · [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin) · [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec) · [whawkinsiv/solo-founder-skills](https://github.com/whawkinsiv/solo-founder-skills) · [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) · [anthropics/skills](https://github.com/anthropics/skills)（`frontend-design` & `webapp-testing`），以及可选配套生态 [openai/codex-plugin-cc](https://github.com/openai/codex-plugin-cc) · [frankbria/ralph-claude-code](https://github.com/frankbria/ralph-claude-code) · [garrytan/gstack](https://github.com/garrytan/gstack) · [github/spec-kit](https://github.com/github/spec-kit) · [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) · [stablyai/orca](https://github.com/stablyai/orca) · [pingdotgg/t3code](https://github.com/pingdotgg/t3code) · [gastownhall/beads](https://github.com/gastownhall/beads) · [generalaction/emdash](https://github.com/generalaction/emdash) · [nimbalyst/nimbalyst](https://github.com/nimbalyst/nimbalyst)。  
完整署名、许可证链接与社区贡献者致谢请参阅 [**`ACKNOWLEDGMENTS.zh-CN.md`**](./ACKNOWLEDGMENTS.zh-CN.md)。

## License

本仓库原创编排引擎、状态机、确定性门禁脚本与文档基于 **[MIT License](./LICENSE)** 开源。上游被锚定项目各自保留其原始 MIT 或 Apache-2.0 许可证。
