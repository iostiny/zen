<!-- part: 03-part3 | sections: 7-8 -->

# 7 合上电脑盖子（Close the laptop）

Shred The Halls 的预告片一共 17 个镜头、1,400 帧，全是逐帧画出来的。压根没必要让人守在屏幕前干瞪着。写这篇文章用的所有试玩测试，也全都是在云端跑完的。

[云端会话（cloud sessions）](https://claude.dev/blog/claude-code-in-the-cloud/)最舒服的地方在于：你合上笔记本电脑，它照样干得热火朝天，而且你在哪儿都能随时回它一句。我特享受出门遛弯的时候，掏出手机还能继续打磨这款游戏。趁着你还在顺手反馈刚做出来的东西时，就留在手边接着调；一旦你心里已经门儿清「做到什么样算完」，直接甩手交给云端就行。

![Figure 11](../figures/fig-11.jpg)

*Figure 11. Claude Code Desktop showing the session menu's "Continue in cloud" option while Shred The Halls runs in the aurora-lit village on the right, ready to hand off the 17-shot, 1,400-frame trailer render.*

*图 11. Claude Code 桌面端会话菜单中的「Continue in cloud」选项：雪板刻滑手感刚敲定并推送，剩余 17 个镜头、1,400 帧的预告片渲染无需占着本机，直接一键转交云端继续跑。*

只要让你的电脑保持唤醒状态，本地开发其实也能放心走开。

![Figure 12](../figures/fig-12.jpg)

*Figure 12. Quick reference comparing Terminal and Desktop workflows for three away-from-keyboard tasks: handing work to the cloud (claude --cloud vs. Continue in cloud), starting local work from a phone (claude remote-control --spawn worktree vs. Settings → Code toggle), and keeping a Mac awake (caffeinate -i vs. default Desktop sleep prevention).*

*图 12. 离机续跑速查对照表（终端 vs 桌面端）：把活转交云端（`claude --cloud` 对比菜单项 Continue in cloud）、用手机拉起本机会话（`claude remote-control --spawn worktree` 对比设置项开关），以及防休眠保活（macOS `caffeinate -i` 对比桌面端默认开启防休眠）。*

![Figure 13](../figures/fig-13.jpg)

*Figure 13. Claude Code Desktop Settings → Code panel showing Remote Control toggles ("Let your phone and claude.ai start sessions here", "Sessions with no folder", "Let cloud sessions run commands here in auto mode") and Sleep settings keeping the computer awake while Claude works.*

*图 13. Claude Code 桌面端 Settings → Code 配置面板：上方控制是否允许手机和 claude.ai 在本机启动会话或由云端自动执行命令，下方 Sleep 区默认开启「Claude 工作时保持电脑唤醒」与远程控制保活。*

等你的电脑连上之后，同一个项目就可以本地和云端双管齐下。比方说，某项任务非得挂你公司的 VPN，或者必须调起本机模拟器验证触屏手势，直接点名把那条线程派回你电脑上跑就行。

走开之前，别忘了先给 main 分支加上保护，再配好自动模式（auto mode）。云端项目线程不会套用你本地仓库里的 hooks 或权限规则，所以该卡死的检查必须写进 CI，能少给的密钥（secrets）尽量少给。想找一套起步配置，可以参考 Claude Code 的[最佳实践](https://code.claude.com/docs/en/best-practices)。

至于本地会话，你还可以再加一层保险：把所有「干了就收不回来」的操作——比如清空未提交的改动——全写进[拒绝规则（deny rules）](https://code.claude.com/docs/en/permissions)。Claude Code 会先过一遍拒绝规则，压根不给自动模式插手的机会。

---

# 8 把本地会话当收件箱用（Treat local sessions like an inbox）

有些活确实还是在本地跑更靠谱。在没配 GPU 的云端会话里，Shred The Halls 每渲染一帧都要一到三秒。截几张静态图还凑合，但雪崩那段到底丝不丝滑，靠这根本看不出来。

在终端里，敲一条 `claude agents` 就能[把所有后台会话列成一张总表](https://code.claude.com/docs/en/agent-view)。顺手输入个新任务还能直接拉起一条新会话，它会自动切进一个全新的 git worktree 再动代码。

![Figure 14](../figures/fig-14.png)

*Figure 14. The `claude agents` terminal inbox grouping six Shred The Halls sessions by state: Ready for review (aurora #14), Needs input (ghost rider), Working (avalanche stutter, ios touch, rival pace), and Completed (pause menu), with an inline bar to launch a new task.*

*图 14. 终端里的 `claude agents` 收件箱视图：六个 Shred The Halls 后台会话按状态分栏——待审（aurora #14）、待回复（ghost rider）、进行中（avalanche stutter、ios touch、rival pace）与已完成（pause menu），底部直接输入即可新开会话。*

在[桌面端应用](https://code.claude.com/docs/en/desktop)里，Claude 甚至能读取并给你的其他本地会话发消息。你可以随便拉一个问：「现在哪些会话在等我回复？幽灵滑手和对手配速这两边的改动会不会打架？」接着按住 Option 键点击某条会话（Windows 和 Linux 上按 Alt），就能分屏并排打开。

![Figure 15](../figures/fig-15.jpg)

*Figure 15. Claude Code Desktop split view: the Aurora session checks four sibling sessions, spots that iOS touch needs a steering decision and warns that Ghost rider and Rival pace both edit line 22 of src/sim.js, while the iOS touch pane opens alongside with interactive choice cards.*

*图 15. Claude Code 桌面端分屏视图：左侧 Aurora 会话巡查全部四条本地会话后汇报，仅有 iOS touch 在等输入，且 Ghost rider 与 Rival pace 同时改动了 `src/sim.js` 第 22 行存在冲突风险；右侧同步展开 iOS touch 的触控转向选项卡片。*

再分享几条能让本地体验爽上一个台阶的小窍门：

- 把开发用的 `.env` 文件写进 `.worktreeinclude`，这样每次拉出[新的 worktree](https://code.claude.com/docs/en/worktrees) 时会自动把它带过去。
- 让 Claude 给每个 worktree 各自配独立的端口和数据库，免得这边会话还美滋滋地以为自己在验证雪崩效果，结果测的是隔壁会话的进程。
- 如果你想让新开的 worktree 基于本地还没 push 的提交，而不是远端默认分支，把 `worktree.baseRef` 设成 `"head"`。
- 在你信得过的仓库里，前台终端会话收尾时直接敲 `/ship`。Claude 会帮你[提好 PR](https://code.claude.com/docs/en/ship-command)、自己做一轮评审，还会一路死磕 CI 报错和评审意见，直到收拾妥当只等你点合并。

不过，凡是高风险的改动，以及后面别的代码都会照抄的架构模式，我还是要求[必须有人亲自过目](https://claude.dev/blog/solving-code-review-at-anthropic/)——或者盯着 Claude 摆出来的实测证据逐项核验。

![Figure 16](../figures/fig-16.jpg)

*Figure 16. Risk-tiered merge checklist: Claude runs tests, /verify, and /code-review on every change, while human effort scales with risk—a menu typo merges on green, new carving requires riding it yourself, and a new save format requires reading the code to ensure old saves still load.*

*图 16. 按风险分层的合入把关矩阵：无论改动大小，Claude 都会跑满测试、`/verify` 与 `/code-review`；人工介入则按风险递增——菜单改错字绿灯直合、改刻滑手感需亲自滑一遍、改存档格式则必须亲眼审代码确认兼容旧存档。*
