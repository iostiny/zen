<!-- part: 01-skill-dist-discovery-usage | sections: 1-4 -->

# 1 什么是 Skill（What Is a Skill）

Skill 就是一条**工作流（workflow）**，而正如 Shyam Sankar 所言：“企业的原子单元，就是工作流。”[1] 一个 Skill 把一条完整工作流打包起来——可以是一份运维手册（runbook）、团队的标准作业流程，或者某位专家平时纯手工干的活；短到修改一条 Linear® 工单，长到做完一整套根因分析（root-cause analysis），全都能装进去。

落到磁盘上，一个 Skill 就是一个目录。里面的 `SKILL.md` 包含名称、简介和正文操作指令，目录里还可以附带脚本和参考文档。Agent 按**三阶段渐进加载**它，因此哪怕库里装着几千个 Skill，常驻开销也只是每个 Skill 一句极短的简介：

- **始终加载（Always loaded）：** 名称与简介，约 100 tokens。Agent 靠这段简介判断当前任务用不用得上这个 Skill。
- **运行时加载（Loaded when the skill runs）：** 正文指令，严格控制在 500 行以内。
- **按需加载（Loaded on demand）：** 配套脚本与参考文档，只有执行到真正需要它们的那一步时才读取。

![Figure 1](../figures/fig-01.png)

*Figure 1. The parts of a skill: three-stage loading (always loaded ~100 tokens, loaded when running <500 lines, and scripts/references loaded on demand).*

*图 1. Skill 的目录构成与三阶段渐进加载机制：头部元信息常驻（约 100 tokens），主体步骤在触发时加载（500 行以内），脚本与参考资料仅在具体步骤需要时按需读取。*

