# 解剖一座 AI 软件工厂

**Anatomy of an AI Software Factory**

**Akshay Pachaar（@akshay_pachaar）著**

发布于 2026-12-06 · 原文链接：[x.com/akshay_pachaar/status/2129640314420052121](https://x.com/akshay_pachaar/status/2129640314420052121)

![Cover](figures/cover.jpg)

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

![Figure 1](figures/fig-01.jpg)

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

---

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

![Figure 2](figures/fig-02.jpg)

*Figure 2. Animated timeline of the first `/factory:run 3` execution on Paper Tracker (10:28 real time): T-002, T-006, and T-011 move in parallel through spec, isolated worktree builds, independent inspection, approval, and the merge queue, with live supervisor logs on the right (T-011 and T-002 auto-merged; T-006 escalated to a human because its 539-line diff exceeded the 400-line limit).*

*图 2. 在 Paper Tracker 上首次执行 `/factory:run 3` 的 10 分 28 秒实录动图：T-002、T-006、T-011 三张工单并行走过需求拆解、独立 worktree 构建、独立验收、审批与合并队列，右侧实时滚动工段长日志（T-011 与 T-002 自动合入，T-006 因改动达 539 行超过 400 行上限而升级交由人工审核）。*

---

# 2 工厂到底在干什么（What a Factory Actually Does）

汽车制造厂里，一副底盘从产线这头送进去，顺着一道道工位往前走，每个工位每次都按同样的手法只干一件事。正是这套固定工序，才让它称得上是「工厂」。

![Figure 3](figures/fig-03.png)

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

![Figure 4](figures/fig-04.png)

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

![Figure 5](figures/fig-05.png)

*Figure 5. Timeline from 1968 (Bob Bemer proposes a "software factory") and 1969 (Hitachi Software Works) to Today (coding agents read, change, test, and fix), highlighting Stripe's 1,000+ weekly agent PRs and Spotify's millions of automated merges, and mapping Claude Code primitives: worker → subagent (`.claude/agents/*.md`), procedure → skill (`.claude/skills/*/SKILL.md`), automatic check → hook (`.claude/hooks/*.sh`), own code copy → git worktree (`.claude/worktrees/`).*

*图 5. 软件工厂从 1968 年走到今天：半个世纪前写代码还是手艺活，如今编程 Agent 接管了读改测修；Stripe 与 Spotify 已跑出规模化先例。下方列出 Claude Code 的四块积木：工人 = `subagent`、规程 = `skill`、自动检查 = `hook`、独立代码副本 = `git worktree`，全是进 git 的纯文本文件。*

---

# 4 真正的硬骨头：一群 Agent 同改一个代码库（The Hard Part Is Many Agents Changing One Codebase）

真正的麻烦，是从好几个 Agent 同时扑向同一个仓库那一刻开始的，而且会从三个方向爆雷。

1. 第一类是**物理碰撞（physical collisions）**。几个 Agent 挤在同一份工作区里同时改同一个文件，一个改到一半的半成品直接把另一个的测试跑挂，最后谁也分不清哪行改动惹的祸。
2. 第二类是**逻辑碰撞（logical collisions）**，就算给每个 Agent 都分了独立副本也躲不过。两个 Agent 各自在自己的分支上改了同一份样式表，单拎出来看谁的都好使，一往一块儿合并立马打架。
3. 第三类最隐蔽，是**Agent 自己给自己打分过关**。Anthropic 的研究发现，让 Agent 评审自己刚写完的产出，它几乎稳稳当当地一顿猛夸；换成另一个被叮嘱「带着怀疑眼光挑刺」的独立 Agent，打出来的分数才老实得多（[Anthropic](https://www.anthropic.com/research/harness-design-long-running-apps)）。

![Figure 6](figures/fig-06.png)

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

![Figure 7](figures/fig-07.png)

*Figure 7. Layered diagram of "Loop, harness, factory": the loop sits inside a Claude Code harness (tools, memory, `CLAUDE.md`, skills) inside each isolated worktree; the AI software factory wraps tickets, parallel worktrees, an independent check, `main` merge, and run records into one system. Bottom-left callout: "A harness makes one agent useful. A factory makes many agents trustworthy."*

*图 7. 「循环、脚手架、工厂」三层嵌套图：最里层是调工具—读结果—做决策的循环，中层是配有工具、记忆、`CLAUDE.md` 与 skills 的单工位脚手架（Claude Code），最外层是把工单、并行 worktrees、独立验收、合入主干与运行台账串起来的 AI 软件工厂。左下角金句点题：脚手架让一个 Agent 好用，工厂让一群 Agent 靠得住。*

> **AI 软件工厂**是一套定义清晰、可反复执行的流程：它接住一个需求，让驻守在隔离工作区里的编程 Agent 逐站加工，由写代码之外的独立角色验收成果，再安全合入主干，同时把全过程记入台账，好让流程本身持续进化。

这个定义顺手也把几样常见玩法排除在外了。让一个 Agent 通宵死循环，充其量是单个工位连轴转；把 Claude Code 搬到云端跑，只是换了个地方摆工位；拉起一队 Agent 却不设独立检查，那叫缺了质检站。

![Figure 8](figures/fig-08.png)

*Figure 8. "What a factory is not": lists the five required traits (defined process, isolated workspaces, independent verification, safe merge, record of what happened) and shows three popular setups that are only pieces of a factory — one agent looping overnight, Claude Code in the cloud, and a team of agents with no independent checks.*

*图 8. 「哪些不算工厂」：顶部列出工厂缺一不可的五件套（清晰流程、隔离工作区、独立验证、安全合并、过程台账）；下面三个热门做法都只是其中一块拼图——单个 Agent 通宵循环只是单工位加班，云端 Claude Code 只是工位挪了个地儿，没配质检站的多 Agent 团队照样不算完整产线。*

---

# 6 解剖一座 AI 软件工厂（Anatomy of an AI Software Factory）

一座 AI 软件工厂由八个部件组成。每一件都严丝合缝地对应现实产线上的一个工位，而且在 Claude Code 里，每一件都是一份纯文本文件。

![Figure 9](figures/fig-09.png)

*Figure 9. Mapping table of "The eight parts of an AI software factory" across factory floor, AI software factory, and Claude Code: (1) Customer order → Intake (`issue + "factory" label`), (2) Kanban board → Work ledger (`factory/tickets/*.md`), (3) Engineering drawing → Spec before any code (`spec-writer` agent), (4) Work cell → Isolated station (`one worktree per builder`), (5) Line worker → Builder (`builder agent, fresh context`), (6) Quality inspector (highlighted) → Independent inspection (`evaluator, no edit tools`), (7) Andon cord → Gates and the stop cord (`builder-gate.sh + approver`), (8) Process engineer → Measure and improve (`runs/*.json + kaizen.md`).*

*图 9. AI 软件工厂八大部件三栏对照表：从厂房车间到软件工厂再到 Claude Code 实现——接单口、工单台账、动代码前先写 spec、独立工位、干净上下文的构建 Agent、高亮强调的独立质检（只读无编辑权限）、安灯拉绳与闸门、以及运行记录与持续改善台账。底部一句点明核心：写代码的绝不给自己打分，单这一条规矩就撑起了产出的可信度。*

摊开成一个项目，整座工厂就装在下面这棵小小的目录树里。

```plaintext
ai-software-factory/
├── CLAUDE.md                       # 每个 Agent 必读的项目规则
├── .claude/settings.json           # 权限配置与 worktree 根目录
├── plugins/factory/                # 工厂本体，打包成 Claude Code 插件
│   ├── agents/
│   │   ├── spec-writer.md          # 写工单说明（work order）
│   │   ├── builder.md              # 在独立 worktree 里干活
│   │   ├── evaluator.md            # 只读验收官
│   │   └── approver.md             # 拍板合并或升级人工
│   ├── skills/
│   │   ├── run/SKILL.md            # 产线工段长，/factory:run
│   │   ├── init/SKILL.md           # 把工厂装进你的仓库
│   │   └── board, approve, reject, add
│   ├── hooks/
│   │   ├── hooks.json              # 挂载下面两道钩子
│   │   ├── check-edit.sh           # 每次改完文件立刻跑一遍检查
│   │   └── builder-gate.sh         # 构建 Agent 想收工时卡一道门
│   ├── bin/factory                 # 把 CLI 挂进 Claude 的 PATH
│   └── scripts/
│       ├── cli.ts                  # 所有确定性步骤
│       └── listen-issues.sh        # 监听 GitHub Issue 自动接单
└── factory/
    ├── config.json                 # 命令清单、编辑检查、升级规则
    ├── tickets/                    # 共享台账，一单一份文件
    ├── specs/                      # 工单说明（work orders）
    ├── runs/                       # 运行记录与开销
    ├── evidence/                   # 验收官采回来的截图证据
    └── kaizen.md                   # 针对工厂自身的改进记录
```

工厂本体以 Claude Code 插件的形式交付，而每个接入的项目只在 **`factory/`** 目录下保存自己的状态。这么一拆，你随时可以清零台账而不动工厂，也可以升级工厂而不丢历史记录。

整条线的工段长（line supervisor），就是一条叫 **`/factory:run`** 的 skill。它负责把每张工单从上一站推到下一站，能并行的就并行拉起 Agent，但它自己从不亲手写一行产品代码。

## 1. 接单口：活怎么进来（Intake, where work enters）

每张工单就是 `factory/tickets/` 里的一个 Markdown 文件，既可以手写，也可以由监听器从打了 `factory` 标签的 GitHub Issue 自动生成。根本不用人去敲提示词，活自己就进了产线。

## 2. 台账：大家共看的一块进度看板（The ledger, a shared board of what is in progress）

每份工单文件都带着状态字段，从 `ready` 一路挪到 `merged`，活脱脱一张看板卡片。整条线上只有工段长有权改状态，所以并行干活的 Agent 绝不会抢着改看板把账搞乱。

## 3. 派工单：动代码前先把 spec 写死（The work order, a spec written before any code）

`spec-writer` Agent 会把每张工单拆成 3 到 6 条验收标准，而且每条都写死用哪个测试或哪张截图来作证。要是工单本身含糊不清，它绝不瞎猜，直接举手叫人来拍板。

## 4. 独立工位：一人一份代码副本（Isolated stations, one checkout per agent）

每个 builder 都在自己专属的 git worktree 里开工——独立目录、独立分支——哪怕两个 builder 同时改同一个文件，彼此也看不见对方改到一半的烂摊子。把这事配妥，在 builder 定义里只需要一行配置。

```markdown
---
name: builder
description: Implements exactly one factory ticket from its spec inside its own git worktree...
isolation: worktree
tools: Read, Edit, Write, Bash, Glob, Grep
model: sonnet
---
```

## 5. 构建员：一单开一个全新会话（Builders, one ticket per fresh session）

一个 builder 专心实现一份 spec，顺手补齐覆盖验收标准的测试、跑过检查再提交。要是被打回返工，也会另起一个全新的 builder 会话——通过 git 接手上一轮留下的代码，再把验收官的挑刺意见塞进提示词里。

## 6. 独立验收：写代码的绝不给自己打分（Independent inspection, where the builder never grades its own work）

另一个独立的 `evaluator` Agent 从没见过构建过程，它自己去重跑测试、给跑起来的应用截图，拿亲手采来的证据逐条核对验收标准。它手里压根没有编辑工具，所以只管挑毛病、上报问题，绝不可能偷偷替人擦屁股。

## 7. 闸门、安灯拉绳与合并队列（Gates, the stop cord and the merge queue）

两道钩子（hooks）充当产线的安灯拉绳（一拉就能叫停整条线）。`check-edit.sh` 会在每次编辑完立刻跑一遍快速类型检查——第一次试跑时，它就当场抓到一个 builder 导入了两个自己还没写的函数；`builder-gate.sh` 则在检查没过或代码还没提交时拦住 builder 不让它收工，同时设了重试上限，防止它陷进死循环。

验收过了之后，轮到 `approver` Agent 拍板：这笔改动是可以自动合并，还是必须交给真人看。凡是碰了数据库结构（schema）、工厂自身配置或依赖项的改动，一律硬性转交人工，没得商量。

![Figure 10](figures/fig-10.png)

*Figure 10. "Gates and the stop cord": two stop mechanisms protect `main` — stop cord 1 (`builder-gate.sh`) blocks a builder from finishing if checks fail or work is uncommitted (with a retry cap so it escalates instead of looping forever), and stop cord 2 (`approver`) either merges or escalates to a person (database schema, factory config, and dependencies always require a human with no override).*

*图 10. 「闸门与安灯拉绳」两道防线：第一道是 `builder-gate.sh` 钩子，检查失败或改动未提交就打回 builder，并设上限防死循环；第二道是 `approver` 审批官，拍板自动合并还是转交人工——碰了数据库 schema、工厂配置或依赖项的改动一律锁死走人工，审批官无权放行。*

获批的改动会排进一条**合并队列（merge queue）**，一次只合一条分支，并在合完后的代码上把检查整个重跑一遍，全绿了才真正提交。这种绝不能看心情发挥的活，全写死在确定性脚本——也就是 factory CLI 里，你在命令行里照样可以直接用 **`npm run factory --`** 调它。

这样一来，工厂里该确定的部分永远稳稳当当，压根不指望大语言模型临时发挥。

## 8. 度量与改善产线本身（Measurement and improvement of the line itself）

每张工单跑完，都会在 `factory/runs/` 留下一份运行记录，耗时、构建轮次、验收结论、最终结局一笔一笔记得清清楚楚。工厂自身暴露的毛病则记进 `factory/kaizen.md`——改一次 Agent 的作业指导书，后面排队的每一张工单都能直接受益。

八大部件全摊开了，想看清它们怎么咬合着转起来，最直截了当的办法就是跟着一张真实工单从头走到尾。

---

# 7 跟着一张真实工单走完全程（Following One Ticket Through the Line）

下面这张，是工厂在仓库自带的演示应用 Paper Tracker 上首次试跑时的真实工单。我特意把这个应用做得很简单，好让你把心思全放在看懂工厂怎么运转上，不用花精力琢磨业务代码。

工单 T-002 要加的功能很简单：一个边打字边筛选列表的搜索框。

![Figure 11](figures/fig-11.png)

*Figure 11. "One ticket through the line": end-to-end flow from GitHub issue labeled `"factory"` → Spec writer → Builder (in its own worktree, gated by checks) → Evaluator (on FAIL, feedback goes to a fresh builder session; on PASS, moves on) → Approver → Merge queue → `main` (posting a comment on the issue), with hard human-review rules and `factory/runs/T-001.json` run records.*

*图 11. 一张工单的产线全旅程：从打上 `"factory"` 标签的 GitHub Issue 进场，依次经过 Spec writer、独立 worktree 里的 Builder（卡着检查闸门）、Evaluator（不通过就打回全新 builder 会话返工，通过则放行）、Approver、合并队列，最后落入 `main` 并回帖通知；下方标出不可绕过的人工红线与 JSON 运行台账。*

**1.** 工单本身是 `factory/tickets/` 里的一份 Markdown 文件，手写或由监听器抓带 **factory** 标签的 GitHub Issue 生成都行。这一轮我敲了 `/factory:run 3`，一口气拎起了 T-002 和另外两张工单。

```markdown
---
id: T-002
title: Search papers by title or author
status: ready
priority: 2
---

## Request

在列表上方加一个搜索框，用户边输入边按论文标题或作者实时过滤，不区分大小写。
```

**2.** `spec-writer` 读完这张工单、`CLAUDE.md` 和现有代码，写出 `factory/specs/T-002.md`。它拟了六条验收标准，下面挑两条看，每条后面都挂着对应的检查手段：

```markdown
2. 输入 `dao` 时恰好显示 3 篇论文。其中 Mamba 只能通过作者字段
   "Gu and Dao" 匹配命中。（check: e2e test）
6. 在 1280px 和 390px 两种宽度、浅色和深色两套主题下，搜索框均显示在
   列表上方，按 Tab 切入焦点时带有清晰焦点环。（check: screenshot）
```

**3.** builder 在自己的独立 worktree 里开工，旁边另外两个 builder 也在并行干活。它把搜索框、实时过滤和空状态全写好了，补了五条 Playwright 端到端测试，跑完检查并提交。这是它汇报收工时的结尾：

```markdown
TICKET: T-002
TESTS: e2e/search.spec.ts (5 条测试覆盖标准 1-5) | check: pass | e2e: pass (35/35)
NOTES: 标准 6（截图验收）只验了一半。[...] 我没有肉眼核对 Tab 焦点环。
```

下面是它改完前后的对比效果。

![Figure 12](figures/fig-12.jpg)

*Figure 12. Before-and-after demo video of T-002 on Paper Tracker: left ("Before T-002: scroll and scan") requires scrolling through all 40 papers manually; right ("After T-002: type to filter") narrows the list instantly as you type `flash` into the new search box.*

*图 12. T-002 改动前后对比动图：左侧改动前只能在 40 篇论文里手动滚屏翻找，右侧加上搜索框后，敲下 `flash` 瞬间筛出 2 篇 FlashAttention 论文。*

**4.** 验收官压根不信 builder 的自述报告。它亲自跑到 builder 的 worktree 里把两套测试重跑了一遍，截了四张图，还自己动手写了个小脚本去模拟按 Tab 键切进搜索框——把 builder 留下的那块空白给补严实了。

```json
{
  "ticket": "T-002",
  "verdict": "PASS",
  "checks": { "check": "pass", "e2e": "pass" },
  "criteria": [
    { "n": 6, "met": true, "evidence": "两种宽度与两套主题下按 Tab 均可聚焦到搜索框，计算样式 outline 为 '2px solid' 且使用 --focus 主题色。" }
  ]
}
```

**5.** 接下来 `approver` 跑一遍升级检查。8 个文件、171 行改动，一条硬红线都没踩中，于是它审完 diff 自己拍了板。

```json
{
  "ticket": "T-002",
  "decision": "MERGE",
  "reason": "升级检查全部通过；改动仅限前端搜索框，严守 spec 边界，未涉及存储数据、安全逻辑或服务端。"
}
```

**6.** 因为几分钟前 T-011 刚合进去，合并队列先把 T-002 合到最新代码上，对着合并后的整份代码重跑一遍检查，确认没冲突没翻车才落盘提交。

```plaintext
$ npm run factory -- merge T-002 worktree-agent-ad561de7bc404e381
{"id":"T-002","result":"merged","branch":"worktree-agent-ad561de7bc404e381"}
```

每一步全都留档在 `factory/runs/T-002.json` 里。从写 spec 到合入主干一共花了 9 分钟，下面就是最终落进 `main` 的真实效果。

![Figure 13](figures/fig-13.jpg)

*Figure 13. Demo video of the merged T-002 feature live on `main`: typing `dao` into the Paper Tracker search box filters the 40-paper library down to the exact 3 matching papers — including Mamba matched via its authors "Gu and Dao" — and switches cleanly across sidebar views.*

*图 13. 合入 `main` 后的实机演示动图：在搜索框输入 `dao`，40 篇论文精准筛出 3 篇（其中 Mamba 正是通过作者「Gu and Dao」命中），与左侧阅读状态切换顺畅联动。*

---

# 8 两张工单并行跑起来长什么样（Two Tickets in Parallel）

当然，你完全可以同时开跑多张工单——这本来就是搭这座工厂的初衷。

下面这个例子里，我同时发出了两张工单：一张就是刚才看到的加搜索框，另一张是加一个深色模式开关（dark mode toggle）。

两张工单都跑完之后，工厂在 GitHub 上自动打了个汇总 PR，所有改动一目了然，方便你一把审完。它长下面这个样子。

![Figure 14](figures/fig-14.png)

*Figure 14. Consolidated GitHub Pull Request `#1` (`T-002 Search papers by title or author, T-007 Dark mode toggle`) generated by the factory: summarizes build counts, evaluator verdicts (`FAIL → PASS → PASS` for T-002; `PASS` for T-007), approver decisions (`MERGE`), and the clean diffstat of 10 product files changed (excluding the `factory/` ledger).*

*图 14. 工厂自动生成的汇总 PR（`#1`）：顶部一张表把两张工单的构建轮次、验收官结论（T-002 历经 `FAIL → PASS → PASS`、T-007 一次 `PASS`）和审批结果摆得明明白白，下面只列真正改动的产品文件 diffstat（10 个文件），自动剔除 `factory/` 台账噪音。*

PR 里还贴心地附上了截图，把功能加上前后的界面并排摆出来让你一眼看清变化：

![Figure 15](figures/fig-15.png)

*Figure 15. Before-and-after screenshot comparison embedded in the PR description: light-theme search filtering for `"llama"` (top), dark-theme author search for `"touvron"` (middle), and combined view + tag + search filtering (bottom).*

*图 15. PR 描述里自动嵌入的前后对比截图：浅色模式下搜 `"llama"` 实时过滤、深色模式下按作者搜 `"touvron"`，以及阅读状态 + 标签 + 搜索框的组合筛选，改前改后一眼分明。*

---

# 9 把这套工厂搬进你自己的项目（Bringing the Factory to Your Own Project）

这套工厂跟演示应用半点不绑死。所有 Agent、skills、hooks 和 CLI 都装在插件里，你自己的仓库只需要留着自己的配置、工单和运行记录。

最省事的上手办法，是直接把下面这段提示词丢给你正在跑的编程 Agent，让它替当前所在的项目把整套工厂配齐：

> 请从 https://github.com/patchy631/ai-software-factory 在当前仓库里搭起这套 AI 软件工厂。
>
> 1. 先通读那个仓库的 README，重点看「Bring the factory to your own codebase」一节。
> 2. 对照它的就绪清单检查当前项目：Node 22.18+、jq、干净且全绿的默认分支，以及四条单命令——setup、check（lint 或类型检查加单元测试，耗时约一分钟）、e2e 和 screenshot。如果 e2e 或 screenshot 不适用，用 `true` 占位。把每条命令都实跑一遍，告诉我哪些过了、哪些缺了或不稳定，并给出修复建议；没经过我同意，别动产品代码。
> 3. 如果还没有 `CLAUDE.md`，先按技术栈、常用命令、目录结构和项目约定起草一份，给我看过再保存。
> 4. 在项目作用域安装该插件：
>   claude plugin marketplace add patchy631/ai-software-factory --scope project
>   claude plugin install factory@ai-software-factory --scope project
> 5. 帮我提前拟好跑 `/factory:init` 时要填的答案：
>   - 那四条命令
>   - 必须由人工审核的敏感路径：鉴权、计费、基础设施、CI 配置、依赖清单、数据库迁移、`.claude/` 和 `factory/`
>   - 建议的 `maxDiffLines` 上限
>   - 从当前代码库真实缺口里挑出 3 到 5 张小巧的起步工单，每张都写清验收标准
> 6. 到这儿停住，别做任何 git 提交。提醒我重启 Claude Code 去跑 `/factory:init`，并把第 5 步整理的清单交给我照着用。

## 使用插件（Using Plugin）

下面再看看怎么手动把它当插件用。先拿仓库里的 Paper Tracker 练练手，四条命令就能跑起来。

```bash
git clone https://github.com/patchy631/ai-software-factory.git ai-software-factory && cd ai-software-factory
npm ci && npx playwright install chromium
npm run check && npm run e2e
claude --plugin-dir plugins/factory
```

进了 Claude Code 以后，敲 `/factory:board` 看工单看板，敲 `/factory:run 1` 就能放一张工单上产线。

想装进你自己的仓库，在项目根目录跑两条命令，剩下的插件会自己适配你的项目：

```bash
claude plugin marketplace add patchy631/ai-software-factory --scope project
claude plugin install factory@ai-software-factory --scope project
# then, inside Claude Code
/factory:init
```

`/factory:init` 会自己摸出你的安装、检查、端到端测试和截图命令，每条都实跑一遍验真。接着它把这些命令、builder 需要的权限，以及必须交人工审的敏感路径（比如数据库迁移、鉴权和 CI 配置）一并整理进 `factory/config.json`，而且动手写文件前会先找你确认一次。

整套东西唯一的硬门槛，是你得有一条**单一的 `check` 命令**——能一口气跑完类型检查和测试，而且在干净工作区上稳稳全绿，因为后面每一道工位都要拿它当验货标尺。

还有一步配置特别容易踩坑：无头模式（headless runs，包括那个 GitHub Issue 监听器）在文件夹还没于交互式 Claude Code 会话里被信任过一次之前，会直接忽略项目的 `.claude/settings.json`。

每个工位跑的都是你自己的 Claude 套餐、共用你的用量额度，而一张工单走完全程至少要起四次 Agent 会话。最稳妥的起步姿势，是先挑一张小巧、需求写得清清楚楚的工单跑 `/factory:run 1`，再按你审得过来的速度慢慢往上加并行 builder。

制造业管这叫「**按需定拍（pacing production to demand）**」——工厂产能要是甩开评审员一大截，最后无非是堆起一座谁都看不过来的待审改动大山。

其余细节都在 [README](https://github.com/patchy631/ai-software-factory#bring-the-factory-to-your-own-codebase) 里写透了，包括怎么把仓库收拾就绪、每个配置项的含义、一套 Python 示例，以及怎么按需魔改这套插件。

---

# 10 核心要点（The Key Takeaway）

AI 软件工厂并不是造出一个更聪明的 Agent。它是**围着一群普通 Agent 搭起来的一套流程**——分清工位、独立验收、留好急停开关，再把所有流经产线的事记进台账。真正让 Agent 产出靠得住的，是包在它外头的这套验证体系。

撑起整套设计的，是四条铁打的主意：

- **动手前先把「做到什么算完」写死。** 每个工位都对着一份带有可验证标准的 spec 打分。
- **给每个 builder 划出独立工位。** 一人一个 worktree、每次只合并一条分支，并行干活才不会撞车。
- **绝不让写代码的自己给自己打分。** 只读验收官自己采证据，硬规则拍板哪些改动必须真人过目。
- **记下每一次运行，反过来升级产线。** 改好一条 Agent 作业规程，后面排队的每张工单都能直接受益。

把这个仓库当成一块模板，别照抄照搬。里面那四个工位只是跑通的一套样板，换成你自己的团队，完全可以往里加安全评审工位、性能检查、数据库迁移 skill，或者懂你们设计系统的专属 Agent——每一项都不过是插件里多添一份纯文本文件，或者在 `factory/config.json` 里多写一行配置。

这条产线还会自己越磨越顺。每次升级人工、验收翻车或评审打回，都会在 `factory/runs/` 和 `factory/kaizen.md` 里留痕；顺着这些记录修补产线，后面跑出来的每一单都会更稳，质量才跟得上飙升的产量。

把能写清 specification 的活交给产线，真人只守住升级上来的硬骨头。工程师的本职，正在从亲手敲下每一笔改动，转向**设计那条替你写代码的产线**。

整座工厂、Paper Tracker 演示应用和它的待办工单都开源在这个 [repo](https://github.com/patchy631/ai-software-factory) 里，README 把安装、配置和二次定制写得清清楚楚。它直接跑在你现有的 Claude 套餐上，放一张工单过一遍产线就能亲眼见效——而下一步，就是动手设计一座属于你自己的软件工厂。

![Figure 16](figures/fig-16.jpg)

*Figure 16. Screenshot of the open-source `patchy631/ai-software-factory` GitHub repository README ("AI Software Factory on Claude Code"), featuring an illustrated factory blueprint where tickets `T-002`, `T-006`, `T-011` flow through `spec-writer.md`, `builder.md`, `evaluator.md`, and `approver.md` toward `main` or a `needs-human` tray.*

*图 16. 开源仓库 `patchy631/ai-software-factory` 的 README 首页截图：上方插画勾勒了整条产线——工单从左侧木板进入，依次流过 `spec-writer.md`、`builder.md`、`evaluator.md`、`approver.md` 四个工位，合格品直通 `main`，拿不准的掉进底部的 `needs-human` 托盘交由人工处理。*

感谢阅读。

祝好！:)
