<!-- part: 01-foundations | sections: 1-3 -->

# 1 读完这篇，你能拿下什么（What You Will Learn）

读完这篇文章，你会搞明白怎么把下面这几件事落到实处：

- 把软件交付拆成一道道工位（stations），每个工位配一个只干一件事、只给必要工具的 Agent
- 用 git worktrees 同时推进多张工单，让几个 Agent 各干各的、绝不互相踩脚
- 把「写代码的人」和「打分的人」彻底分开，并让验收官自己去采证据
- 写死硬规则来拍板哪些改动必须人眼把关，让你只盯少数高风险改动，不用一份份死磕 diff
- 安全合入并行产出：一次只合并一条分支，并且对着合并后的代码重新跑一遍测试
- 把代码库收拾成 Agent 顺手的样子——配齐一键检查、离线测试、截图命令，外加一份它看得懂的 `CLAUDE.md`
- 工厂自己掉链子时，反过来迭代升级这座工厂本身

三张工单并行跑完全生命周期的实录：

![Figure 2](../figures/fig-02.jpg)

*Figure 2. Animated timeline of the first `/factory:run 3` execution on Paper Tracker (10:28 real time): T-002, T-006, and T-011 move in parallel through spec, isolated worktree builds, independent inspection, approval, and the merge queue, with live supervisor logs on the right (T-011 and T-002 auto-merged; T-006 escalated to a human because its 539-line diff exceeded the 400-line limit).*

*图 2. 在 Paper Tracker 上首次执行 `/factory:run 3` 的 10 分 28 秒实录动图：T-002、T-006、T-011 三张工单并行走过需求拆解、独立 worktree 构建、独立验收、审批与合并队列，右侧实时滚动工段长日志（T-011 与 T-002 自动合入，T-006 因改动达 539 行超过 400 行上限而升级交由人工审核）。*

---

# 2 工厂到底在干什么（What a Factory Actually Does）

汽车制造厂里，一副底盘从产线这头送进去，顺着一道道工位往前走，每个工位每次都按同样的手法只干一件事。正是这套固定工序，才让它称得上是「工厂」。

![Figure 3](../figures/fig-03.png)

*Figure 3. Side-by-side comparison of a car plant (`Order → Drawing → Assemble → Inspect → Ship`, with an andon cord) and an AI software factory (`Ticket → Spec → Build agents → Evaluator → Merge queue`, with a stop hook), noting that people still choose what to build, agents automate the coding station, CI/CD has automated downstream steps for years, and the process engineer measures and improves the line itself.*

*图 3. 汽车产线与 AI 软件工厂一一对照：上游的「订单 → 图纸 → 装配 → 质检（配安灯拉绳）→ 发货」，对应软件里的「工单 → spec → 构建 Agent → 验收官（配拦截钩子）→ 合并队列」。底栏点出分工：做什么仍由人拍板，写代码是 Agent 刚接管的新工位，下游 CI/CD 早自动化多年；而工艺工程师不造车，专职度量产线、修补工位，让之后每一笔改动都更稳。*

撑起这套工序的，是三条朴素到骨子里的原则。

- **每个工位都有白纸黑字的操作规程。** 丰田管这叫「标准作业（standard work）」，意思是换谁来顶班，活都按同一个章法干。
- **每个工位自检自己的产出。** 瑕疵在哪一步冒头，就在哪一步摁死，别等流到后面好几个工位、返工贵得要命才发现。
- **任何人都有权拉停整条产线。** 丰田的安灯拉绳（andon cord）让任何一线工人发现不对都能叫停生产；机器一旦测出异常，也会自己停机。

厂里还有一种人，这辈子一辆车也不亲手组装。这就是**工艺工程师（process engineer）**——他专门设计产线本身，盯着哪里拖慢了节拍、哪里老出次品，然后动手改工位来根治它。

真正能沉淀下来的资产是产线本身，因为产线调顺一次，后面从这条线上开下来的每一辆车都跟着沾光。

其实软件行业早就把这套工厂的后半截跑通很多年了。每次代码提交，CI/CD 都会按一模一样的步骤自动构建、跑测试、部署上线，全程不需要人插手。

一直卡在纯手工的，只剩最开头那一站——人把一个需求变成代码。编程 Agent 如今把这一站也自动化了，AI 软件工厂做的，不过是把自动化产线往上游再接长一截，把写代码也收编进来。

![Figure 4](../figures/fig-04.png)

*Figure 4. "Software had half a factory": previously `Task → Write the code` stayed manual while `Build → Test → Deploy` were automated by CI/CD; an AI software factory extends automation upstream so `Ticket → Coding agent → Build → Test → Deploy` runs as one continuous automated line.*

*图 4. 「软件业原本只有半座工厂」：以前「接任务 → 手写代码」靠人工，后面的「构建 → 测试 → 部署」才交给 CI/CD 自动化；引入 AI 软件工厂后，从打标签的工单到编程 Agent 读写改测，整条线从需求到上线一气呵成。*

---

# 3 为什么软件工厂现在才算真跑得通（Why a Software Factory Is Possible Now）

早在 1968 年，通用电气的 Bob Bemer 就提出了「软件工厂」的概念；紧接着第二年，日立开了 Software Works，成了第一家照着工厂模式运转的软件机构。

可当年那些工厂顶多把工具和度量标准统一起来了，写代码本身还是手艺活，所以整个组织方式只能围着写代码的人打转。

今天有两件事彻底变天了。头一件，编程 Agent 已经能把程序员那份活接过去——自己读代码、动手改、跑测试，报错了还能自己修。

第二件，工厂剩下那套架子现在搭起来也轻便得要命。在 Claude Code 里，每个工位就是一份纯文本文件：一个子代理（subagent）顶一个工人，一份 skill 是一套操作规程，一个 hook 是一道自动检查，再加上 git worktree 给每个 Agent 各自划出一份独立的代码副本。

这些文件直接进 git 做版本管理，像改业务代码一样随时打磨升级——整座工厂变成了一套摊在桌面上、你一眼就能读懂的东西。

大厂团队早就这么干起来了。Stripe 的 Agent 每周能合入一千多个 PR，每个都经人工审核（[Stripe](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2)）；Spotify 则披露他们已经合并了数以百万计的自动化维护改动，而且绝大多数全程不需要人介入（[Spotify](https://engineering.atspotify.com/2026/6/code-with-claude-coding-is-no-longer-the-constraint)）。

![Figure 5](../figures/fig-05.png)

*Figure 5. Timeline from 1968 (Bob Bemer proposes a "software factory") and 1969 (Hitachi Software Works) to Today (coding agents read, change, test, and fix), highlighting Stripe's 1,000+ weekly agent PRs and Spotify's millions of automated merges, and mapping Claude Code primitives: worker → subagent (`.claude/agents/*.md`), procedure → skill (`.claude/skills/*/SKILL.md`), automatic check → hook (`.claude/hooks/*.sh`), own code copy → git worktree (`.claude/worktrees/`).*

*图 5. 软件工厂从 1968 年走到今天：半个世纪前写代码还是手艺活，如今编程 Agent 接管了读改测修；Stripe 与 Spotify 已跑出规模化先例。下方列出 Claude Code 的四块积木：工人 = `subagent`、规程 = `skill`、自动检查 = `hook`、独立代码副本 = `git worktree`，全是进 git 的纯文本文件。*
