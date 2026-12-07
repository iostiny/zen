<!-- part: 02-architecture | sections: 4-5 -->

# 4 真正的硬骨头：一群 Agent 同改一个代码库（The Hard Part Is Many Agents Changing One Codebase）

真正的麻烦，是从好几个 Agent 同时扑向同一个仓库那一刻开始的，而且会从三个方向爆雷。

1. 第一类是**物理碰撞（physical collisions）**。几个 Agent 挤在同一份工作区里同时改同一个文件，一个改到一半的半成品直接把另一个的测试跑挂，最后谁也分不清哪行改动惹的祸。
2. 第二类是**逻辑碰撞（logical collisions）**，就算给每个 Agent 都分了独立副本也躲不过。两个 Agent 各自在自己的分支上改了同一份样式表，单拎出来看谁的都好使，一往一块儿合并立马打架。
3. 第三类最隐蔽，是**Agent 自己给自己打分过关**。Anthropic 的研究发现，让 Agent 评审自己刚写完的产出，它几乎稳稳当当地一顿猛夸；换成另一个被叮嘱「带着怀疑眼光挑刺」的独立 Agent，打出来的分数才老实得多（[Anthropic](https://www.anthropic.com/research/harness-design-long-running-apps)）。

![Figure 6](../figures/fig-06.png)

*Figure 6. "Many agents, one codebase": contrasting "Without a factory" (Agents A, B, C colliding on a shared checkout, all claiming "done!", with METR noting roughly half of test-passing agent PRs would still be rejected by maintainers) against "With a factory" (Builders A, B, C in isolated worktrees → independent Evaluator → one-at-a-time Merge queue → `main`).*

*图 6. 多 Agent 共改一仓的对比：左侧「没有工厂」时，Agent A/B/C 挤在同一份工作区互相覆盖，还齐声报「done!」（METR 指出即便过了测试的 Agent PR，仍有大约一半会被维护者打回）；右侧「有了工厂」后，各自进独立 worktree，交由独立验收官检验，再逐条走合并队列重跑检查后入主干。底栏一一对应：物理碰撞靠独立工位，逻辑碰撞靠合并队列，自卖自夸靠独立验收官。*

工厂对症下药，一个毛病配一个部件。

- 独立工位专治物理碰撞，
- 合并队列专治逻辑碰撞，
- 独立验收官专治自卖自夸。

---

# 5 循环、脚手架与工厂：三层怎么排（Where a Factory Sits Next to Loops and Harnesses）

工厂架在两层底座之上：Agent 循环（agent loop）和脚手架（harness）。

**循环**是编程 Agent 的内核。模型调一下工具、读一下返回结果、盘算下一步干嘛，就这么转下去，直到把活干完。

**脚手架**包在循环外头，给它配齐工具、记忆、上下文和护栏。Claude Code 就是一个脚手架，项目里的 `.claude/` 目录就是用来调教这个脚手架的。

说白了，脚手架是**一个工位上的一个工人**；工厂则是把**许多个工位**串成一条边界清晰的流水线，工位之间卡上检查，每件流过去的东西都记下台账。

![Figure 7](../figures/fig-07.png)

*Figure 7. Layered diagram of "Loop, harness, factory": the loop sits inside a Claude Code harness (tools, memory, `CLAUDE.md`, skills) inside each isolated worktree; the AI software factory wraps tickets, parallel worktrees, an independent check, `main` merge, and run records into one system. Bottom-left callout: "A harness makes one agent useful. A factory makes many agents trustworthy."*

*图 7. 「循环、脚手架、工厂」三层嵌套图：最里层是调工具—读结果—做决策的循环，中层是配有工具、记忆、`CLAUDE.md` 与 skills 的单工位脚手架（Claude Code），最外层是把工单、并行 worktrees、独立验收、合入主干与运行台账串起来的 AI 软件工厂。左下角金句点题：脚手架让一个 Agent 好用，工厂让一群 Agent 靠得住。*

> **AI 软件工厂**是一套定义清晰、可反复执行的流程：它接住一个需求，让驻守在隔离工作区里的编程 Agent 逐站加工，由写代码之外的独立角色验收成果，再安全合入主干，同时把全过程记入台账，好让流程本身持续进化。

这个定义顺手也把几样常见玩法排除在外了。让一个 Agent 通宵死循环，充其量是单个工位连轴转；把 Claude Code 搬到云端跑，只是换了个地方摆工位；拉起一队 Agent 却不设独立检查，那叫缺了质检站。

![Figure 8](../figures/fig-08.png)

*Figure 8. "What a factory is not": lists the five required traits (defined process, isolated workspaces, independent verification, safe merge, record of what happened) and shows three popular setups that are only pieces of a factory — one agent looping overnight, Claude Code in the cloud, and a team of agents with no independent checks.*

*图 8. 「哪些不算工厂」：顶部列出工厂缺一不可的五件套（清晰流程、隔离工作区、独立验证、安全合并、过程台账）；下面三个热门做法都只是其中一块拼图——单个 Agent 通宵循环只是单工位加班，云端 Claude Code 只是工位挪了个地儿，没配质检站的多 Agent 团队照样不算完整产线。*
