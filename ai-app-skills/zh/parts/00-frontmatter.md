<!-- part: 00-frontmatter | sections: title, intro, toc -->

# AI 工程技能图谱：构建与部署 AI 应用

**AI Engineering Skills Map: Building and Deploying AI Applications**

**Andrew Ng（@AndrewYNg）著**

发布于 2026-08-21 · 原文链接：[x.com/AndrewYNg/status/2090840747738374568](https://x.com/AndrewYNg/status/2090840747738374568)

![Cover](../figures/cover.jpg)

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
