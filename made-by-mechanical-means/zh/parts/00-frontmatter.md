<!-- part: 00-frontmatter | sections: title, intro, toc -->

# 全凭机械之手

**Made by mechanical means**

**Felix Rieseberg（@felixrieseberg）著**

发布于 2026-09-27 · 原文链接：[felixrieseberg.com/made-by-mechanical-means/](https://felixrieseberg.com/made-by-mechanical-means/)

![Cover](../figures/cover.jpg)

*Cover. The finished homepage: a rainy night in a 90s journalist's room, with a CRT TV, a VCR, and stacks of VHS tapes labeled with past jobs and projects.*

*封面图。做好的新主页：雨夜，一间 90 年代记者的房间，桌上摆着显像管电视、录像机，还有几摞 VHS 录像带，标签上写着作者待过的公司和做过的项目。*

---

# 引言（Overview）

做 Claude 和我以前做过的那些效率工具，有个明显的不同：大家最爱聊的，居然不是提功能需求。他们更想知道我自己怎么用 Claude、他们该怎么用 Claude，以及我手里有没有什么神奇咒语可以传授。

这篇文章，我想带你走一遍我重做个人主页的全过程：没碰代码，没跑代码，连传统意义上的 Claude Code 都没用。一个 PR 没提，GitHub 也没打开过。如果你还没见过成品，不妨[先去看一眼](https://www.felixrieseberg.com/)。

![Figure 1](../figures/fig-01.jpg)

*Figure 1. The redesign in 90 seconds*

*图 1. 90 秒看完这次改版（视频，默认静音，可手动打开声音）*

前前后后大约有 60 个线程（thread）在替我干活，常常是好几个同时开工，伺候我那些越来越离谱的要求：比如用 Blender 做一段 CGI，恶搞 Werner Herzog 的纪录片；再比如从零合成几段配乐。事情这么复杂，可相当一部分调度我是在手机上完成的，而不是电脑上——说真的，我本地一行代码都不用跑，Claude 全程在云端干活。

写这篇文章是 2026 年 9 月底，我估计再过半年，我的工作方式又会大变样。哪怕只跟今年年初比，差别也已经很扎眼了：我现在的工作有创意得多，不再被“我会哪些技术”框死，也更看重画面和情绪。所有的活儿，我用的都是 Opus 5.5。

第一步，我新建了一个 Claude Project。[Project 正在变成横跨 Chat、Cowork 和 Code 的一层](https://support.claude.com/en/articles/9517075-what-are-projects)，你可以把它理解成架在这些具体领域之上的东西。你只跟一个 Claude 说话，它能另开新会话，在会话之间共享文件和记忆，替你盯着整支 Claude 舰队，把目标拿下。

要是在今年早些时候，我会开玩笑说：我产出高，靠的就是吆喝一群 Claude 去干活。现在呢，我给每个项目都派了一个 Claude 当负责人，而这个 Claude 自己就懂得怎么管任务、管调查、管线程。我们聊目标聊得越来越多，聊“具体怎么做”聊得越来越少。

![Figure 2](../figures/fig-02.png)

*Figure 2. My little Project setup.*

*图 2. 我这个 Project 的小摊子：左边跟负责统筹的 Claude 对话，右边是它手下的各个线程——置顶、等我拍板、闲置、已解决，一目了然。*

每个线程在云端都有一台自己的电脑，缺什么自己装（Blender、FFmpeg、Playwright），用无头浏览器（headless browser）截图来检查自己的活儿，再发布一个私密预览页，让我点进去看。所有线程共用一个文件夹、一份记忆。Claude 很机灵，会把我拍过板的事记进记忆里，确保新开的线程照着办，不用我一遍遍重复。

---

# 目录（Contents）

- [1 头脑风暴，找个新方向](#1-头脑风暴找个新方向brainstorming-a-new-direction)
- [2 搭出那个房间](#2-搭出那个房间building-the-room)
- [3 造一只虚无主义企鹅](#3-造一只虚无主义企鹅creating-the-nihilistic-penguin)
- [4 合成音乐](#4-合成音乐synthesizing-music)
- [5 代码，我不读](#5-代码我不读not-reading-the-code)
- [6 最后几句心里话](#6-最后几句心里话some-closing-thoughts)
