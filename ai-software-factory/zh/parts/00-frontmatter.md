<!-- part: 00-frontmatter | sections: title, intro, toc -->

# 解剖一座 AI 软件工厂

**Anatomy of an AI Software Factory**

**Akshay Pachaar（@akshay_pachaar）著**

发布于 2026-12-06 · 原文链接：[x.com/akshay_pachaar/status/2129640314420052121](https://x.com/akshay_pachaar/status/2129640314420052121)

![Cover](../figures/cover.jpg)

*Cover. "Anatomy of an AI Software Factory — many agents, one process, code you can trust": four Markdown station files (`spec-writer.md`, `builder.md`, `evaluator.md`, `approver.md`) feeding into a `factory/` building, with green-checked deliverables rolling off the conveyor belt as an engineer holding coffee says "I just design the line now."*

*封面图。《解剖一座 AI 软件工厂——多 Agent、一套流程、靠得住的代码》：`spec-writer.md`、`builder.md`、`evaluator.md`、`approver.md` 四份纯文本工位文件接入 `factory/` 厂房，流水线另一端吐出打满绿勾的交付物，端着咖啡的工程师站在一旁说：「我现在只负责设计产线。」*

---

# 引言（Overview）

这份指南，讲的是眼下用好编程 Agent（coding agents）、把它榨出真本事的实战套路。现在最值得练的一门硬功夫，是怎么让编程 Agent 上规模地干活，同时保证吐出来的不是一堆糊弄人的垃圾代码（slop）。

耐着性子把这篇读完，你在驾驭编程 Agent 这件事上，八成就能甩开 99.9% 的人。

咱们大多数人其实早就用上一个编程 Agent 了。丢给它一个任务，扫一眼 diff，拍板要不要留——这套单兵打法跑得挺顺。

麻烦是从你开第二个 Claude Code 会话、再开第三个开始的。头一个钟头，你觉得自己产出直接翻了三倍，爽得不行。

紧接着，俩 Agent 撞在同一个文件上，一个悄无声息把另一个改的东西给覆盖了。每个会话都信誓旦旦报「搞定了」，结果你一下午全耗在扒 diff 上，挨个查它们谁在说真话。

可有些工程师早就跨过这道坎了。SpaceX 的首席工程师 Lauren Tan（网名 potato），十月份一个人往生产环境推了 3,127 个 PR；她带的团队那个月总共推了大概 11,000 个，回滚率只有差不多 0.5%。

![Figure 1](../figures/fig-01.jpg)

*Figure 1. Lauren Tan (Principal Engineer at SpaceX, @poteto) presenting "All Code Is Slop (Except Mine)" at AI Engineer Code Summit, showing her monthly production PR count climbing from 68 in March to 3,127 in October (10,732 total).*

*图 1. SpaceX 首席工程师 Lauren Tan（@poteto）在 AI Engineer Code Summit 上的演讲《All Code Is Slop (Except Mine)》，展示她推入生产环境的月度 PR 数量一路飙升：从 3 月的 68 个涨到 10 月的 3,127 个（累计 10,732 个）。*

她可不是肉眼看 3,000 份 diff。在演讲里她讲得很明白：每次给 Agent 纠偏，她都会把那条教训沉淀成一道确定性检查（deterministic check）；到最后，她的代码评审缩水成了只看这些检查吐出来的证据。

能干出这种体量的工程师和团队，手里拿的跟你是同一批模型。人家多出来的，是围着 Agent 搭起来的一套流程——谁干哪摊活它来分，干完之后绝不让写代码的 Agent 自己给自己打分，真出了次品也能在合进主干前一把拦住。

这套流程，就是**AI 软件工厂（AI software factory）**。于是我亲手搭了一座，拿一个小演示应用跑了一批真实工单（tickets），再把它整个拆开给你看个透。

这篇文章会逐一拆解 AI 软件工厂的八大部件，再跟着一张真实工单从头走到尾。文末我会把整座工厂打包成一个全是纯文本文件的 Claude Code 插件交给你——打开就能读懂，今天就能装进自己的仓库跑起来。

---

# 目录（Contents）

- [1 读完这篇，你能拿下什么](#1-读完这篇你能拿下什么what-you-will-learn)
- [2 工厂到底在干什么](#2-工厂到底在干什么what-a-factory-actually-does)
- [3 为什么软件工厂现在才算真跑得通](#3-为什么软件工厂现在才算真跑得通why-a-software-factory-is-possible-now)
- [4 真正的硬骨头：一群 Agent 同改一个代码库](#4-真正的硬骨头一群-agent-同改一个代码库the-hard-part-is-many-agents-changing-one-codebase)
- [5 循环、脚手架与工厂：三层怎么排](#5-循环脚手架与工厂三层怎么排where-a-factory-sits-next-to-loops-and-harnesses)
- [6 解剖一座 AI 软件工厂](#6-解剖一座-ai-软件工厂anatomy-of-an-ai-software-factory)
- [7 跟着一张真实工单走完全程](#7-跟着一张真实工单走完全程following-one-ticket-through-the-line)
- [8 两张工单并行跑起来长什么样](#8-两张工单并行跑起来长什么样two-tickets-in-parallel)
- [9 把这套工厂搬进你自己的项目](#9-把这套工厂搬进你自己的项目bringing-the-factory-to-your-own-project)
- [10 核心要点](#10-核心要点the-key-takeaway)
