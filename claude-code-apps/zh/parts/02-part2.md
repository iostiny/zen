<!-- part: 02-part2 | sections: 4-6 -->

# 4 把拍板放进 Artifact 里（Make decisions in artifacts）

光看一份文字方案，根本看不出镜头应该架在 Clawd 身后 3.4 米还是 7 米。真踩上雪板滑个五秒钟，答案立马见分晓。

所以每当碰上品味和手感这类说不清、得亲眼看的抉择，直接要一个 [artifact](https://code.claude.com/docs/en/artifacts)——就是 Claude 从终端或桌面端直接发到一个私密链接上的可交互活页面。

> 给我做一个 artifact，在 Aurora Woods 路段放三种机位方案。凡是你刚才靠猜定下来的参数，全都加上滑块，再配个按钮能把我的选择一键复制成 prompt。

有些 artifact 可以长留着，让 Claude 随着开发进度自动更新；也有些就是用完即扔的一次性小面板，专用来快速拍板。

![Figure 7](../figures/fig-07.jpg)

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

![Figure 8](../figures/fig-08.png)

*Figure 8. Context scoping for subagents: Side task (/subtask) inherits the full conversation; Review (a fresh subagent) gets cut off from conversation history and only sees the app to break; Big sweep ("Use a workflow") splits nine zones across dedicated agents while others verify each finding.*

*图 8. 子 Agent 上下文切分三法：支线任务（`/subtask`）继承完整对话；评审排雷（全新子 Agent）切断历史上下文，只给成品让它专心搞破坏；全域排查（「Use a workflow」）把九个区域分片包干，再另派 Agent 逐条复现证伪。*

---

# 6 拿 TLA+ 去扫你的状态机（Point TLA+ at your state machines）

有些 bug 藏得极深，非得撞上一种从没人试过的事件先后顺序才会爆出来。

用 TLA+，你只需定义清楚系统的各个状态，剩下的交给模型检验器（model checker）去穷举所有可能的事件排列顺序。咱们大多数人平时哪有空从头啃 TLA+，但现在你可以直接让 Claude 替你写。

Claude Code 的创始人 Boris Cherny 之前就用证明语言 Lean 给 Claude Agent SDK 干过类似的事——寥寥几条短 prompt，直接[榨出 16 个修 bug 的 PR](https://x.com/bcherny/status/2102543349102338309)。

写这篇文章时，我让 Claude 用 TLA+ 检查了一遍 Shred The Halls。它一眼就盯上了「滑过终点」和「写入存档」之间那道时间缝隙，随手写了个 18 行的形式化模型，里头只定了一条规矩：滑完的一局必须算数。结果检验器才走了四步，就把这条规矩给击穿了。

![Figure 9](../figures/fig-09.png)

*Figure 9. Terminal transcript of Claude writing Run.tla, running TLC to trigger an invariant violation on FinishedRunsCount in four steps (DropIn → Finish → Pause → Restart), reproducing the 496,682-point score wipe in a real browser, patching pause(), and re-verifying zero errors.*

*图 9. Claude 终端实录：先写出 `Run.tla` 并运行 TLC，四步就打穿 `FinishedRunsCount` 不变量（DropIn → Finish → Pause → Restart）；接着在浏览器里复现「跑出 496,682 分却存成 0 分」；最后修复 `pause()` 并复测通过，模型检验零报错。*

原来玩家冲过终点后，会有三秒钟的庆祝动画，等动画播完才会保存分数。如果你偏偏在这三秒内按了暂停并点 Restart 重开，刚才的得分直接就没了。Claude 在浏览器里把这一幕原样复现了出来：妥妥拿了 496,682 分夺冠，结果个人最高分栏里明晃晃躺着个零。

![Figure 10](../figures/fig-10.jpg)

*Figure 10. Timeline of the score-loss bug caught by TLA+: normally a three-second celebration after the finish line leads to saving 496,682 points; pausing and hitting Restart mid-celebration jumps straight to a new run so Save never runs, leaving Best score: 0.*

*图 10. TLA+ 揪出的吞分 bug 时序图：按预期，冲线后播完三秒庆祝动画便落盘存下 496,682 分；但在庆祝中途暂停并重开，游戏直接起新局，存档逻辑压根没跑，最高分惨变 0。*

修好这个 bug 其实就一行代码的事。但前面那 36 趟盲跑测试里压根没撞上过，因为自动驾驶永远不会不耐烦。以后你要是写自动保存、重试机制或者数据同步这类逻辑，不妨试试这句：

> 用 TLA+ 给这套同步逻辑建个模，把核心不变量（invariants）用大白话列出来。每找到一个反例，都先在真实实现里复现一遍，确认后再动手修。

牵扯事件先后顺序的问题，上 TLA+；要证明某条性质对所有输入永远成立（比如连击倍率绝不超过 10，或者退款金额绝不超过实付金额），上 Lean。不管用哪一个，你测的都是代码的抽象模型，模型本身也可能写岔。所以规矩得自己过一遍眼，而且一定要它拿出真实复现。

要是觉得 TLA+ 门槛还是有点高，[属性测试（property tests）](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)同样是管住 Agent 别糊弄的好招数。写一条你笃定绝不该破的断言（「滑完的一局必须算数」），再用 fast-check 或 Hypothesis 这类库随机轰出几千组输入去死命证伪它，把中途暂停、重开这些骚操作全涵盖进去。
