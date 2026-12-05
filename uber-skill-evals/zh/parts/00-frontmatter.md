<!-- part: 00-frontmatter | sections: title, intro, toc -->

# Uber 如何评测每月百万次 Agent Skill 调用

**How Uber Evals 1 Million Agent Skill Invocations a Month**

**Uber Engineering（@UberEng）著**

发布于 2026-11-23 · 原文链接：[x.com/UberEng/status/2125008806249930999](https://x.com/UberEng/status/2125008806249930999)

![Cover](../figures/cover.jpg)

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
