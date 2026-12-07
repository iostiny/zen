<!-- part: 00-frontmatter | sections: title, intro, toc -->

# Claude Code 团队如何思考验证

**How the Claude Code team thinks about verification**

**Addy Osmani（@addyosmani）著**

发布于 2026-11-17 · 原文链接：[x.com/addyosmani/status/2122590683055993308](https://x.com/addyosmani/status/2122590683055993308)

![Cover](../figures/cover.jpg)

*Cover. "How the Claude Code team thinks about verification" alongside "3 tests worth investing in": E2E (end-to-end connected flow), Property (scattered inputs checked against a hard boundary), and Differential (new implementation tracked against an oracle baseline).*

*封面图。《Claude Code 团队如何思考验证》与「最值得投入的 3 种测试」示意图：E2E 端到端测试（串联完整链路）、Property 属性测试（海量随机输入撞向硬边界）、Differential 差分测试（拿老系统当标尺比对偏离）。*

---

# 引言（Overview）

在 Claude Code 团队，绝大部分代码（约 90%）都是 Claude 自己写、再由 [Claude 自己做评审](https://claude.dev/blog/solving-code-review-at-anthropic/)的。体量一上去，怎么给 Agent 配齐家伙事儿、让它拿真凭实据来验证自己的活儿，就成了头等大事。

验证闭环（verification loops）就是那块基石，没它你根本不敢把更多活放手交给 Claude。没有验证闭环，你同时也就敢开一两个 Claude，因为每一步都得自己肉眼兜底；有了验证闭环，几十上百个并行跑起来也不怵。

道理很简单：给 Agent 搭一条[检验自己产出的路子](https://claude.com/blog/building-verification-loops-in-claude-code-with-skills)，是拔高输出质量最管用的办法。我们在结构化文件生成的内部测试里试过——派一个独立的评分员（grader）照着评分细则去核查 Claude 交上来的活，相比普通的提示词循环，任务成功率最高[硬生生拉高了 10 个百分点](https://claude.com/blog/claude-managed-agents)，而且越是硬骨头题目，涨得越猛。

过去觉得贵得要命的验证活儿——写测试、跑基准（benchmarks）、补 specification、做真实的端到端跑测——现在顺手让 Agent 干，成本低得不行。跟写业务代码一样，测试、基准和 specification 也能让 Agent 刷刷生成出来；而且一旦落成代码，这些测试和基准就是普通软件，想跑多少遍就跑多少遍，几乎不再多花什么 token。

更进一步，你还可以把验证结果反哺回去，把闭环彻底合上，让 Agent 下次干这活更顺手。打个比方，要是 Agent 反复栽在一道「检查日志里有没有漏出用户数据」的测试上，你就可以加一个 hook，或者干脆在 `CLAUDE.md` 里写一条更直白的规矩防患于未然。这么一来，同类毛病十有八九就不会再犯。

既然验证是高速产出高质量代码的命门，那到底该押注哪几种测试？又该怎么把它们嵌进整条研发流水线？这篇文章就是来回答这两个问题的，顺带把 Claude Code 团队内部正在跑的那套流程也摊开讲清楚。

---

# 目录（Contents）

- [1 测试并非生而平等：最值得投入的三种测试](#1-测试并非生而平等最值得投入的三种测试not-all-tests-are-created-equal-3-tests-worth-investing-in)
- [2 Claude Code 团队如何思考验证](#2-claude-code-团队如何思考验证how-the-claude-code-team-thinks-about-verification)
- [3 好测试，才出好结果](#3-好测试才出好结果good-tests-good-results)
