<!-- part: 00-frontmatter | sections: title, intro, toc -->

# 如何把 AI Agent 用到炉火纯青

**How to get dangerously good with AI agents (Claude, Grok Bot, Gemini etc)**

**GREG ISENBERG（@gregisenberg）著**

发布于 2026-12-03 · 原文链接：[x.com/gregisenberg/status/2128546860163879229](https://x.com/gregisenberg/status/2128546860163879229)

![Cover](../figures/cover.jpg)

*Cover. Externalizing your mind into plain files an agent can read: AGENTS.md, me.md, voice.md, taste.md, SKILL.md, and evals/.*

*封面图。把原本只存在脑子里的规则、记忆、品味与评测，装进 Agent 能直接读取的纯文本文件抽屉里。*

---

# 引言（Overview）

这是一份把 AI Agent 用出实效的实战指南。无论你正在创业、准备求职，还是想争取升职加薪，这大概都是眼下最值得掌握的一门硬技能。

只要你耐心读完这篇长文并动手照做，你用 AI 的水平大概率会甩开 99.9% 的人。

大多数人每天都在用 AI，却只榨出了它全部实力的零头——打开聊天框，敲一个问题，拿个过得去的回答，然后关掉继续干活。

真正拉开差距的那些人，手里用的其实是一模一样的模型；**决定胜负的，是他们在模型外围搭起的一整套系统（setup）**：怎么下达任务简报（brief）、一套能让 Agent 读取的记忆系统（memory）、把重复性工作固化下来的操作说明书（skills），以及检验这一切到底有没有起效的测试机制（evals）。

让我一直觉得奇怪的是，居然很少有人把这套东西讲清楚——你天天听别人喊“要建记忆系统”“要写自己的 skill”“要跑 eval”，可真要动手时，压根没人手把手教你怎么干！

所以我干脆写了一份“如果让我从零起步、我最想看到的指南”。全文共七个部分，每一部分都附带可以直接复制照抄的 Prompt 和文件模板。

![Figure 1](../figures/fig-01.jpg)

*Figure 1. The edge is the setup around the model: Briefs, Memory, Skills, Evals, and Taste.*

*图 1. 真正的优势在于模型外围的五大支柱：简报（你想要什么）、记忆（你知道什么）、技能（你怎么干活）、评测（你怎么验收）与品味（什么才算好）。*

所有人的起点都是正中间一模一样的模型。底下的五个方框对应本指南的前五个部分，最后两个部分讲的则是如何把这套运转体系成倍放大。

---

# 目录（Contents）

- [0 先选好 Agent 的安家之处](#0-先选好-agent-的安家之处first-pick-where-your-agents-live)
- [1 像带新同事一样下达任务简报](#1-像带新同事一样下达任务简报1-brief-it-like-a-new-hire)
- [2 给它一套外置记忆](#2-给它一套外置记忆2-give-it-a-memory)
- [3 写下你自己的技能文件](#3-写下你自己的技能文件3-write-your-own-skills)
- [4 用评测集检验并自动迭代](#4-用评测集检验并自动迭代4-test-it-with-evals)
- [5 打磨你的品味与主体性](#5-打磨你的品味与主体性5-work-on-your-taste-and-your-agency)
- [6 同时运转多个 Agent](#6-同时运转多个-agent6-run-more-than-one-agent)
- [7 接入工具，让它定时自己跑](#7-接入工具让它定时自己跑7-connect-your-tools-and-put-it-on-a-schedule)
- [捷径：让 Agent 带着你一步步搭起来](#捷径让-agent-带着你一步步搭起来the-shortcut-have-your-agent-set-this-up)
- [写在最后](#写在最后before-you-go)
