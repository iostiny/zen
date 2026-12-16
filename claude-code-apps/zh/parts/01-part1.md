<!-- part: 01-part1 | sections: 1-3 -->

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

![Figure 3](../figures/fig-03.jpg)

*Figure 3. A Claude Project coordinating four parallel threads for Shred The Halls: "Brighten the aurora" is Ready for review (#14), "Add a ghost rider" is Waiting on you, while pause-menu and avalanche-stutter threads stay Working—and a new fireworks frame-drop report is automatically routed to the particle-profiling thread.*

*图 3. Claude Project 为 Shred The Halls 同时调度四条并行线程的界面：右侧栏里「调亮极光」已提 PR #14 待审、「添加幽灵滑手」在等你拍板、暂停菜单和雪崩卡顿两条线程仍在干活；中间刚补提的「小镇烟花掉帧」，被总调度识别出同属粒子系统，直接并给了已在做性能剖析的线程。*

你还可以在项目的全局指令（project instructions）里定好规矩，明确什么事才值得来打断你：

> 容易撤回的改动，你自己拍板就行，回头告诉我你选了什么。如果要改存档格式，或者准备合代码，先问我并给出你的推荐方案。凡是会碰到同一批文件的活（比如雪板物理），全留在同一条线程里做。边做边 commit 和 push，给我留一个随时能试玩的构建版本。

[Projects](https://x.com/ClaudeDevs/status/2108621476538781878) 在桌面端、网页端和手机端都能用。在终端里，你也能让单个会话玩出差不多的效果，只要交代一句：「你来当编排官（orchestrator）。把每项任务交给跑在独立 git worktree 里的后台子 Agent，收齐结果后你来把关。」

---

# 3 把应用做得让 Claude 自己玩得转（Build the app so Claude can use it）

如果整篇文章你只带走一条建议，带走这条就够了。Shred The Halls 内置了可设种子的随机机制（seeded randomness）、可单步推进的时钟（steppable clock），还直接把对手滑手的 AI 搬过来做了套自动驾驶（autopilot）。这意味着 Claude 可以把任意滑手瞬移到雪山的任意位置，也能精准定格在任意一帧。

![Figure 4](../figures/fig-04.jpg)

*Figure 4. Three deterministic jump-in checkpoints Claude can launch directly: Cocoa Express Gap (Start Holly at 1,070 m), Crystal Cavern (Start Clawd at 1,925 m), and Santa's Leap (Start Clawd at 2,530 m).*

*图 4. Claude 可一键直达的三个确定性测试锚点：Cocoa Express Gap（Holly 从 1,070 米起跑飞跃列车）、Crystal Cavern（Clawd 从 1,925 米切入冰洞磨杆）、Santa's Leap（Clawd 从 2,530 米飞跃圣诞老人雪橇）。*

它甚至可以关掉画面渲染直接「盲跑」，10 秒钟就能滑完 36 趟——换算成人手玩，差不多得滑上一个钟头。靠这套机制，它用三种不同操作方式，把所有滑手和游戏模式的组合全测了个遍：

![Figure 5](../figures/fig-05.jpg)

*Figure 5. Playtest matrix across all 4 riders: Full autopilot wins 4 of 4 races and escapes 4 of 4 avalanches (Best Freestyle 621,510); only holding the up arrow still wins 2 of 4 races and escapes 4 of 4 avalanches (14,597); touching nothing wins 0 of 4 (17,585).*

*图 5. 四名滑手全模式盲跑实测表：全自动驾驶 4 战全胜且全部逃脱雪崩（自由式最高 621,510 分）；光按住上方向键竟然也能赢下 4 场里的 2 场、全员逃脱雪崩（14,597 分）；啥键不按则 0 胜 0 逃（17,585 分）。*

放到你的业务应用里，这对应的可能是一个预置数据的测试库、一个测试账号，以及直达每个冷门页面状态的深链接。在做下一个新功能之前，先让 Claude 把这些基础设施搭出来，后面开的所有会话都能跟着吃红利。在桌面端，Claude 可以直接在 Browser 面板里验收改动；在终端里，试试 `/verify`。

想把「怎么启动并检查你的应用」固化下来，就写一个叫 [`verify` 的 skill](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)，丢进 `.claude/skills/` 目录。拿这款游戏来说，里头写的就是怎么拉起服务、选定滑手、一键跳到 Santa's Leap 赛道段。这样 Claude 在提交代码前，自己就知道先跑一遍 `verify` skill。

只要 Claude 有了量化的衡量手段，你就可以直接给它立一个目标：

> `/goal` 不能有任何一名滑手光按住上方向键就能赢下比赛，同时自动驾驶用四名滑手都必须还能赢。不许改雪板操控手感，也不许动测试本身。每一轮都打印出名次表，或者跑满 25 轮就停。

立好 [`/goal`](https://code.claude.com/docs/en/goal) 之后，每轮结束都会有第二个模型出来当裁判：没达标就把 Claude 退回去重做。这位裁判只能看到对话记录，所以一定得让 Claude 把实测证据打在输出里。你还得把「什么不许改」画死，不然模型最容易钻的空子，就是干脆把比赛改成谁也赢不了。

还有一条死规矩：绝对别让 Claude 碰测试代码。要是干活的人顺手就能改考卷，这场考试从根上就废了。

![Figure 6](../figures/fig-06.jpg)

*Figure 6. Diagram of Claude's 36-run playtest verification loop: (1) Give Claude a way in (seeded randomness, steppable clock, autopilot) → (2) Play every combination (4 riders × 3 modes × 3 styles = 36 runs in ~10s) → (3) See who wins (discovering one key wins 2 of 4 races) → loop back via /goal.*

*图 6. Claude 36 趟盲跑验证闭环示意图：（1）先开测试入口（随机种子、单步时钟、自动驾驶）→（2）穷举组合（4 滑手 × 3 模式 × 3 操法，约 10 秒跑完 36 趟）→（3）查看胜负结果（揪出「单键赢一半」）→ 借 `/goal` 改游戏后自动回炉再测。*
