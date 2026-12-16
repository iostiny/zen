<!-- part: 04-part4 | sections: 9-11 -->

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

![Figure 17](../figures/fig-17.png)

*Figure 17. Terminal session showing three fresh background subagents stress-testing avalanche mode (confirming all four riders outrun the avalanche by holding only the up arrow), with the custom Token Weather mod in the status bar reading "Cloudy · 27% of context · 271.3k / 1M".*

*图 17. 终端里三个全新后台子 Agent 压测雪崩模式（复现「光按上键四名滑手全都能跑赢雪崩」），底部状态栏正是自定义的 Token Weather mod，实时预报「多云 · 上下文占用 27% · 271.3k / 1M」。*

凡是重复干了好几遍的事，统统自动化。同一个毛病纠正过两回？直接写成 lint 规则。要是漏网之鱼溜过了你的防线，先问清楚哪道检查本该拦住它，再让 Claude 修 bug 的同时顺手把那道检查补上。发现自己老在反复发同一句 prompt？上定时任务（scheduled task），连第一句 prompt 都省得发。下面这条，就是我给 Shred The Halls 配的夜间「雪道巡逻队」：

> `/schedule` 每天晚上，用全部滑手把 Shred The Halls 的每一种模式都滑一遍。一旦发现谁卡住动不了，或者最高分没存上，就带着复现步骤和修复代码提一个 PR。一切正常就直接收工。

Claude 当然不可能每次都修得严丝合缝。要是第二天醒来看到个你不想合的 PR，就把 Claude 这次欠缺的考量补进上面那句 prompt 里，好让它明晚长记性。还有，每逢新模型发布，记得跑一遍 `/doctor prompt-audit`，把配置里那些已经过时的旧指令清一清。

---

# 今晚就试一把（Try it tonight）

把野心放大！挑那个你一直拖着没敢动的大活。

写一段话把目标讲透，要它交一段演示视频，然后安心去睡。等到第二天早上，看看你最想发出去的第二条消息是什么——再顺手问问 Claude：当初到底缺了什么，才能让它不靠你催、自己一路走到那一步。

![Figure 18](../figures/fig-18.png)

*Figure 18. Pangram authenticity analysis of this article: 97% Human, 0% AI-assisted, 3% AI ("Human-Written").*

*图 18. 本文的 Pangram 原创度检测结果：97% 人类撰写、0% AI 辅助、3% AI（判定为「Human-Written」）。*
