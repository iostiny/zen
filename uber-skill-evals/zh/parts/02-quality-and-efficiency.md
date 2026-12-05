<!-- part: 02-quality-and-efficiency | sections: 5-6 -->

# 5 永无止境的 Skill 质量保卫战（The Never-Ending Battle for Skill Quality）

Skill 编排出来的 Agent 工作流，面临的挑战和通用 Agent 本身截然不同：它们必须扛住千变万化的上下文、必须处理那些需要人类主观判断才分得出对错的业务领域，还得横跨五花八门的 Agent 运行环境。为此我们打造了 **Skill Workshop**（同时提供插件和 Web 应用），帮助作者与使用者用科学实验、系统化评测和真实反馈，把 Skill 持续打磨到位。

**Skill Workshop：管理技能的完整生命周期**

每个 Skill 都有自己的生命周期：作者写出来、测过关、发上市场；接着根据真实生产跑出来的记录不断打磨升级，直到某天新一代基础模型强到不再需要它，便光荣退役。Skill Workshop 为每一个阶段都配好了专属工作流，也为每个 Skill 建了一张实时呈现使用量、成本和质量分的看板页。

**一个好 Skill，必须从一份清晰严谨的 `spec` 起步。** 底层模型和运行底座（harnesses）换代飞快，我们希望在反复迭代实现细节的同时，Skill 依然稳稳好用。这份 `spec` 死死锁住了 Skill 的核心意图：目标是什么、产出是什么、哪些工具动作必须做或严禁做、以及适配哪些 Agent 与模型。Skill Workshop 会直接从 `spec` 编译出 `SKILL.md` 和配套测试 Prompt；一旦底层模型或 Agent 更新，一键重新编译即可。

![Figure 11](../figures/fig-11.png)

*Figure 11. Skill Workshop: one telemetry page per skill plus three workflow groups — Discover (prompt mining & gap audit), Review (42-check linter, unit tests, local & clean-room evals), and Improve (trace failures & determinism refactor).*

*图 11. Skill Workshop 架构：顶栏呈现单技能生产指标，下方串联“发现（挖掘真实 Prompt 与缺口）→ 评审（42 项 Linter、单测、本地与洁净室评测）→ 改进（基于 Trace 排错与确定性脚本重构）”三组工作流。*

**把 Skill 的“代码坏味道”提炼成 Linter**

我们把写好 Skill 的实战心得、踩过的坑、学术论文和各家模型提示词指南，统统提炼成了一套非过即挂（pass-or-fail）的静态检查器（linter）。其中最立竿见影的几条规则包括：

- 步骤必须明确编号，每一步只聚焦一个单一目标，且至少带有某种“软校验”手段；
- 每一步给出具体可执行的命令，并在迈入下一步前先检查执行结果；
- 必须包含专门的**错误恢复（error recovery）**章节，用表格列出常见故障与对应解法——光写一句“重试一下”绝不算数。

**系统化评测（Evals）**

只靠人工口头反馈远远不够，我们必须在多种 Agent 终端上建立自动化评测体系，并亲手标注了一批测试 Prompt 和运行时环境。我们对一套健康评测集的配比建议是：**5% 黄金标准用例（golden cases）**（固定输入、明确预期输出、工具层打桩 mock）、**80% 真实 Prompt 轨迹评测（trajectory）**，外加 **15% 作者人工评审**。所谓**轨迹（trajectory）**，衡量的就是 Agent 有没有按正确的顺序、调用了正确的 Skill 和工具。

![Figure 12](../figures/fig-12.png)

*Figure 12. Eval prompt composition (5% golden cases, 80% real prompts graded on trajectory, 15% author-judged) and execution environments (clean-room eval, local eval, and unit tests/linter).*

*图 12. 评测集黄金配比（5% 黄金用例 + 80% 真实轨迹评测 + 15% 作者抽检）与三层验证环境（洁净室评测、本地实跑、单测与 Linter）。*

我们在三个环境里跑评测：后台 Agent 平台 **Minion**、托管 Agent 沙箱 **AES**，以及远程开发机 **devpods**。引入“洁净室（clean room）”机制能第一时间抓出隐藏在作者自己笔记本里的环境依赖——就像总有程序员嘟囔“在我电脑上明明能跑啊”，强行拉到远程隔离环境一跑，立马暴露出一堆暗坑：有的 Skill 偷偷依赖本地特定文件路径、缓存文档，或者特定操作系统的命令行工具。

面对非确定性的大模型，做 Eval 依然是“一半艺术、一半科学”。按我们的实战经验，**通过率落在 70%–90% 之间的评测集，往往比 100% 全绿的更有价值。** 模型的回答会有波动，AI 裁判也一样；如果一套评测次次 100% 通过，很可能说明你的考题太松，根本捕捉不到回答里真正要命的退化。

判定一次 Eval 过不过关，本质上是想清楚**什么才真正重要**：措辞必须一字不差吗？哪些改动不影响核心语义？单靠 Agent 自己很难稳定拿捏这条界线——它们经常死抠无关紧要的格式细节，却放过了一段格式工整但一本正经胡说八道的严重幻觉。

**大模型当裁判（LLM-as-judge）**要想靠谱，离不开一份人类亲手标注的基准集。Skill 作者必须自己建基准集、从真实用户手里收集样本，并反复人工校准打分——这也是我们把评测集刻意拆成黄金集、真实 Prompt 和作者自建用例的原因。

**轨迹评测（Trajectory eval）**盯住的是“Agent 试图干什么、为什么这么干”，而不只盯着最终答案：它有没有按预期调用 MCP 和标准流程？有没有查对那张表、读对那份 Google Doc、查过上下文图谱？出错时有没有去翻错误恢复指南？我们把“结果分”和“轨迹分”绑在一起，综合裁定每一次 Skill 改动是进是退。

**有时少即是多：消融实验（Ablation）**

我们在隔离的评测环境里，用完全相同的输入做减法实验——既测删掉部分指令文字，也测直接拿掉整个 Skill。测整个 Skill 时，同一批真实 Prompt 跑两遍（一遍带 Skill、一遍不带），交给盲评裁判二选一。我们把高频 Skill 挨个测了“全开 / 全关 / 只留部分章节”。**随着基础模型越来越聪明，多余的啰嗦指令反而可能拖慢甚至拉低表现**，所以我们也会定期测试删减 Skill 里的文字。

![Figure 13](../figures/fig-13.jpg)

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

![Figure 14](../figures/fig-14.png)

*Figure 14. Standard tool server vs. Code Mode on a 50-row wide-table query: preloading 100+ tool definitions plus inline results burns ~1.4M tokens, while invoking via `aifx mcp call` and reading only needed lines from a result file takes ~900 tokens.*

*图 14. 传统 MCP 工具挂载 vs. Code Mode 实测对比：同样查询宽表 50 行数据，传统方式因全量预加载工具定义 + 内联返回体狂烧约 140 万 tokens；改用 `aifx mcp call` 落盘结果文件、Agent 按需摘读后，仅消耗约 900 tokens！*