这套开放格式的详细定义，可以参阅 [Agent Skills specification](https://agentskills.io/)。

---

# 2 分发与治理 Skill（Distributing Skills）

我们建了一个全公司统一存放 Skill 的大本营，无论员工在哪个工具里跑 Agent，都能随手加载。实践下来，最好的载体其实就是一座 **Git® 仓库**——版本控制天然就给每个 Skill 配齐了责任人（owner）、代码评审（review）和完整的变更历史。

![Figure 2](../figures/fig-02.jpg)

*Figure 2. Skills in Uber's agent marketplace grew from 200+ in March 2026 to 5,300+ by November 2026.*

*图 2. Uber 内部 Agent Skill 市场的爆发增长曲线：从 2026 年 3 月的 200+ 个飙升至 11 月的 5,300+ 个。*

![Figure 3](../figures/fig-03.jpg)

*Figure 3. Recorded skill invocations per month across all agents surpassed 1 million in October 2026.*

*图 3. 全平台 Agent 的月度 Skill 调用量趋势：到 2026 年 10 月单月已突破 100 万次。*

**在狂飙中建立秩序：常驻层（Always-On）、核心层（Core）与领域层（Domain）**

我们的目标既要让各业务团队能毫无阻力地写 Skill，又要保证全员开箱即用一套精挑细选的默认技能。为了兼顾“快”与“稳”，我们把市场拆成三个层级；Skill 越往上“晋级”，对质量和效率的门槛就越严格。晋级必须跑过我们的 eval 评测系统，并通过一整套质量与实用性审查：

- **领域层（Domain）：** 任何团队都能开辟自己的专区，自行指定评审人。只要经过一位同事批准并跑通 CI 检查即可发布，完全不用排队等中央平台团队审批。
- **核心层（Core）：** 广受欢迎的高频 Skill 会晋升到这里。它们属于官方推荐项，由专门团队负责测试与维护，且每一次改动都要经过平台团队审核。
- **常驻层（Always-on）：** 约 100 个最通用的技能对所有人默认开启，确保新员工第一次启动 Agent 就有趁手武器，覆盖提 PR、代码评审、工具调用、数据分析与即时沟通。

![Figure 4](../figures/fig-04.png)

*Figure 4. Marketplace layout and ownership: three tiers (Domain 4,600+ skills, Core ~700 skills, Always-on ~100 skills), plugin folder layout, and the four-step PR-to-merge release flow.*

*图 4. Skill 市场的分层架构与归属治理：三大晋级层级、Plugin 插件目录结构，以及“提 PR → CI 校验 → 专区单人审批 → 合入自动分发”的四步发布流。*

**一次安装，通吃全平台 Agent**

同时拥抱多种 Agent 是 Uber 的既定策略。这是红利——大家可以根据任务特点挑最顺手的 Agent；但也是工程难题——每款 Agent 定义和安装 Skill 的方式各不相同。

为此我们自研了一款命令行工具 `aifx`，最初用来启动各类 Agent 并托管配置，后来逐步扩展到涵盖 Skill 管理、MCP 调用、可观测性（observability）以及高阶配置。`aifx` 在底层抹平了各平台在 Skill 定义和安装上的差异：人或者 Agent 只需敲 `aifx plugin add data-analyst` 就能装一整套打包好的技能组（称为 *plugin*），或者敲 `aifx skill add analyze` 装单个技能。`aifx` 会把配置记进同一份清单，下一次无论你启动哪款 Agent 都会自动同步生效——工程师在 Claude Code™、Codex™ 和 OpenCode™ 之间随意切换，手头的全套技能始终如影随形。

![Figure 5](../figures/fig-05.png)

*Figure 5. What aifx does: one CLI unifying identity, skills, MCP tool gateway, and telemetry across laptop and hosted agents.*

*图 5. `aifx` 统一命令行工具全景：一套命令打通身份认证、跨 Agent 技能同步、统一 MCP 工具网关与使用遥测。*

`aifx` 采用**分层叠加**的方式合并配置，从底到顶依次为：公司默认层 → 团队/项目组层 → 代码仓库层 → 当前工作目录层 → 个人用户层 → 本地临时覆盖层。上层只会追加 plugin、绝不会静默删掉下层，这样某个代码仓就能直接声明“凡是进这个仓干活的人都必备哪些技能”。

![Figure 6](../figures/fig-06.png)

*Figure 6. One manifest, translated for each agent: six additive configuration layers merged by `aifx agent run` into Claude Code, Codex, OpenCode, and cloud dev machines.*

*图 6. 一份清单适配所有 Agent：六层只增不减的配置在启动时自动合并，翻译成各款本地与云端 Agent 的原生配置。*

此外，`aifx` 还为工程师、数据科学家等不同岗位维护了**角色画像（personas）**，一键配齐各自默认的 Skill 与运行环境。

![Figure 7](../figures/fig-07.png)

*Figure 7. One skill repository powering every agent surface (laptop agents, Minion/Fawkes/uReview hosted agents, Cortana, and session search), with telemetry, evals, and papercuts flowing back to owners.*

*图 7. 单一 Skill 仓库驱动全端 Agent 矩阵（本地客户端、托管后台 Agent、Cortana 与会话内检索），同时把遥测、评测与缺陷报告回流给维护者。*

---

# 3 发现对的 Skill（Skill Discovery）

当仓库里躺着数千个 Skill 时，怎么帮用户精准捞出当下最趁手的那一个，就成了关键命门。我们专门做了一个叫 `find-skills` 的元技能：它能按当前工作流自动检索、下载高质量 Skill 并当场跑起来。为了托住检索质量，我们结合评测分数和真实调用量对全库 Skill 做了分类与排序，算出综合的**技能质量分（skill quality score）**。

借助公司内部的上下文图谱（context graph），任何员工都可以直接问一句：“把我同行同事都在用、但我还没用上的 Skill 推给我。”

![Figure 8](../figures/fig-08.png)

*Figure 8. How `find-skills` finds a skill: Prompt → `find-skills` → Skills MCP server → Rank by quality & context → Download and run in the same workflow.*

*图 8. `find-skills` 会话内发现流：根据用户请求经 Skills MCP 检索，按质量分与会话上下文排序后，直接下载并在当前工作流里无缝运行。*

---

# 4 度量 Skill 使用情况（Measuring Skill Usage）

我们通过在 Agent 的生命周期钩子（hooks）里接入 **OpenTelemetry** 来采集使用数据。每当会话启动或触发工具调用时，钩子就会上报事件，记录 Skill 的使用及其上下文。只要调用的工具是一个 Skill，事件就会记下技能名、版本号，以及这次触发是 Agent 自主选中的还是用户手敲命令唤起的——整个事件**不夹带任何 Prompt 文本，也不夹带任何文件内容**。

![Figure 9](../figures/fig-09.png)

*Figure 9. From an agent hook to usage dashboards, catalog ranking, and Skill Workshop pages — non-blocking background telemetry with zero prompt text or file contents.*

*图 9. 从无阻塞后台钩子到数据看板的遥测链路：每三小时聚合计算各项指标，驱动使用排行榜、检索排序与 Skill Workshop 详情页。*

基于这些事件流，我们为每个 Skill 计算出 **12 项核心度量指标**，涵盖活跃用户数、留存率、单次调用成本、耗时延迟与错误率。作者在我们的自研创作平台 **Skill Workshop** 的专属页面上就能一眼看全。

![Figure 10](../figures/fig-10.png)

*Figure 10. Twelve measures computed for each skill: Usage, Retention, Reach, Co-use, Cost, Context, Latency, Errors, Tools and models, Versions, Agent, and Installs.*

*图 10. 每个 Skill 的 12 维体检指标：覆盖使用量、28 天 3 日留存、触达广度、协同共现、单次成本、上下文注入量、P50/P90 延迟、工具报错、依赖模型与版本分发速度。*
