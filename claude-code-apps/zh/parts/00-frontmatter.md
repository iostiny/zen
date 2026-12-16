<!-- part: 00-frontmatter | sections: title, intro, toc -->

# 我如何用 Claude Code 打造应用

**How I use Claude Code to build apps**

**Addy Osmani（@addyosmani）著**

发布于 2026-12-15 · 原文链接：[x.com/addyosmani/status/2132737146096353512](https://x.com/addyosmani/status/2132737146096353512)

![Cover](../figures/cover.png)

*Cover. "How I use Claude Code to build apps" on a warm terracotta background alongside a dark snow-capped mountain silhouette traced by a dotted snowboarding trail winding down from the summit.*

*封面图。暖赭红底色上的《How I use Claude Code to build apps》，右侧是一座白雪覆顶的剪影雪山，一条点状滑行轨迹从山巅一路蜿蜒冲向山脚。*

---

# 引言（Overview）

**太长不看版（TL;DR）：把野心放大。挑一个你觉得对 Claude 来说太大的活，一口气全交出去。接着给 Claude 铺一条自己验收活计的路子，比如让它把应用跑起来亲自试玩。要是 Claude 卡壳了，问清楚它缺了什么再给补上，下次它就能不用你插手、自己走得更远。**

我刚用 Claude Code 做了款圣诞主题的单板滑雪游戏，叫 [Shred The Halls](https://claude.ai/artifact/ACwVjAUcdEe4EzqNKdE4YD)。正好借这个机会，带大家走一遍我平时用 Claude 打造应用的一套做法，希望能有点启发。

![Figure 1](../figures/fig-01.jpg)

*Figure 1. Gameplay trailer for Shred The Halls (47s), rendered directly by the game's own physics and renderer: descending from the sunlit summit starting gate through a moving train, ice cave, and aurora-lit village.*

*图 1. Shred The Halls 的实机预告片（47 秒），由游戏自身的物理引擎与渲染器逐帧生成：从阳光山顶起点出发，飞跃行驶中的列车、滑过冰洞，最终冲入极光下的圣诞小镇。*

游戏里，你会化身 Claude Code 的吉祥物 Clawd，从阳光灿烂的山顶一路冲下，飞跃疾驰而过的列车、沿着冰洞里的栏杆一路磨板（grind），最后落进极光笼罩的圣诞小镇——全程就在一个浏览器标签页里跑完。

![Figure 2](../figures/fig-02.jpg)

*Figure 2. Claude Code Desktop side-by-side with Shred The Halls running at localhost:5173: a single two-paragraph prompt on the left yields Clawd pulling off a "CLAWDCOPTER" jump through a giant Christmas wreath at 55 mph on the right.*

*图 2. Claude Code 桌面端与运行在 localhost:5173 的 Shred The Halls 并排界面：左侧仅用两段 prompt，右侧便跑出了 Clawd 以 55 mph 飞穿巨型圣诞花环、使出「CLAWDCOPTER」特技的实机画面。*

这款游戏最让我带劲的地方，是 Claude 给自己搭了一套能亲自上手玩的能力。这也是我[验证闭环（verification loop）](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)的一部分。

为了写这篇文章，它一口气从山顶滑下来跑了 36 趟，总共只花了大概 10 秒，顺手就查出个问题：四个滑手里有两个，光死按着上方向键就能赢下竞速。换作平时，这种毛病得我自己玩出来，再发第二条消息让它改。

如果一个会话每五分钟就得你去催一句、喂一次 prompt，你顶多同时开两三个；要是每天只需管一两回，你同时跑几十个都不费劲。所以每回我不得不亲自插手时，都会先问自己一句：「Claude 刚才到底缺了啥？」然后尽量把缺的那块补齐，让它下次自己搞定。

下面这 10 条实战技巧覆盖终端与桌面端、本地与云端。我拿这个业余小项目打样，图的是里头每一块都能敞开分享。我们团队里每个人的工作流都略有不同，大家按需挑顺手的拿走就行。

---

# 目录（Contents）

- [1 放大野心，直接要一整套成品](#1-放大野心直接要一整套成品be-ambitious-and-ask-for-the-whole-build)
- [2 只管跟一个 Claude 聊，让它去调度别的](#2-只管跟一个-claude-聊让它去调度别的talk-to-a-claude-and-let-it-run-the-others)
- [3 把应用做得让 Claude 自己玩得转](#3-把应用做得让-claude-自己玩得转build-the-app-so-claude-can-use-it)
- [4 把拍板放进 Artifact 里](#4-把拍板放进-artifact-里make-decisions-in-artifacts)
- [5 让子 Agent 互相挑刺](#5-让子-agent-互相挑刺have-subagents-argue)
- [6 拿 TLA+ 去扫你的状态机](#6-拿-tla-去扫你的状态机point-tla-at-your-state-machines)
- [7 合上电脑盖子](#7-合上电脑盖子close-the-laptop)
- [8 把本地会话当收件箱用](#8-把本地会话当收件箱用treat-local-sessions-like-an-inbox)
- [9 放心让它压缩上下文](#9-放心让它压缩上下文let-it-compact)
- [10 让 Claude 亲手搭你的工作台](#10-让-claude-亲手搭你的工作台have-claude-build-your-setup)
- [今晚就试一把](#今晚就试一把try-it-tonight)
