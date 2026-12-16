# 我如何用 Claude Code 打造应用

**How I use Claude Code to build apps**

**Addy Osmani（@addyosmani）著**

发布于 2026-12-15 · 原文链接：[x.com/addyosmani/status/2132737146096353512](https://x.com/addyosmani/status/2132737146096353512)

![Cover](figures/cover.png)

*Cover. "How I use Claude Code to build apps" on a warm terracotta background alongside a dark snow-capped mountain silhouette traced by a dotted snowboarding trail winding down from the summit.*

*封面图。暖赭红底色上的《How I use Claude Code to build apps》，右侧是一座白雪覆顶的剪影雪山，一条点状滑行轨迹从山巅一路蜿蜒冲向山脚。*

---

# 引言（Overview）

**太长不看版（TL;DR）：把野心放大。挑一个你觉得对 Claude 来说太大的活，一口气全交出去。接着给 Claude 铺一条自己验收活计的路子，比如让它把应用跑起来亲自试玩。要是 Claude 卡壳了，问清楚它缺了什么再给补上，下次它就能不用你插手、自己走得更远。**

我刚用 Claude Code 做了款圣诞主题的单板滑雪游戏，叫 [Shred The Halls](https://claude.ai/artifact/ACwVjAUcdEe4EzqNKdE4YD)。正好借这个机会，带大家走一遍我平时用 Claude 打造应用的一套做法，希望能有点启发。

![Figure 1](figures/fig-01.jpg)

*Figure 1. Gameplay trailer for Shred The Halls (47s), rendered directly by the game's own physics and renderer: descending from the sunlit summit starting gate through a moving train, ice cave, and aurora-lit village.*

*图 1. Shred The Halls 的实机预告片（47 秒），由游戏自身的物理引擎与渲染器逐帧生成：从阳光山顶起点出发，飞跃行驶中的列车、滑过冰洞，最终冲入极光下的圣诞小镇。*

游戏里，你会化身 Claude Code 的吉祥物 Clawd，从阳光灿烂的山顶一路冲下，飞跃疾驰而过的列车、沿着冰洞里的栏杆一路磨板（grind），最后落进极光笼罩的圣诞小镇——全程就在一个浏览器标签页里跑完。

![Figure 2](figures/fig-02.jpg)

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

---

# 1 放大野心，直接要一整套成品（Be ambitious and ask for the whole build）

大多数人找 Claude 干活，要的还不到它真本事的一个零头。

我以前就写过一篇谈怎么[对 Agent 更有野心](https://x.com/addyosmani/status/2128026328871952420)的文章。早些年模型还不强，大家摸索出一套把大活切碎了喂的习惯，结果这习惯一直黏在手上没甩掉。Shred The Halls 有四名滑手、三种模式、长达三公里的雪山赛道。但我没跟它来回扯皮五十轮去凑这些东西，开局直接甩了一段这样的话：

> 给我做一个 3D 圣诞单板滑雪游戏，让我能扮演 Clawd 去滑。从阳光明媚的山顶出发，滑到极光下的小镇收尾。刻滑（carving）手感要够快，大跳台起飞得有腾空巨爽的感觉。手机上也必须能玩。你自己上手试玩，然后给我剪一条预告片。
>
> 记住，我对细节和品质的要求高到离谱。音效和配乐一定要惊艳。

注意看，这段话里一个框架名、一个物理引擎都没提。

这段 prompt 只讲了玩起来的「手感（feeling）」，而所谓手感，本质上是一大串小决策攒出来的。当你冲上最大的跳台腾空时，游戏时间会放慢到约一半速度，镜头拉远，背景音乐也闷了下来。只要你把最在乎的优先级讲给 Claude 听，这类细节它自己就能拿捏出来。放到一个十年的老代码库里，这招一样好使：

> 结账页在低端 Android 手机上用着发卡。查清楚为什么，在不改支付 API 的前提下把耗时压到两秒以内。给我发一段改动前后的对比录屏。

我特别爱在 prompt 里要一段录屏，因为这等于逼着 Claude 必须亲自把应用跑起来操作一遍，才能录得到画面。

就拿 Shred The Halls 的预告片来说，它调用的是游戏真正的物理引擎和渲染器。也就是说，如果不真的把跃过火车这一段做通、跑顺，它根本录不出跳火车的镜头。

我还建议试着提点「你以为不太可能做到」的要求。做 Shred The Halls 时，我跟 Claude 说等初版完工后，我要它把游戏整体打磨得再好上 5 到 10 倍。你也可以拿这招去试探那些你觉得「已经挺不错、但还能冲到封神」的地方：

> 这个页面已经挺快了，但我觉得里头藏着一个被我们漏掉的 10 倍提速空间。去把它找出来。别动应用的核心功能，把优化前后的耗时数据贴给我看。

第一段话还憋不出来？那就让 Claude 反过来采访你，再让它把你的回答整理成稿。凡是你一时答不上来的问题，恰恰就是动工之前最值得先想明白的坑。

*注：真正顶尖的游戏离不了刻意打磨——角色、世界观、关卡设计都得下功夫，尤其是你想让玩家玩完一遍还想再玩。这里讲的思路跟这并不冲突，无非看你愿意在前期投入多少时间去拉高上限。*

---

# 2 只管跟一个 Claude 聊，让它去调度别的（Talk to a Claude and let it run the others）

一旦要做的东西复杂起来，就把它放进一个 Claude [项目（project）](https://code.claude.com/docs/en/claude-projects)里。Project 本质上是跟一位「总调度（coordinator）」保持一条长期在线的对话。总调度会把活派发给各个线程（threads），每个线程都是一整套完整的 Claude Code 会话，默认跑在独立的云端机器上。总调度负责看它们的汇报，同时随时待命回你的话。

这样一来，你完全可以聊得随意、跳跃一点。打个比方，你把游戏试玩几局，随手记下一堆毛病（比如雪崩时掉帧卡顿、极光太暗），再顺口定个新需求（比如想跟自己的幽灵回放竞速），全揉进一条消息甩过去。过一会儿你又发现小镇烟花也会掉帧，直接丢一句过去，总调度自己会判断该把这条更新转给哪条线。

![Figure 3](figures/fig-03.jpg)

*Figure 3. A Claude Project coordinating four parallel threads for Shred The Halls: "Brighten the aurora" is Ready for review (#14), "Add a ghost rider" is Waiting on you, while pause-menu and avalanche-stutter threads stay Working—and a new fireworks frame-drop report is automatically routed to the particle-profiling thread.*

*图 3. Claude Project 为 Shred The Halls 同时调度四条并行线程的界面：右侧栏里「调亮极光」已提 PR #14 待审、「添加幽灵滑手」在等你拍板、暂停菜单和雪崩卡顿两条线程仍在干活；中间刚补提的「小镇烟花掉帧」，被总调度识别出同属粒子系统，直接并给了已在做性能剖析的线程。*

你还可以在项目的全局指令（project instructions）里定好规矩，明确什么事才值得来打断你：

> 容易撤回的改动，你自己拍板就行，回头告诉我你选了什么。如果要改存档格式，或者准备合代码，先问我并给出你的推荐方案。凡是会碰到同一批文件的活（比如雪板物理），全留在同一条线程里做。边做边 commit 和 push，给我留一个随时能试玩的构建版本。

[Projects](https://x.com/ClaudeDevs/status/2108621476538781878) 在桌面端、网页端和手机端都能用。在终端里，你也能让单个会话玩出差不多的效果，只要交代一句：「你来当编排官（orchestrator）。把每项任务交给跑在独立 git worktree 里的后台子 Agent，收齐结果后你来把关。」

---

# 3 把应用做得让 Claude 自己玩得转（Build the app so Claude can use it）

如果整篇文章你只带走一条建议，带走这条就够了。Shred The Halls 内置了可设种子的随机机制（seeded randomness）、可单步推进的时钟（steppable clock），还直接把对手滑手的 AI 搬过来做了套自动驾驶（autopilot）。这意味着 Claude 可以把任意滑手瞬移到雪山的任意位置，也能精准定格在任意一帧。

![Figure 4](figures/fig-04.jpg)

*Figure 4. Three deterministic jump-in checkpoints Claude can launch directly: Cocoa Express Gap (Start Holly at 1,070 m), Crystal Cavern (Start Clawd at 1,925 m), and Santa's Leap (Start Clawd at 2,530 m).*

*图 4. Claude 可一键直达的三个确定性测试锚点：Cocoa Express Gap（Holly 从 1,070 米起跑飞跃列车）、Crystal Cavern（Clawd 从 1,925 米切入冰洞磨杆）、Santa's Leap（Clawd 从 2,530 米飞跃圣诞老人雪橇）。*

它甚至可以关掉画面渲染直接「盲跑」，10 秒钟就能滑完 36 趟——换算成人手玩，差不多得滑上一个钟头。靠这套机制，它用三种不同操作方式，把所有滑手和游戏模式的组合全测了个遍：

![Figure 5](figures/fig-05.jpg)

*Figure 5. Playtest matrix across all 4 riders: Full autopilot wins 4 of 4 races and escapes 4 of 4 avalanches (Best Freestyle 621,510); only holding the up arrow still wins 2 of 4 races and escapes 4 of 4 avalanches (14,597); touching nothing wins 0 of 4 (17,585).*

*图 5. 四名滑手全模式盲跑实测表：全自动驾驶 4 战全胜且全部逃脱雪崩（自由式最高 621,510 分）；光按住上方向键竟然也能赢下 4 场里的 2 场、全员逃脱雪崩（14,597 分）；啥键不按则 0 胜 0 逃（17,585 分）。*

放到你的业务应用里，这对应的可能是一个预置数据的测试库、一个测试账号，以及直达每个冷门页面状态的深链接。在做下一个新功能之前，先让 Claude 把这些基础设施搭出来，后面开的所有会话都能跟着吃红利。在桌面端，Claude 可以直接在 Browser 面板里验收改动；在终端里，试试 `/verify`。

想把「怎么启动并检查你的应用」固化下来，就写一个叫 [`verify` 的 skill](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)，丢进 `.claude/skills/` 目录。拿这款游戏来说，里头写的就是怎么拉起服务、选定滑手、一键跳到 Santa's Leap 赛道段。这样 Claude 在提交代码前，自己就知道先跑一遍 `verify` skill。

只要 Claude 有了量化的衡量手段，你就可以直接给它立一个目标：

> `/goal` 不能有任何一名滑手光按住上方向键就能赢下比赛，同时自动驾驶用四名滑手都必须还能赢。不许改雪板操控手感，也不许动测试本身。每一轮都打印出名次表，或者跑满 25 轮就停。

立好 [`/goal`](https://code.claude.com/docs/en/goal) 之后，每轮结束都会有第二个模型出来当裁判：没达标就把 Claude 退回去重做。这位裁判只能看到对话记录，所以一定得让 Claude 把实测证据打在输出里。你还得把「什么不许改」画死，不然模型最容易钻的空子，就是干脆把比赛改成谁也赢不了。

还有一条死规矩：绝对别让 Claude 碰测试代码。要是干活的人顺手就能改考卷，这场考试从根上就废了。

![Figure 6](figures/fig-06.jpg)

*Figure 6. Diagram of Claude's 36-run playtest verification loop: (1) Give Claude a way in (seeded randomness, steppable clock, autopilot) → (2) Play every combination (4 riders × 3 modes × 3 styles = 36 runs in ~10s) → (3) See who wins (discovering one key wins 2 of 4 races) → loop back via /goal.*

*图 6. Claude 36 趟盲跑验证闭环示意图：（1）先开测试入口（随机种子、单步时钟、自动驾驶）→（2）穷举组合（4 滑手 × 3 模式 × 3 操法，约 10 秒跑完 36 趟）→（3）查看胜负结果（揪出「单键赢一半」）→ 借 `/goal` 改游戏后自动回炉再测。*

---

# 4 把拍板放进 Artifact 里（Make decisions in artifacts）

光看一份文字方案，根本看不出镜头应该架在 Clawd 身后 3.4 米还是 7 米。真踩上雪板滑个五秒钟，答案立马见分晓。

所以每当碰上品味和手感这类说不清、得亲眼看的抉择，直接要一个 [artifact](https://code.claude.com/docs/en/artifacts)——就是 Claude 从终端或桌面端直接发到一个私密链接上的可交互活页面。

> 给我做一个 artifact，在 Aurora Woods 路段放三种机位方案。凡是你刚才靠猜定下来的参数，全都加上滑块，再配个按钮能把我的选择一键复制成 prompt。

有些 artifact 可以长留着，让 Claude 随着开发进度自动更新；也有些就是用完即扔的一次性小面板，专用来快速拍板。

![Figure 7](figures/fig-07.jpg)

*Figure 7. An interactive "Camera options" artifact for Aurora Woods showing three live presets (Chase, Wide, Close), sliders for Distance (3.4 m), Height (1.6 m), and Base field of view (56°), and a "Copy as prompt" button.*

*图 7. 为 Aurora Woods 路段生成的交互式「机位选择」artifact：并排对比 Chase、Wide、Close 三种实机机位，底部配有距离（3.4 m）、高度（1.6 m）与基础视场角（56°）滑块，调顺手后点右侧按钮一键复制成 prompt。*

我的同事 Felix Rieseberg 前阵子[重构个人网站](https://felixrieseberg.com/made-by-mechanical-means/)时，一口气刷了大概 25 版原型，挑出顺眼的又让 Claude 再衍生出 5 套变体。整个项目前后跑了约 60 条线程，而他大半的活都是在手机上点完的。

不过，该亲手试玩还是得亲手玩。Claude 能帮你测出「死按一个键就能跑赢雪崩」，但到底算不算太简单，还是对圣诞清晨的五岁小孩刚刚好，这得由你来做主。

要是做一个从零开始的新应用，先让它给你出个点得动、串起主界面的交互原型页，调到你看着顺手了，再让 Claude 照着它写正式版本。

---

# 5 让子 Agent 互相挑刺（Have subagents argue）

我压根不需要给 Agent 排一张公司组织架构图。Claude 自己就很会拆活，很多时候单兵一个 Agent 就足够把事办漂亮。写这篇文章用到的整套试玩测试，全是在一个没开任何子 Agent 的会话里跑完的。但当你真要动用多个 Agent 时，关键在于想清楚「该给每一个喂多少上下文」：

- **顺手干个支线活，就给全量上下文。** 在终端里，`/subtask` 能拉起一个知晓你当前整段对话来龙去脉的子 Agent，干完把结果带回来。要是你想另起炉灶试试更陡的 U 型池（halfpipe），直接用 `/fork` 把当前对话克隆进一个新会话。
- **找人来做评审，就几乎什么都别告诉它。** 一个干干净净的新子 Agent 压根不知道你的代码「按理说应该怎么工作」，把应用直接扔给它，让它想办法搞崩。之前就有一个从未看过我开发对话的 Claude 查出个隐蔽毛病：按 V 键切到 Wide 广角镜头后，暂停菜单里显示的依然是「Chase camera」。面对代码 diff，`/code-review` 干的就是同样的事。只是千万别让它无休止地循环下去——我们内部有个 PR 一夜之间跑了[五十多轮](https://claude.dev/blog/solving-code-review-at-anthropic/)评审加修复，最后还是作者手动叫停的。要是三轮过后还在不停冒新问题，就该退后一步，重新审视整体方案了。
- **要做地毯式大排查，就每人只切一片。** 跟它说一句「Use a workflow（跑个工作流）」，Claude 就会[写一段编排脚本](https://code.claude.com/docs/en/workflows)去批量调度多个 Agent，确保山脚的小镇和山顶受到同等力度的照顾。（Pro 用户可在 `/config` 里开启 Dynamic workflows。）

> 用 workflow 对整座雪山的全部九个区域做压力测试：倒着落地、侧面撞护栏、半空中暂停。每揪出一个问题，都派一个新 Agent 专门尝试证伪它。最后只输出确实能复现的缺陷。

最后这两句话千万别省，不然你一整个下午都得泡在「核实一堆听着特像那么回事的假 bug 报告」里。

![Figure 8](figures/fig-08.png)

*Figure 8. Context scoping for subagents: Side task (/subtask) inherits the full conversation; Review (a fresh subagent) gets cut off from conversation history and only sees the app to break; Big sweep ("Use a workflow") splits nine zones across dedicated agents while others verify each finding.*

*图 8. 子 Agent 上下文切分三法：支线任务（`/subtask`）继承完整对话；评审排雷（全新子 Agent）切断历史上下文，只给成品让它专心搞破坏；全域排查（「Use a workflow」）把九个区域分片包干，再另派 Agent 逐条复现证伪。*

---

# 6 拿 TLA+ 去扫你的状态机（Point TLA+ at your state machines）

有些 bug 藏得极深，非得撞上一种从没人试过的事件先后顺序才会爆出来。

用 TLA+，你只需定义清楚系统的各个状态，剩下的交给模型检验器（model checker）去穷举所有可能的事件排列顺序。咱们大多数人平时哪有空从头啃 TLA+，但现在你可以直接让 Claude 替你写。

Claude Code 的创始人 Boris Cherny 之前就用证明语言 Lean 给 Claude Agent SDK 干过类似的事——寥寥几条短 prompt，直接[榨出 16 个修 bug 的 PR](https://x.com/bcherny/status/2102543349102338309)。

写这篇文章时，我让 Claude 用 TLA+ 检查了一遍 Shred The Halls。它一眼就盯上了「滑过终点」和「写入存档」之间那道时间缝隙，随手写了个 18 行的形式化模型，里头只定了一条规矩：滑完的一局必须算数。结果检验器才走了四步，就把这条规矩给击穿了。

![Figure 9](figures/fig-09.png)

*Figure 9. Terminal transcript of Claude writing Run.tla, running TLC to trigger an invariant violation on FinishedRunsCount in four steps (DropIn → Finish → Pause → Restart), reproducing the 496,682-point score wipe in a real browser, patching pause(), and re-verifying zero errors.*

*图 9. Claude 终端实录：先写出 `Run.tla` 并运行 TLC，四步就打穿 `FinishedRunsCount` 不变量（DropIn → Finish → Pause → Restart）；接着在浏览器里复现「跑出 496,682 分却存成 0 分」；最后修复 `pause()` 并复测通过，模型检验零报错。*

原来玩家冲过终点后，会有三秒钟的庆祝动画，等动画播完才会保存分数。如果你偏偏在这三秒内按了暂停并点 Restart 重开，刚才的得分直接就没了。Claude 在浏览器里把这一幕原样复现了出来：妥妥拿了 496,682 分夺冠，结果个人最高分栏里明晃晃躺着个零。

![Figure 10](figures/fig-10.jpg)

*Figure 10. Timeline of the score-loss bug caught by TLA+: normally a three-second celebration after the finish line leads to saving 496,682 points; pausing and hitting Restart mid-celebration jumps straight to a new run so Save never runs, leaving Best score: 0.*

*图 10. TLA+ 揪出的吞分 bug 时序图：按预期，冲线后播完三秒庆祝动画便落盘存下 496,682 分；但在庆祝中途暂停并重开，游戏直接起新局，存档逻辑压根没跑，最高分惨变 0。*

修好这个 bug 其实就一行代码的事。但前面那 36 趟盲跑测试里压根没撞上过，因为自动驾驶永远不会不耐烦。以后你要是写自动保存、重试机制或者数据同步这类逻辑，不妨试试这句：

> 用 TLA+ 给这套同步逻辑建个模，把核心不变量（invariants）用大白话列出来。每找到一个反例，都先在真实实现里复现一遍，确认后再动手修。

牵扯事件先后顺序的问题，上 TLA+；要证明某条性质对所有输入永远成立（比如连击倍率绝不超过 10，或者退款金额绝不超过实付金额），上 Lean。不管用哪一个，你测的都是代码的抽象模型，模型本身也可能写岔。所以规矩得自己过一遍眼，而且一定要它拿出真实复现。

要是觉得 TLA+ 门槛还是有点高，[属性测试（property tests）](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)同样是管住 Agent 别糊弄的好招数。写一条你笃定绝不该破的断言（「滑完的一局必须算数」），再用 fast-check 或 Hypothesis 这类库随机轰出几千组输入去死命证伪它，把中途暂停、重开这些骚操作全涵盖进去。

---

# 7 合上电脑盖子（Close the laptop）

Shred The Halls 的预告片一共 17 个镜头、1,400 帧，全是逐帧画出来的。压根没必要让人守在屏幕前干瞪着。写这篇文章用的所有试玩测试，也全都是在云端跑完的。

[云端会话（cloud sessions）](https://claude.dev/blog/claude-code-in-the-cloud/)最舒服的地方在于：你合上笔记本电脑，它照样干得热火朝天，而且你在哪儿都能随时回它一句。我特享受出门遛弯的时候，掏出手机还能继续打磨这款游戏。趁着你还在顺手反馈刚做出来的东西时，就留在手边接着调；一旦你心里已经门儿清「做到什么样算完」，直接甩手交给云端就行。

![Figure 11](figures/fig-11.jpg)

*Figure 11. Claude Code Desktop showing the session menu's "Continue in cloud" option while Shred The Halls runs in the aurora-lit village on the right, ready to hand off the 17-shot, 1,400-frame trailer render.*

*图 11. Claude Code 桌面端会话菜单中的「Continue in cloud」选项：雪板刻滑手感刚敲定并推送，剩余 17 个镜头、1,400 帧的预告片渲染无需占着本机，直接一键转交云端继续跑。*

只要让你的电脑保持唤醒状态，本地开发其实也能放心走开。

![Figure 12](figures/fig-12.jpg)

*Figure 12. Quick reference comparing Terminal and Desktop workflows for three away-from-keyboard tasks: handing work to the cloud (claude --cloud vs. Continue in cloud), starting local work from a phone (claude remote-control --spawn worktree vs. Settings → Code toggle), and keeping a Mac awake (caffeinate -i vs. default Desktop sleep prevention).*

*图 12. 离机续跑速查对照表（终端 vs 桌面端）：把活转交云端（`claude --cloud` 对比菜单项 Continue in cloud）、用手机拉起本机会话（`claude remote-control --spawn worktree` 对比设置项开关），以及防休眠保活（macOS `caffeinate -i` 对比桌面端默认开启防休眠）。*

![Figure 13](figures/fig-13.jpg)

*Figure 13. Claude Code Desktop Settings → Code panel showing Remote Control toggles ("Let your phone and claude.ai start sessions here", "Sessions with no folder", "Let cloud sessions run commands here in auto mode") and Sleep settings keeping the computer awake while Claude works.*

*图 13. Claude Code 桌面端 Settings → Code 配置面板：上方控制是否允许手机和 claude.ai 在本机启动会话或由云端自动执行命令，下方 Sleep 区默认开启「Claude 工作时保持电脑唤醒」与远程控制保活。*

等你的电脑连上之后，同一个项目就可以本地和云端双管齐下。比方说，某项任务非得挂你公司的 VPN，或者必须调起本机模拟器验证触屏手势，直接点名把那条线程派回你电脑上跑就行。

走开之前，别忘了先给 main 分支加上保护，再配好自动模式（auto mode）。云端项目线程不会套用你本地仓库里的 hooks 或权限规则，所以该卡死的检查必须写进 CI，能少给的密钥（secrets）尽量少给。想找一套起步配置，可以参考 Claude Code 的[最佳实践](https://code.claude.com/docs/en/best-practices)。

至于本地会话，你还可以再加一层保险：把所有「干了就收不回来」的操作——比如清空未提交的改动——全写进[拒绝规则（deny rules）](https://code.claude.com/docs/en/permissions)。Claude Code 会先过一遍拒绝规则，压根不给自动模式插手的机会。

---

# 8 把本地会话当收件箱用（Treat local sessions like an inbox）

有些活确实还是在本地跑更靠谱。在没配 GPU 的云端会话里，Shred The Halls 每渲染一帧都要一到三秒。截几张静态图还凑合，但雪崩那段到底丝不丝滑，靠这根本看不出来。

在终端里，敲一条 `claude agents` 就能[把所有后台会话列成一张总表](https://code.claude.com/docs/en/agent-view)。顺手输入个新任务还能直接拉起一条新会话，它会自动切进一个全新的 git worktree 再动代码。

![Figure 14](figures/fig-14.png)

*Figure 14. The `claude agents` terminal inbox grouping six Shred The Halls sessions by state: Ready for review (aurora #14), Needs input (ghost rider), Working (avalanche stutter, ios touch, rival pace), and Completed (pause menu), with an inline bar to launch a new task.*

*图 14. 终端里的 `claude agents` 收件箱视图：六个 Shred The Halls 后台会话按状态分栏——待审（aurora #14）、待回复（ghost rider）、进行中（avalanche stutter、ios touch、rival pace）与已完成（pause menu），底部直接输入即可新开会话。*

在[桌面端应用](https://code.claude.com/docs/en/desktop)里，Claude 甚至能读取并给你的其他本地会话发消息。你可以随便拉一个问：「现在哪些会话在等我回复？幽灵滑手和对手配速这两边的改动会不会打架？」接着按住 Option 键点击某条会话（Windows 和 Linux 上按 Alt），就能分屏并排打开。

![Figure 15](figures/fig-15.jpg)

*Figure 15. Claude Code Desktop split view: the Aurora session checks four sibling sessions, spots that iOS touch needs a steering decision and warns that Ghost rider and Rival pace both edit line 22 of src/sim.js, while the iOS touch pane opens alongside with interactive choice cards.*

*图 15. Claude Code 桌面端分屏视图：左侧 Aurora 会话巡查全部四条本地会话后汇报，仅有 iOS touch 在等输入，且 Ghost rider 与 Rival pace 同时改动了 `src/sim.js` 第 22 行存在冲突风险；右侧同步展开 iOS touch 的触控转向选项卡片。*

再分享几条能让本地体验爽上一个台阶的小窍门：

- 把开发用的 `.env` 文件写进 `.worktreeinclude`，这样每次拉出[新的 worktree](https://code.claude.com/docs/en/worktrees) 时会自动把它带过去。
- 让 Claude 给每个 worktree 各自配独立的端口和数据库，免得这边会话还美滋滋地以为自己在验证雪崩效果，结果测的是隔壁会话的进程。
- 如果你想让新开的 worktree 基于本地还没 push 的提交，而不是远端默认分支，把 `worktree.baseRef` 设成 `"head"`。
- 在你信得过的仓库里，前台终端会话收尾时直接敲 `/ship`。Claude 会帮你[提好 PR](https://code.claude.com/docs/en/ship-command)、自己做一轮评审，还会一路死磕 CI 报错和评审意见，直到收拾妥当只等你点合并。

不过，凡是高风险的改动，以及后面别的代码都会照抄的架构模式，我还是要求[必须有人亲自过目](https://claude.dev/blog/solving-code-review-at-anthropic/)——或者盯着 Claude 摆出来的实测证据逐项核验。

![Figure 16](figures/fig-16.jpg)

*Figure 16. Risk-tiered merge checklist: Claude runs tests, /verify, and /code-review on every change, while human effort scales with risk—a menu typo merges on green, new carving requires riding it yourself, and a new save format requires reading the code to ensure old saves still load.*

*图 16. 按风险分层的合入把关矩阵：无论改动大小，Claude 都会跑满测试、`/verify` 与 `/code-review`；人工介入则按风险递增——菜单改错字绿灯直合、改刻滑手感需亲自滑一遍、改存档格式则必须亲眼审代码确认兼容旧存档。*

---

# 9 放心让它压缩上下文（Let it compact）

对话一拉长，Claude 就会把前文压成一份摘要，接着往下干。在目前百万 token 窗口的模型上，这个动作默认会在[大约 40 万 token 附近](https://code.claude.com/docs/en/model-config#compaction-near-400k-on-a-1m-model)自动触发，我的建议是别去瞎折腾它，随它自己来。

摘要的毛病在于难免会丢掉些许细枝末节——不过绝大多数时候压根不碍事。真正该问自己的是：换一个全新会话，光靠磁盘上落盘的这些文件，能不能直接把活接起来？我误打误撞测试过一次：负责试玩 Shred The Halls 的那条会话手里只有游戏文件，一点历史对话记录都没有，照样几分钟就踩上雪板滑起来了。

它唯独还原不出来的，是当初做决定的「来龙去脉」。这款游戏的存档键名叫 `clawdmus`，谁也没写文档解释为啥叫这名。可要是后来有人看着别扭、手痒把它「整理」成跟游戏标题一致的名字，所有老玩家解锁的雪板就全丢了。每次上下文压缩（compaction）之后，根目录的 `CLAUDE.md` 都会被重新加载，所以我会在里头记上这么一笔：

> 跑长任务时，维护一份 `NOTES.md`，记下目标、我们拍了哪些板以及为什么、试过哪些行不通的路，还有下一步干什么。每次压缩完上下文，先去读一遍它。
> 别重命名 `clawdmus` 这个存档键，现有玩家存档都靠它。

这份笔记不光管压缩，你把任务切到云端，或者过完周末周一回来接茬时，它一样能救场。要是想从一开始就少把上下文弄乱，顺嘴问个旁枝末节用 `/btw`；走弯路了别跟模型来回掰扯，直接 `/rewind` 倒带撤回。你甚至可以提前给压缩指明方向：`/compact keep the carving and camera decisions, the trailer is next`（保留刻滑和机位决策，接下来剪预告片）。

当然，有时候弯路绕得实在太远，倒带都救不回来。那我就会直接把这版构建扔了——让 Claude 把踩坑攒下的经验写下来，然后换个写得更清楚的开场第一段，重开一条新会话。

---

# 10 让 Claude 亲手搭你的工作台（Have Claude build your setup）

每当你心里冒出「要是 Claude Code 还能顺手干点这个就好了」的念头，别忍着，直接把想法说清楚，[让它给你写个 mod](https://claude.dev/blog/getting-started-with-claude-code-mods/)。Mod 在终端和桌面端都能跑。

举个例子，我让 Claude 给我做了两个：一个叫 Blast Radius（爆炸半径），遇到危险命令先按下暂停，摊开给你看这一敲下去会波及哪些地方；另一个叫 Token Weather（Token 天气），专门预报我上下文窗口的「晴雨余量」。（行吧，我知道前面刚说完放心让它压缩——可上雪道之前瞄一眼天气预报，心里总归踏实点。）

![Figure 17](figures/fig-17.png)

*Figure 17. Terminal session showing three fresh background subagents stress-testing avalanche mode (confirming all four riders outrun the avalanche by holding only the up arrow), with the custom Token Weather mod in the status bar reading "Cloudy · 27% of context · 271.3k / 1M".*

*图 17. 终端里三个全新后台子 Agent 压测雪崩模式（复现「光按上键四名滑手全都能跑赢雪崩」），底部状态栏正是自定义的 Token Weather mod，实时预报「多云 · 上下文占用 27% · 271.3k / 1M」。*

凡是重复干了好几遍的事，统统自动化。同一个毛病纠正过两回？直接写成 lint 规则。要是漏网之鱼溜过了你的防线，先问清楚哪道检查本该拦住它，再让 Claude 修 bug 的同时顺手把那道检查补上。发现自己老在反复发同一句 prompt？上定时任务（scheduled task），连第一句 prompt 都省得发。下面这条，就是我给 Shred The Halls 配的夜间「雪道巡逻队」：

> `/schedule` 每天晚上，用全部滑手把 Shred The Halls 的每一种模式都滑一遍。一旦发现谁卡住动不了，或者最高分没存上，就带着复现步骤和修复代码提一个 PR。一切正常就直接收工。

Claude 当然不可能每次都修得严丝合缝。要是第二天醒来看到个你不想合的 PR，就把 Claude 这次欠缺的考量补进上面那句 prompt 里，好让它明晚长记性。还有，每逢新模型发布，记得跑一遍 `/doctor prompt-audit`，把配置里那些已经过时的旧指令清一清。

---

# 今晚就试一把（Try it tonight）

把野心放大！挑那个你一直拖着没敢动的大活。

写一段话把目标讲透，要它交一段演示视频，然后安心去睡。等到第二天早上，看看你最想发出去的第二条消息是什么——再顺手问问 Claude：当初到底缺了什么，才能让它不靠你催、自己一路走到那一步。

![Figure 18](figures/fig-18.png)

*Figure 18. Pangram authenticity analysis of this article: 97% Human, 0% AI-assisted, 3% AI ("Human-Written").*

*图 18. 本文的 Pangram 原创度检测结果：97% 人类撰写、0% AI 辅助、3% AI（判定为「Human-Written」）。*
