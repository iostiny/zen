# AI 工程技能图谱：构建与部署 AI 应用

**AI Engineering Skills Map: Building and Deploying AI Applications**

**Andrew Ng（@AndrewYNg）著**

发布于 2026-08-21 · 原文链接：[x.com/AndrewYNg/status/2090840747738374568](https://x.com/AndrewYNg/status/2090840747738374568)

![Cover](figures/cover.jpg)

*Cover. AI Engineering Skills Map diagram showing AI Engineering branching into four top-level pillars — Building and deploying AI applications (highlighted), Software engineering fundamentals, Using coding agents, and Shaping the build — with Building and deploying AI applications further broken down into six core skills: LLM foundations, Grounding models with data, Building agentic systems, Evaluation-driven development, Operating in production, and Machine learning foundations.*

*封面图。AI 工程技能图谱（AI Engineering Skills Map）总览：顶层「AI Engineering」拆成四大支柱——构建与部署 AI 应用（紫框高亮，本文主角）、软件工程基本功、驾驭编程 Agent、把控产品构建方向；其中「构建与部署 AI 应用」进一步展开为六项核心技能：大语言模型基础、用数据锚定模型、构建 Agent 系统、评测驱动开发、生产环境运维、机器学习基础。*

---

# 引言（Overview）

我之前[写过](https://x.com/AndrewYNg/status/2088302050706686198)我们整理的「AI 工程技能图谱（AI Engineering Skills Map）」，顶层归拢了四大核心能力：（一）构建与部署 AI 应用，（二）软件工程基本功，（三）驾驭编程 Agent（coding agents），以及（四）把控产品构建方向（shaping the build）。这篇就先把头一块彻底展开讲透。

想真正玩转 AI 应用的构建与部署，得把这六块本事握在手里：

- 大语言模型基础（LLM foundations）
- 用数据锚定模型（Grounding models with data）
- 构建 Agent 系统（Building agentic systems）
- 评测驱动开发（Evaluation-driven development）
- 生产环境运维（Operating in production）
- 机器学习基础（Machine learning foundations）

这张技能图谱可不是拍脑袋画出来的，而是把海量招聘 JD、结构化专家访谈和一线调研问卷揉在一起分析提炼的结果。

AI 应用和传统软件最根本的差别，在于**输出没法提前打包票**。你压根猜不准大语言模型下一句会吐出什么，也拿不准监督学习算法会给出什么预测。正是这种不确定性，让搭 AI 系统比写传统软件迭代得多——你很难在动手前就把路线图画死。真正老道的 AI 工程师，都是小步快跑：先搭出一截能跑的东西，仔细扒一遍效果，再根据中间结果拍板下一步怎么试。一连串动作全跟着真实反馈走。能稳稳拿捏住「下一步往哪儿走」，你才能拿一群本身不那么靠谱的 AI 组件，攒出一套**真靠谱的软件系统**。要做到这一点，下面这六门功课缺一不可：

---

# 目录（Contents）

- [1 大语言模型基础](#1-大语言模型基础llm-foundations)
- [2 用数据锚定模型](#2-用数据锚定模型grounding-models-with-data)
- [3 构建 Agent 系统](#3-构建-agent-系统building-agentic-systems)
- [4 评测驱动开发](#4-评测驱动开发evaluation-driven-development)
- [5 生产环境运维](#5-生产环境运维operating-in-production)
- [6 机器学习基础](#6-机器学习基础machine-learning-foundations)
- [结语](#结语closing)

---

# 1 大语言模型基础（LLM Foundations）

**大语言模型基础。**摸透大语言模型怎么切分输入（tokenize）、怎么一字一字吐出结果，你心里才有底：什么时候能放手靠它，什么时候它铁定掉链子。懂了这层底细，你才知道什么时候该上多模态模型，上下文窗口（context window）里塞什么、舍什么最划算，也能把缓存命中（cache hits）、知识截止日期（knowledge cutoff）、推理力度档位（reasoning effort level）、采样参数，以及工具调用（tool calling）这类专项能力想明白。把这些基本功打牢，你才能挑出最称手的模型或模型组合，真碰上硬骨头时，也知道什么时候该祭出微调（fine-tuning）或自托管（self-hosting）这类专门手段。

---

# 2 用数据锚定模型（Grounding Models with Data）

**用数据锚定模型。**大语言模型想吐出干货，前提是你得喂给它靠谱的上下文。早年大家靠向量检索做 RAG 来给模型补背景，但如今「拿数据把模型摁在现实地上（grounding）」的手段早就花样翻新了一大截。比方说，你得权衡哪些信息直接塞进 Prompt、哪些干脆交给模型按需调工具去查；还得看菜下碟，挑最贴合自家数据和查询方式的数据形态——到底是上向量索引、知识图谱，还是在客户档案这类结构化数据上搭一层语义层（semantic layer）。与此同时，你还得把五花八门的原始文档（纯文本、PDF、HTML、图片）洗成模型吃得下的输入，再搭好数据管道（pipelines），让底下的料始终干净、新鲜。把这套取数工具箱摸熟了，你才真能把对路的上下文精准递到模型嘴边。

---

# 3 构建 Agent 系统（Building Agentic Systems）

**构建 Agent 系统。**Agent 系统的谱系很宽：一头是按既定步骤串起几次模型调用的固定工作流，另一头则是挂在运行底座（agent harness）上、让模型自己一轮轮拍板下一步干啥的自主 Agent。你得亲自定架构——哪几步串着跑、哪几步并行干、哪儿该老老实实写死代码、哪儿才值得请大模型出手，再把整套工作流或底座搭扎实，兜底方案（fallbacks）也得备齐。设计 Agent 循环（agent loop）时，你还得拍板：给模型开放哪些工具（包括 MCP、CLI 和沙箱执行环境），记忆架构怎么搭，长对话里怎么打理上下文，以及什么时候单 Agent 扛不住、必须上多 Agent 编排（multi-agent orchestration）。更关键的是，别让亮眼的 Demo 只停在演示阶段，得把它打磨成能放进生产环境里**稳得住、信得过、守得牢**的真家伙——这就绕不开护栏机制（guardrails）、对抗性输入、核心风险排查与防堵（比如数据外泄 data exfiltration），以及一整套治理体系。

Agent 工作流眼下迭代快得吓人，紧跟自己业务场景里冒出来的新打法也很吃香——比如语音 Agent、操作电脑的 Computer-Use Agent，或者生成式界面（generative UI）。

---

# 4 评测驱动开发（Evaluation-Driven Development）

**评测驱动开发。**以我的经验来看，把顶尖 AI 系统高手和普通玩家彻底拉开身位的头号本事，就是能不能靠一套严丝合缝的**「评测 + 错误分析（evals/error analysis）」闭环**来牵着开发走。有了这套罗盘，你才能次次把力气砸在最容易出成果的方向上，不白费工夫。说实话，这门手艺挺难练成——因为不同项目、甚至同一个项目在不同阶段，最对路的做法都大相径庭。

搭出一套好用的评测体系，本身就是门极深的技术活。你得一头扎进系统的运行轨迹（traces）和真实输出里做探索性数据分析，再把产品和业务上的门道揉进去，才能定准到底该量什么指标。各种评测手段的门清程度也得跟上：什么时候用写死规则的代码评测（deterministic evaluations），什么时候让大模型当裁判（LLM-as-a-judge），什么时候必须拉真人进循环兜底（human in the loop），以及怎么反过来「评测你的评测体系」，让标尺本身跟着一起进化。把这套评测接进迭代飞轮，开发推进才会**有章法、可复利，而不是蒙着眼睛碰运气**。

---

# 5 生产环境运维（Operating in Production）

**生产环境运维。**把 AI 软件放进线上扛流量，和伺候传统软件完全是两码事——输出难捉摸、账单烧钱快、延迟还敏感。头一件事，你得把可观测性（observability）架起来，搞清楚系统在真实用户手里到底表现咋样：紧盯效果指标、捕捉能力漂移（drift），碰上模型抽风或者对抗性提示词注入（adversarial prompt injections）这类安全事故，能第一时间扑上去灭火。落地回归测试和 CI/CD 时，比传统软件更离不开统计层面的评测，而且测试投入得多大，得照着「出一次错代价有多惨」来校准。另外，尤其等你的应用铺开到海量用户面前，怎么打出一套组合拳来压成本、砍延迟就太关键了——比如优化模型选型、做模型蒸馏（distillation）和微调，以及给冗长的 Agent 工作流瘦身。

---

# 6 机器学习基础（Machine Learning Foundations）

**机器学习基础。**当代大语言模型本就是拿监督学习、强化学习这一套机器学习技术炼出来的。放眼我认识的高手，但凡能拿大模型干出漂亮活的工程师，对机器学习和深度学习全都有几分真功底。更何况，大批真实应用压根离不开传统机器学习——要么直接拿别人训好的模型来用，要么撸起袖子自己训一个。这就要求你熟悉主流机器学习与深度学习模型，心里有一本账，算得清准确率、训练速度和推理速度之间的取舍，也懂得怎么整理和打磨用于训练与评测的数据。至于机器学习里的**偏差与方差（bias/variance）、错误分析、数据工程**这些老本行概念——它们本来就是驾驭「输出充满不确定性的系统」的核心心智框架，放到今天做 AI 系统开发，依然是拍板各类决策的定盘星。

---

# 结语（Closing）

想把构建与部署 AI 系统这门手艺练到家，要啃的东西确实不少——这是一个技术纵深极厚的领域。但好消息是，你每多啃下哪怕一点点，AI 工程功力就会实打实涨一截，手里能搓出来的应用也会更让人兴奋。与这六块能力相得益彰的另一大支柱，就是软件工程基本功——下一篇，我们接着聊它。
