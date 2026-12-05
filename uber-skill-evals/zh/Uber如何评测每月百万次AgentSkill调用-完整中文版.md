# Uber 如何评测每月百万次 Agent Skill 调用

**How Uber Evals 1 Million Agent Skill Invocations a Month**

**Uber Engineering（@UberEng）著**

发布于 2026-11-23 · 原文链接：[x.com/UberEng/status/2125008806249930999](https://x.com/UberEng/status/2125008806249930999)

![Cover](figures/cover.jpg)

*Cover. Uber Engineering's map of agent skills (5K+ skills, 1M executions/month): Build → Run → Measure → Evaluate → Improve, closed by real-world feedback and reviewed fixes.*

*封面图。Uber 工程团队的 Agent Skill 全景闭环（5,000+ 技能、月均百万次调用）：构建 → 运行 → 度量 → 评测 → 改进，通过真实生产反馈驱动持续迭代。*

---

# 引言：企业级规模下的 Skill（Skills at Enterprise Scale）

所谓 **Skill（技能）**，本质上是一份 Markdown 文件，用来教会 AI Agent 把某一件具体工作干漂亮——比如提一个 Pull Request、查一遍指标数仓，或者起草每周销售演示文稿。Skill 是 [Uber 软件工厂（Uber's software factory）](https://www.uber.com/us/en/blog/efficient-software-factory/) 的核心积木之一。从 2025 年 10 月的第 1 个起步，Uber 内部的共享 Skill 市场仅用一年就飙升至超过 **5,000 个**——数千名员工亲手写过 Skill，而 Agent 单月调用 Skill 的次数已经突破 **100 万次**。

一旦迈入企业级规模，Skill 的治理、质量、效率与分发，都会瞬间引爆一系列棘手挑战，也带来巨大机会。这篇文章写给正在全公司铺开 Agent 的团队——我们把 Uber 在 AI 赋能上的实战经验，以及如何反过来用 Agent 治理 Agent 的做法，毫无保留地摊开来聊。

---

# 目录（Contents）

- [1 什么是 Skill](#1-什么是-skillwhat-is-a-skill)
- [2 分发与治理 Skill](#2-分发与治理-skilldistributing-skills)
- [3 发现对的 Skill](#3-发现对的-skillskill-discovery)
- [4 度量 Skill 使用情况](#4-度量-skill-使用情况measuring-skill-usage)
- [5 永无止境的 Skill 质量保卫战](#5-永无止境的-skill-质量保卫战the-never-ending-battle-for-skill-quality)
- [6 让 Skill 跑得更省、更高效](#6-让-skill-跑得更省更高效skill-efficiency)
- [7 持续进化：让 Agent 自己给自己提 Bug](#7-持续进化让-agent-自己给自己提-bugcontinuous-improvement-and-agents-filing-their-own-bugs)
- [8 结语](#8-结语conclusion)
- [9 要点速览](#9-要点速览tldr)
- [10 下一步方向](#10-下一步方向whats-next)
- [11 致谢与商标声明](#11-致谢与商标声明acknowledgments)
- [12 参考文献](#12-参考文献references)
- [13 作者简介](#13-作者简介written-by)

---

# 1 什么是 Skill（What Is a Skill）

Skill 就是一条**工作流（workflow）**，而正如 Shyam Sankar 所言：“企业的原子单元，就是工作流。”[1] 一个 Skill 把一条完整工作流打包起来——可以是一份运维手册（runbook）、团队的标准作业流程，或者某位专家平时纯手工干的活；短到修改一条 Linear® 工单，长到做完一整套根因分析（root-cause analysis），全都能装进去。

落到磁盘上，一个 Skill 就是一个目录。里面的 `SKILL.md` 包含名称、简介和正文操作指令，目录里还可以附带脚本和参考文档。Agent 按**三阶段渐进加载**它，因此哪怕库里装着几千个 Skill，常驻开销也只是每个 Skill 一句极短的简介：

- **始终加载（Always loaded）：** 名称与简介，约 100 tokens。Agent 靠这段简介判断当前任务用不用得上这个 Skill。
- **运行时加载（Loaded when the skill runs）：** 正文指令，严格控制在 500 行以内。
- **按需加载（Loaded on demand）：** 配套脚本与参考文档，只有执行到真正需要它们的那一步时才读取。

![Figure 1](figures/fig-01.png)

*Figure 1. The parts of a skill: three-stage loading (always loaded ~100 tokens, loaded when running <500 lines, and scripts/references loaded on demand).*

*图 1. Skill 的目录构成与三阶段渐进加载机制：头部元信息常驻（约 100 tokens），主体步骤在触发时加载（500 行以内），脚本与参考资料仅在具体步骤需要时按需读取。*

这套开放格式的详细定义，可以参阅 [Agent Skills specification](https://agentskills.io/)。

---

# 2 分发与治理 Skill（Distributing Skills）

我们建了一个全公司统一存放 Skill 的大本营，无论员工在哪个工具里跑 Agent，都能随手加载。实践下来，最好的载体其实就是一座 **Git® 仓库**——版本控制天然就给每个 Skill 配齐了责任人（owner）、代码评审（review）和完整的变更历史。

![Figure 2](figures/fig-02.jpg)

*Figure 2. Skills in Uber's agent marketplace grew from 200+ in March 2026 to 5,300+ by November 2026.*

*图 2. Uber 内部 Agent Skill 市场的爆发增长曲线：从 2026 年 3 月的 200+ 个飙升至 11 月的 5,300+ 个。*

![Figure 3](figures/fig-03.jpg)

*Figure 3. Recorded skill invocations per month across all agents surpassed 1 million in October 2026.*

*图 3. 全平台 Agent 的月度 Skill 调用量趋势：到 2026 年 10 月单月已突破 100 万次。*

**在狂飙中建立秩序：常驻层（Always-On）、核心层（Core）与领域层（Domain）**

我们的目标既要让各业务团队能毫无阻力地写 Skill，又要保证全员开箱即用一套精挑细选的默认技能。为了兼顾“快”与“稳”，我们把市场拆成三个层级；Skill 越往上“晋级”，对质量和效率的门槛就越严格。晋级必须跑过我们的 eval 评测系统，并通过一整套质量与实用性审查：

- **领域层（Domain）：** 任何团队都能开辟自己的专区，自行指定评审人。只要经过一位同事批准并跑通 CI 检查即可发布，完全不用排队等中央平台团队审批。
- **核心层（Core）：** 广受欢迎的高频 Skill 会晋升到这里。它们属于官方推荐项，由专门团队负责测试与维护，且每一次改动都要经过平台团队审核。
- **常驻层（Always-on）：** 约 100 个最通用的技能对所有人默认开启，确保新员工第一次启动 Agent 就有趁手武器，覆盖提 PR、代码评审、工具调用、数据分析与即时沟通。

![Figure 4](figures/fig-04.png)

*Figure 4. Marketplace layout and ownership: three tiers (Domain 4,600+ skills, Core ~700 skills, Always-on ~100 skills), plugin folder layout, and the four-step PR-to-merge release flow.*

*图 4. Skill 市场的分层架构与归属治理：三大晋级层级、Plugin 插件目录结构，以及“提 PR → CI 校验 → 专区单人审批 → 合入自动分发”的四步发布流。*

**一次安装，通吃全平台 Agent**

同时拥抱多种 Agent 是 Uber 的既定策略。这是红利——大家可以根据任务特点挑最顺手的 Agent；但也是工程难题——每款 Agent 定义和安装 Skill 的方式各不相同。

为此我们自研了一款命令行工具 `aifx`，最初用来启动各类 Agent 并托管配置，后来逐步扩展到涵盖 Skill 管理、MCP 调用、可观测性（observability）以及高阶配置。`aifx` 在底层抹平了各平台在 Skill 定义和安装上的差异：人或者 Agent 只需敲 `aifx plugin add data-analyst` 就能装一整套打包好的技能组（称为 *plugin*），或者敲 `aifx skill add analyze` 装单个技能。`aifx` 会把配置记进同一份清单，下一次无论你启动哪款 Agent 都会自动同步生效——工程师在 Claude Code™、Codex™ 和 OpenCode™ 之间随意切换，手头的全套技能始终如影随形。

![Figure 5](figures/fig-05.png)

*Figure 5. What aifx does: one CLI unifying identity, skills, MCP tool gateway, and telemetry across laptop and hosted agents.*

*图 5. `aifx` 统一命令行工具全景：一套命令打通身份认证、跨 Agent 技能同步、统一 MCP 工具网关与使用遥测。*

`aifx` 采用**分层叠加**的方式合并配置，从底到顶依次为：公司默认层 → 团队/项目组层 → 代码仓库层 → 当前工作目录层 → 个人用户层 → 本地临时覆盖层。上层只会追加 plugin、绝不会静默删掉下层，这样某个代码仓就能直接声明“凡是进这个仓干活的人都必备哪些技能”。

![Figure 6](figures/fig-06.png)

*Figure 6. One manifest, translated for each agent: six additive configuration layers merged by `aifx agent run` into Claude Code, Codex, OpenCode, and cloud dev machines.*

*图 6. 一份清单适配所有 Agent：六层只增不减的配置在启动时自动合并，翻译成各款本地与云端 Agent 的原生配置。*

此外，`aifx` 还为工程师、数据科学家等不同岗位维护了**角色画像（personas）**，一键配齐各自默认的 Skill 与运行环境。

![Figure 7](figures/fig-07.png)

*Figure 7. One skill repository powering every agent surface (laptop agents, Minion/Fawkes/uReview hosted agents, Cortana, and session search), with telemetry, evals, and papercuts flowing back to owners.*

*图 7. 单一 Skill 仓库驱动全端 Agent 矩阵（本地客户端、托管后台 Agent、Cortana 与会话内检索），同时把遥测、评测与缺陷报告回流给维护者。*

---

# 3 发现对的 Skill（Skill Discovery）

当仓库里躺着数千个 Skill 时，怎么帮用户精准捞出当下最趁手的那一个，就成了关键命门。我们专门做了一个叫 `find-skills` 的元技能：它能按当前工作流自动检索、下载高质量 Skill 并当场跑起来。为了托住检索质量，我们结合评测分数和真实调用量对全库 Skill 做了分类与排序，算出综合的**技能质量分（skill quality score）**。

借助公司内部的上下文图谱（context graph），任何员工都可以直接问一句：“把我同行同事都在用、但我还没用上的 Skill 推给我。”

![Figure 8](figures/fig-08.png)

*Figure 8. How `find-skills` finds a skill: Prompt → `find-skills` → Skills MCP server → Rank by quality & context → Download and run in the same workflow.*

*图 8. `find-skills` 会话内发现流：根据用户请求经 Skills MCP 检索，按质量分与会话上下文排序后，直接下载并在当前工作流里无缝运行。*

---

# 4 度量 Skill 使用情况（Measuring Skill Usage）

我们通过在 Agent 的生命周期钩子（hooks）里接入 **OpenTelemetry** 来采集使用数据。每当会话启动或触发工具调用时，钩子就会上报事件，记录 Skill 的使用及其上下文。只要调用的工具是一个 Skill，事件就会记下技能名、版本号，以及这次触发是 Agent 自主选中的还是用户手敲命令唤起的——整个事件**不夹带任何 Prompt 文本，也不夹带任何文件内容**。

![Figure 9](figures/fig-09.png)

*Figure 9. From an agent hook to usage dashboards, catalog ranking, and Skill Workshop pages — non-blocking background telemetry with zero prompt text or file contents.*

*图 9. 从无阻塞后台钩子到数据看板的遥测链路：每三小时聚合计算各项指标，驱动使用排行榜、检索排序与 Skill Workshop 详情页。*

基于这些事件流，我们为每个 Skill 计算出 **12 项核心度量指标**，涵盖活跃用户数、留存率、单次调用成本、耗时延迟与错误率。作者在我们的自研创作平台 **Skill Workshop** 的专属页面上就能一眼看全。

![Figure 10](figures/fig-10.png)

*Figure 10. Twelve measures computed for each skill: Usage, Retention, Reach, Co-use, Cost, Context, Latency, Errors, Tools and models, Versions, Agent, and Installs.*

*图 10. 每个 Skill 的 12 维体检指标：覆盖使用量、28 天 3 日留存、触达广度、协同共现、单次成本、上下文注入量、P50/P90 延迟、工具报错、依赖模型与版本分发速度。*

---

# 5 永无止境的 Skill 质量保卫战（The Never-Ending Battle for Skill Quality）

Skill 编排出来的 Agent 工作流，面临的挑战和通用 Agent 本身截然不同：它们必须扛住千变万化的上下文、必须处理那些需要人类主观判断才分得出对错的业务领域，还得横跨五花八门的 Agent 运行环境。为此我们打造了 **Skill Workshop**（同时提供插件和 Web 应用），帮助作者与使用者用科学实验、系统化评测和真实反馈，把 Skill 持续打磨到位。

**Skill Workshop：管理技能的完整生命周期**

每个 Skill 都有自己的生命周期：作者写出来、测过关、发上市场；接着根据真实生产跑出来的记录不断打磨升级，直到某天新一代基础模型强到不再需要它，便光荣退役。Skill Workshop 为每一个阶段都配好了专属工作流，也为每个 Skill 建了一张实时呈现使用量、成本和质量分的看板页。

**一个好 Skill，必须从一份清晰严谨的 `spec` 起步。** 底层模型和运行底座（harnesses）换代飞快，我们希望在反复迭代实现细节的同时，Skill 依然稳稳好用。这份 `spec` 死死锁住了 Skill 的核心意图：目标是什么、产出是什么、哪些工具动作必须做或严禁做、以及适配哪些 Agent 与模型。Skill Workshop 会直接从 `spec` 编译出 `SKILL.md` 和配套测试 Prompt；一旦底层模型或 Agent 更新，一键重新编译即可。

![Figure 11](figures/fig-11.png)

*Figure 11. Skill Workshop: one telemetry page per skill plus three workflow groups — Discover (prompt mining & gap audit), Review (42-check linter, unit tests, local & clean-room evals), and Improve (trace failures & determinism refactor).*

*图 11. Skill Workshop 架构：顶栏呈现单技能生产指标，下方串联“发现（挖掘真实 Prompt 与缺口）→ 评审（42 项 Linter、单测、本地与洁净室评测）→ 改进（基于 Trace 排错与确定性脚本重构）”三组工作流。*

**把 Skill 的“代码坏味道”提炼成 Linter**

我们把写好 Skill 的实战心得、踩过的坑、学术论文和各家模型提示词指南，统统提炼成了一套非过即挂（pass-or-fail）的静态检查器（linter）。其中最立竿见影的几条规则包括：

- 步骤必须明确编号，每一步只聚焦一个单一目标，且至少带有某种“软校验”手段；
- 每一步给出具体可执行的命令，并在迈入下一步前先检查执行结果；
- 必须包含专门的**错误恢复（error recovery）**章节，用表格列出常见故障与对应解法——光写一句“重试一下”绝不算数。

**系统化评测（Evals）**

只靠人工口头反馈远远不够，我们必须在多种 Agent 终端上建立自动化评测体系，并亲手标注了一批测试 Prompt 和运行时环境。我们对一套健康评测集的配比建议是：**5% 黄金标准用例（golden cases）**（固定输入、明确预期输出、工具层打桩 mock）、**80% 真实 Prompt 轨迹评测（trajectory）**，外加 **15% 作者人工评审**。所谓**轨迹（trajectory）**，衡量的就是 Agent 有没有按正确的顺序、调用了正确的 Skill 和工具。

![Figure 12](figures/fig-12.png)

*Figure 12. Eval prompt composition (5% golden cases, 80% real prompts graded on trajectory, 15% author-judged) and execution environments (clean-room eval, local eval, and unit tests/linter).*

*图 12. 评测集黄金配比（5% 黄金用例 + 80% 真实轨迹评测 + 15% 作者抽检）与三层验证环境（洁净室评测、本地实跑、单测与 Linter）。*

我们在三个环境里跑评测：后台 Agent 平台 **Minion**、托管 Agent 沙箱 **AES**，以及远程开发机 **devpods**。引入“洁净室（clean room）”机制能第一时间抓出隐藏在作者自己笔记本里的环境依赖——就像总有程序员嘟囔“在我电脑上明明能跑啊”，强行拉到远程隔离环境一跑，立马暴露出一堆暗坑：有的 Skill 偷偷依赖本地特定文件路径、缓存文档，或者特定操作系统的命令行工具。

面对非确定性的大模型，做 Eval 依然是“一半艺术、一半科学”。按我们的实战经验，**通过率落在 70%–90% 之间的评测集，往往比 100% 全绿的更有价值。** 模型的回答会有波动，AI 裁判也一样；如果一套评测次次 100% 通过，很可能说明你的考题太松，根本捕捉不到回答里真正要命的退化。

判定一次 Eval 过不过关，本质上是想清楚**什么才真正重要**：措辞必须一字不差吗？哪些改动不影响核心语义？单靠 Agent 自己很难稳定拿捏这条界线——它们经常死抠无关紧要的格式细节，却放过了一段格式工整但一本正经胡说八道的严重幻觉。

**大模型当裁判（LLM-as-judge）**要想靠谱，离不开一份人类亲手标注的基准集。Skill 作者必须自己建基准集、从真实用户手里收集样本，并反复人工校准打分——这也是我们把评测集刻意拆成黄金集、真实 Prompt 和作者自建用例的原因。

**轨迹评测（Trajectory eval）**盯住的是“Agent 试图干什么、为什么这么干”，而不只盯着最终答案：它有没有按预期调用 MCP 和标准流程？有没有查对那张表、读对那份 Google Doc、查过上下文图谱？出错时有没有去翻错误恢复指南？我们把“结果分”和“轨迹分”绑在一起，综合裁定每一次 Skill 改动是进是退。

**有时少即是多：消融实验（Ablation）**

我们在隔离的评测环境里，用完全相同的输入做减法实验——既测删掉部分指令文字，也测直接拿掉整个 Skill。测整个 Skill 时，同一批真实 Prompt 跑两遍（一遍带 Skill、一遍不带），交给盲评裁判二选一。我们把高频 Skill 挨个测了“全开 / 全关 / 只留部分章节”。**随着基础模型越来越聪明，多余的啰嗦指令反而可能拖慢甚至拉低表现**，所以我们也会定期测试删减 Skill 里的文字。

![Figure 13](figures/fig-13.jpg)

*Figure 13. Skill ablation results across 11 popular skills: domain-specific access skills (document download 91%, internal site reader 89%, context graph 87%, warehouse queries 87%) clearly help, while generic tasks like code search (49%) and tool discovery (48%) fall inside the noise band ("absorbed" by the base model).*

*图 13. 11 个热门 Skill 的消融实验胜率对比：凡是提供“内部专有知识与通道”的技能（文档下载 91%、内网读取 89%、数仓查询 87%）显著提效；而代码搜索（49%）、工具发现（48%）等通用能力已被新一代基座模型原生吸收（Absorbed）。*

在绝大多数案例里，加载 Skill 不仅让任务成功率更高，还更省钱。收益最大的，恰恰是那些**交给 Agent 一些它靠自己很难找到或理解的专属能力**的 Skill——比如访问内部加密文档，或按公司规范跑数仓查询。

---

# 6 让 Skill 跑得更省、更高效（Skill Efficiency）

有了 Skill，一项任务的成本就变得可精确度量，于是我们把越来越多会话引导到标准 Skill 上。不挂 Skill 的会话就像无头苍蝇——东试西试、查错数据表、把工具参数调得一团糟；挂上 Skill，一次拿到正确答案且高效完工的概率直线上升。在我们对“数仓查询 Skill”的消融实验中，**不带 Skill 的会话多发了 13% 的工具调用、工具报错次数飙升到 6 倍、耗时多出 31%；而在盲评对比中，带 Skill 的答案拿下了 87% 的胜率。**

当然，提质的 Skill 也有代价：它的指令正文、工具调用和返回结果全会塞进 Agent 的上下文窗口（context），而**会话里接下来的每一轮对话，都要反复为这段膨胀的上下文买单**。因此我们精确核算每个 Skill 的账单，并用几根硬杠杆把成本压下来。

**如何精确核算单个 Skill 的调用成本**

Agent 会持续累计当前会话至今的总花费，遥测系统会定期打快照上报。每当 Agent 调用一个 Skill 时，我们取调用前的最后一次快照和调用后的第一次快照相减，差值就是这次 Skill 调用的直接花费。把每天某个 Skill 的所有调用花费加总，再除以调用次数，就得到它的**单次调用平均成本（cost per invocation）**。

这个数字囊括了模型读取 Skill、后续推理轮次以及时间窗口内全部关联工具调用的账单。我们靠它定位烧钱大户，并在每次优化前后做硬核对比。

**我们压降 Skill 成本的四根杠杆**

我们专门设了一支中心效率团队盯死所有高频 Skill，而平台负责人则像管理核心 UI 或软件模块一样对 Skill 负全责，直接背质量和效率 KPI：

- **能用代码解决的，绝不交给 LLM。** 凡是固定不变的确定性步骤一律写进脚本去跑，省得模型每次把所有工具定义和海量返回体全读进脑子。这就是下面详述的 **Code Mode**。
- **把 Skill 放进更便宜模型的 Worker 子代理里跑。** Skill 派发一个子代理（subagent），调用方按难度选模型——简单查数用小模型，复杂关联分析再用顶级模型。庞大的工具返回体全部锁死在 Worker 自己的上下文里，只把一份篇幅受限的精简摘要交回主会话，后续轮次再也不用替它反复付 Token 费。一轮优化前后实测，某链路追踪 Skill 的单次成本直降 **46%**；而另一个部署 Skill 首周没见下降——所以我们坚持每改一个 Skill 都拿数据验明正身。
- **在 Skill 加载时就预跑脚本。** 如果某项查询结果体积很小且每次必用，直接在 Skill 加载瞬间顺手把脚本跑完、把输出嵌进 Prompt，生生省掉一整轮模型交互。某检索 Skill 就此从 4 轮压到 3 轮，平均成本直降 **32%**。
- **把轮询（polling）踢出主会话。** 在我们花费最高的 20 个会话里，光是等通知、刷状态就烧掉了大约三分之一的账单。去年九月，我们把 PR 监控 Skill 的轮询逻辑剥离到了跑在廉价模型上的后台 Agent 里。

**Code Mode：凡确定性工作，能写代码就别调 LLM**

对于确定性任务，代码比大模型更便宜、更好测、结果也更稳。我们发现海量 Token 都白白烧在了高度重复的工具调用上：跑查询读结果、收发 Slack® 消息、搜远程代码、收发邮件。Agent 明明只要最终那一丁点结果，却被迫把整套工具定义和整块原始返回体全塞进 LLM 上下文里硬转，既慢又贵。

LLM 客户端默认的 MCP 安装方式更是雪上加霜——它会在每一次请求里把所有工具的完整描述全量塞进去。一旦接入超过 100 个工具，**用户连一个字都还没敲，光工具定义就已经白白吃掉了 50,000 到 70,000 tokens！**

受 [Cloudflare 的 Code Mode](https://blog.cloudflare.com/code-mode/) 启发，我们把这些高频流程统统搬进了实用脚本里，通过统一网关调工具。在我们的架构下，彻底省去了预加载海量工具定义的开销，而且 Agent 可以按需只读取返回文件里真正关心的那几行。这套脚本一举拉高了核心流程的成功率，同时大幅压低了延迟和成本。

这些 Code Mode Skill 随后沉淀成了基础工具包，公司里其他 Skill 直接按名字引用它们，天然复用高质量的底层实现。同时，我们在 Skill 和 Plugin 里明令**禁止塞入 `.mcp.json` 文件**（防止私自挂载工具服务拖垮全局上下文）。

![Figure 14](figures/fig-14.png)

*Figure 14. Standard tool server vs. Code Mode on a 50-row wide-table query: preloading 100+ tool definitions plus inline results burns ~1.4M tokens, while invoking via `aifx mcp call` and reading only needed lines from a result file takes ~900 tokens.*

*图 14. 传统 MCP 工具挂载 vs. Code Mode 实测对比：同样查询宽表 50 行数据，传统方式因全量预加载工具定义 + 内联返回体狂烧约 140 万 tokens；改用 `aifx mcp call` 落盘结果文件、Agent 按需摘读后，仅消耗约 900 tokens！*

---

# 7 持续进化：让 Agent 自己给自己提 Bug（Continuous Improvement and Agents Filing Their Own Bugs）

一个 Skill 随时可能因为一千种理由突然失灵：底层模型升级改了读指令的习惯、某个命令行工具换了参数名、或者运行底座改了执行逻辑。

关键在于：**Agent 自己其实清清楚楚什么时候某个 Skill、工具或流程不好使了。** 当它为了按你的要求干活，硬生生跟一个莫名其妙的报错搏斗了 100 轮，它心里门儿清——它亲眼看见帮助文档里写着的参数被工具拒收、命令明明报错却返回退出码 `0`，或者本该命中结果的查询莫名其妙返回空值。

Agent 有时确实能靠绕路把活糊弄过去，但代价是白白烧掉一大把 Token 和宝贵的上下文。我们发现，只要全员挂载一个常驻 Skill，让 Agent 把自己亲身碰到的摩擦和 Bug 直接上报出来，就能瞬间启动一只极其强劲的**自进化飞轮**。

**问题发现（Problem Discovery）**

我们把每一份这类报告叫做一条 **papercut（体验毛刺）**。Agent 通过常驻技能 `log-papercut` 提交报告——因为默认全局可见，任何 Agent 撞墙时不用人催就会主动立项上报。这不仅造福未来的会话，甚至能当场帮到正在踩坑的本次会话：Agent 知道环境有时确实会出幺蛾子，学会察觉自己正在原地打转，甚至能顺手查一查以前其他 Agent 是怎么绕过同一个坑的。

每份报告都会结构化写清：Agent 试图做什么、原本预期什么、实际发生了什么，以及它认为该怎么修。所有报告汇聚到同一张大盘里，按 Skill 自动归类。

![Figure 15](figures/fig-15.png)

*Figure 15. The parts of a papercut: structured fields (text, kind, ref, signature, blocked, agent) plus an actionable report detailing what the agent tried, expected, observed, worked around, and recommends fixing.*

*图 15. 一份 `papercut` 故障报告的完整结构：上方记录精炼故障特征字段，下方还原“试图做什么 → 跑了什么命令 → 预期是什么 → 实际发生了什么 → 临时绕法 → 修复建议”，直接喂给维护者。*

**问题闭环（Problem Resolution）**

一条 `papercut` 进入流水线后，会经历**归类聚类 → 分诊立项 → 根因分析 → 生成修复 → 跑评测验证 → 人工审批**。修复发上线后，系统还会持续监控线上指标、确认没有引发回归，才会最终关单。

![Figure 16](figures/fig-16.jpg)

*Figure 16. From papercut to released fix: 01 Capture → 02 Promote (human) → 03 Case and baseline → 04 Fix and review (human) → 05 Rerun on merged version → 06 Close (reopens automatically if a matching papercut regresses).*

*图 16. 从毛刺上报到发布修复的六步闭环：Agent 会话内捕获 → 人工一键升级立项 → Agent 写用例测基线 → Agent 提修复 PR、负责人评审合入 → 合并后重跑验证 → 关单（若后续再次捕获同类毛刺则自动重开）。*

短短三个月，Agent 们就自己提交了**数千条** `papercut`，其中数百条已经完成修复，大幅提升了工作流稳定性与 Token 效率。下面挑几条挺有意思的真实修复案例：

- 提 PR 的 Skill 把 commit message 写进了同一个共享临时文件，导致两个并发会话把彼此的 PR 说明给改乱了；
- 某个部署 Skill 教 Agent 传“秒级时间戳”，可后端 API 实际要的是“毫秒级”；
- 某个配置查询 Skill 在请求的 key 不存在时，竟然不报错，而是静默返回了另一条毫不相干的属性；
- 某个 PR Skill 在一个压根没配 CI 的仓库里傻等 CI 检查，反复撞 404 直到超时。

**人类反馈信号（Human Signals）**

除了 Agent 自己的体感，我们在会话之外同样引入了人类评审信号。在 Uber 的自动化软件维护工厂 **Fawkes** 里，代码维护 Skill 会自动提 PR；只要某个 PR 收到了人工修改评论、经历了反复打磨，或者直接被拒，我们就会立刻把这些信号反哺回去优化生成它的 Skill，并把被拦截的 PR 直接沉淀进 Eval 评测集。这套打法已经被我们复制到了公司各个业务线和 Agent 平台上。

---

# 8 结语（Conclusion）

Skill 真正把“白纸黑字的文字”转化成了“可执行、可验收的行动与结果”。随着调用量暴涨、基础模型持续跃迁，我们的重心正从“怎么把 Skill 写出来”，全面转向**“如何守住 Skill 的质量与做好评测”**。眼下依然悬而未决的硬骨头，是如何评测那些**运行频率极低、但一旦出错后果极重、又极难客观裁定**的高风险工作流。顺着这个方向，我们正持续重注轨迹与调用链（trace）分析、结构化人工标注，以及智能技能路由。

---

# 9 要点速览（TL;DR）

- **一套格式、一座仓库，通吃所有 Agent。** 同一份 Skill 既能在工程师笔记本上的 Claude Code™、OpenAI Codex™、OpenCode™ 和 Cursor® 里跑，也能在公司所有云端托管 Agent 里跑；统一命令行工具 `aifx` 接管全端身份、技能分发与 MCP 连接。
- **Skill 面向全员，不只是工程师的玩具。** 工程师拿它做根因分析和实验解读，非研发团队同样拿它拉业务指标、起草评审文档、帮客户经理回复商户工单。
- **先写 `spec`。** 用 `spec.md` 钉死 Skill 的目标产出及支持的 Agent 与模型；创作工具 Skill Workshop 据此编译出 `SKILL.md` 与测试 Prompt，确保模型和工具换代时技能不失效。
- **有时少即是多。** 同一批真实 Prompt 跑“开 Skill / 关 Skill”消融盲评——模型变强后，一部分老 Skill 必须瘦身甚至光荣退役。
- **从真实 Trace 里迭代 Skill。** 作者翻看自己会话里 Skill 真实翻车的地方，把每一次失败直接转化成一条永久测试用例。
- **让 Agent 自己给自己提 Bug。** 只要撞上失效参数、过时文档或静默报错，Agent 就会自动提交一份结构化的 *papercut* 报告，直达对应责任人。

---

# 10 下一步方向（What's Next?）

下面这些方向，是我们接下来正全力攻坚的重点：

- **给 Skill 跑 A/B 测试。** 我们打算大规模对 Skill 内容做 A/B 实验，从而像发布核心线上服务一样，给关键 Skill 做金丝雀灰度（canary）。
- **按模型家族分别编译 Skill。** 随着各家大模型的提示词偏好逐渐分化，我们发现不同措辞与篇幅的 `SKILL.md` 在不同模型家族上的表现差异明显。
- **采集并深度挖掘 Skill 运行 Trace。** 按 Eval 维度为海量会话建立索引，记录用户原始意图、执行过程、踩过哪些坑、最终成没成，从中提炼“哪里该修”以及“哪些神级最佳实践值得推广给更多人”。
- **主动推荐 Skill。** 不再等用户自己搜，直接精准提示“你当下就该用这几个 Skill”。
- **统一任务路由器（Task Router）。** 无论用户想干什么，只需向同一个入口开口，由路由器自动匹配最合适的 Agent、Skill 与上下文。

---

# 11 致谢与商标声明（Acknowledgments）

这项成果凝聚了 AIFX、Developer Platform、Michelangelo、uReview、Fawkes、Minion、Cortana、Agentic XP 与 Conan AI 团队，以及 Uber 内部数百位编写并维护市场 Skill 的工程师的共同心血。

*封面图致谢：由 ChatGPT 生成。*

*Anthropic® 为 Anthropic PBC 注册商标；Claude Code™ 与 Claude® 为 Anthropic, PBC 商标。*

*Cloudflare® 为 Cloudflare, Inc. 注册商标。*

*Cursor® 为 Anysphere, Inc. 注册商标。*

*Git 及 Git 徽标为 Software Freedom Conservancy, Inc.（Git 项目在美国及其他国家/地区的依托机构）的注册商标或商标。*

*Linear 为 Linear Orbit, Inc. 注册商标。*

*OpenCode™ 为 Anomaly Innovations, Inc. 商标。*

*OpenAI®、OpenAI Codex™ 及其徽标为 OpenAI® 注册商标。*

*Slack® 为 Slack Technologies, Inc. 注册商标及服务标志。*

*其余所有产品名称、徽标及品牌均归其各自所有者所有。*

---

# 12 参考文献（References）

1. Shyam Sankar 接受 Ben Thompson 访谈，*Stratechery*，2026 年 10 月 29 日。

---

# 13 作者简介（Written By）

- [**Andrew Mager**](https://x.com/Mager)：Uber Frontier Tech Labs 主任工程师（Staff Engineer），负责打造 Software Factory Playbook 与 Uber Skill 平台，助力产品团队借助 spec 驱动、Agent 执行的开发模式加速交付。
- [**Jason Varbedian**](https://x.com/JasonVarbedian)：Uber Mobility Applied AI 工程师，专注于 Agent 工作流、评测体系（evals）以及以 Agent 为核心的产品交付。
- [**Uday Kiran Medisetty**](https://x.com/udaykiran)：Uber 副总裁、杰出工程师（VP, Distinguished Engineer），主导全公司工程效能演进（涵盖 Agent 编程、AI 调试、代码评审与大规模重构），并联合牵头塑造 Uber 架构、工程文化与标准的公司级技术社区。

官方博客原文：[uber.com/us/en/blog/optimizing-ubers-agent-skills](https://www.uber.com/us/en/blog/optimizing-ubers-agent-skills/)
