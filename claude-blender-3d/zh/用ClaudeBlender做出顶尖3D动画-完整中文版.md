# 用 Claude + Blender 做出顶尖 1% 的 3D 动画

**How to Make Top 1% 3D Animations With Claude + Blender (50+ Free Prompts)**

**Finn（@finnardley）著**

发布于 2026-12-07 · 原文链接：[x.com/finnardley/status/2129835160669446371](https://x.com/finnardley/status/2129835160669446371)

![Cover](figures/cover.jpg)

*Cover. Three viral 3D and 2.5D animation styles side by side: a comic-outlined character in a top hat and green coat (Zelva style), a 2D cartoon figure inside a dimly lit 3D room (Ricks Clips style), and a 3D human figure alongside a full red anatomical vascular cutaway (Zack D. Films style).*

*封面图。三种当红 3D 与 2.5D 动画风格并排展示：左为美漫描边风高礼帽绿外套角色（Zelva 风格），中为置身昏暗 3D 室内场景的 2D 卡通小人（Ricks Clips 风格），右为 3D 人体模型与通体猩红血管解剖透视并列（Zack D. Films 风格）。*

---

# 引言（Overview）

眼下大多数想拿 Claude 做 3D 动画的人，都还卡在扁平的 HTML / Three.js 画面里。这招一个月前确实管用，我自己当时也在发这类作品：

> 嵌入推文 [@finnardley](https://x.com/finnardley/status/2120993184561995884)（2026-11-12）：「刚用纯 HTML 代码让 Claude 生成了一整段动画视频——单文件 HTML 里用 JavaScript 在 Canvas 上逐帧手绘机器人、铁锈和每一颗铆钉，零外部素材；在无头浏览器里自己把帧渲染出来，自己盯着看、哪儿显得廉价就当场改掉；最后导出所有帧，用 ffmpeg 拼成完整视频。」

问题在于，现在满大街 500 个账号都在刷一模一样的扁平风，早就看腻了。要是转头去用 AI 视频生成工具（AI video generators），一旦开始批量自动化、反复重抽镜头（remaking shots）来挑能用的画面，账单很快就会炸掉——更别提画面里的文字动不动就扭曲变形，镜头也始终给不出干净利落的运镜爆发感（camera movement bursts）。

过去两周，我实打实烧了 2000 多美元的额度，攒出了一套能直接操控 Blender 的 Claude skill，外加 50 套提示词模板。有了这套东西，你就能直接在本地做出真正的 3D 动画，拿去发 Shorts、TikTok、知识解说、产品宣传片，或者完整的 YouTube 长视频都没问题。先看看眼下信息流里最能打的几种 3D 风格：

![Figure 1](figures/fig-01.jpg)

*Figure 1. Split-screen reel showcasing three dominant short-form 3D styles: painterly comic close-up (Zelva style), a 2D character sawing a railroad track ahead of an oncoming train in a 3D Blender set (Ricks Clips style), and a 3D anatomical cutaway revealing the human circulatory system (Zack D. Films style).*

*图 1. 三分屏样片合集，展示眼下信息流里最吃香的三种短视频 3D 风格：美漫手绘质感特写（Zelva 风）、在 3D Blender 铁轨场景中迎着驶来列车锯铁轨的 2D 小人（Ricks Clips 风），以及直接切开展示人体血管系统的 3D 科普动画（Zack D. Films 风）。*

> （先打个预防针，这篇指南干货密度拉满，建议先收藏免得找不着。不管你是做不露脸视频（faceless videos）、Shorts、TikTok、接单剪辑，还是产品动画，这套流程都能帮你省下好几个月的 Blender 学习成本，也不用再往 AI 视频额度里白白烧钱。）

要是这篇东西真帮到你了，顺手点个赞、转一下或者引用发条推，对我帮助特别大。我折腾了好几周才搭出来、写了几个小时才整理好，你动动手指只要两秒钟。

---

# 目录（Contents）

- [1 七分钟一次性配好环境](#1-七分钟一次性配好环境7-minute-one-time-setup)
- [2 这 50 套 3D 模板里到底装了什么](#2-这-50-套-3d-模板里到底装了什么what-u-actually-get-inside-the-50-3d-templates)
- [3 值得拆解的 12 个 3D 灵感频道](#3-值得拆解的-12-个-3d-灵感频道12-youtube-channels-to-study-for-3d-inspo-and-what-to-steal-from-each)
- [4 彩蛋：压缩包里还塞了哪些狠货](#4-彩蛋压缩包里还塞了哪些狠货bonus-what-else-is-packed-inside-finn-x-blender-mcpzip)
- [5 免费领取一站式 Skill 与 50 套提示词](#5-免费领取一站式-skill-与-50-套提示词get-the-all-in-one-skill--50-prompts-free)

---

# 1 七分钟一次性配好环境（7-minute one-time setup）

整套流程只在 Claude Desktop 里接一次就行，配好就能一直用：

1. 下载免费的 Blender，装上 Blender MCP 插件。干活的时候让 Blender 在后台一直开着就行。
2. 拉到文章最底部，从免费工具包链接里下载 **finn-x-blender-mcp.zip** 这个 skill 文件（别解压）。
3. 打开 `Claude -> Plugins -> Add -> Upload Plugin`，直接把那个 zip 压缩包拖进去。
4. 在 Claude 里接一个生图工具，用来先出参考静帧（ref stills）——哪个平台都能原生接入，直接扔你自己的参考图进去也行。
5. Claude 第一次请求接管控制 Blender 时，点一下「允许（Allow）」。
6. 输入 **`/finn-x-blender-mcp`**，后面跟两句话说清楚你想要什么样的 3D 镜头，回车开工。

```text
/finn-x-blender-mcp 6-second living x-ray shot of a shark using Shark.blend with thin white callout lines
```

![Figure 2](figures/fig-02.jpg)

*Figure 2. Claude Desktop workspace ("Back at it, Finn") with `blender-mcp` and `higgsfield` connected on Opus 5.5, invoking `/finn-x-blender-mcp` for a 4-second 3D detective case-file shot above a four-step pipeline: `1. approve ref still first`, `2. build in Blender MCP`, `3. check 1x 4K test frame`, `4. render 180 frames`.*

*图 2. Claude Desktop 实操界面：在 Opus 5.5 下同时挂载了 `blender-mcp` 与 `higgsfield` 连接器，输入 `/finn-x-blender-mcp` 要求生成一段 4 秒的侦探案卷 3D 镜头（封面页滑开露出底下的蓝图），下方列出四步工作流：`1. 先拍板参考静帧` → `2. 用 Blender MCP 搭场景` → `3. 检查单张 4K 测试帧` → `4. 渲染 180 帧`。*

---

# 2 这 50 套 3D 模板里到底装了什么（what u actually get inside the 50 3d templates）

这 50 套模板几乎把 Shorts、TikTok、YouTube 和商业接单里真正在用的 3D 视觉风格一网打尽了，而且你可以把里面的主体随便换成任何产品、物件或主题。从风格化短视频，到机械剖面拆解、暗黑系 3D 科普应有尽有：

![Figure 3](figures/fig-03.jpg)

*Figure 3. Six-tile style showcase of the 3D templates: Zelva (Stylized 3D), Ricks Clips (2.5D in Blender), Zack D. Films (3D Explainers), Jared Owen (Mechanical 3D roller coaster), fern (Dark Cinematic 3D night-vision HUD), and `/finn-x-blender-mcp` (4K living X-ray shark with white anatomical callouts).*

*图 3. 模板库六宫格风格一览：Zelva 风格化 3D、Ricks Clips Blender 2.5D、Zack D. Films 3D 科普解剖、Jared Owen 机械过山车 3D、fern 暗黑电影感夜视 HUD 镜头，以及 `/finn-x-blender-mcp` 实测出品的 4K 鲨鱼活体 X 光透视与白色标注线。*

- **3D 科普解说与剖面拆解（3d explainers & cutaways）：** 活体 X 光透视镜头（living x-ray shots）、暗色工作台上的机器/产品爆炸图（exploded views）、神经网络、DNA 双螺旋、多米诺骨牌链、微缩房间。
- **商业、财经与 SaaS（business, finance & SaaS）：** 向上拔起的 3D 柱状图、股价折线图、堆叠钞票、雕塑价位带（statue price bands）、时间轴轨道、人群统计阵型、正反对比画面。
- **叙事镜头与视觉钩子（storytelling & visual hooks）：** 侦探案卷桌（顶页滑开露出底下的蓝图）、HUD 扫描界面、发光灯箱台（light tables）、报纸头版头条、复古电视机画框、带白色细标注线的暗调主角物件。
- **地图、地球仪与宏大场景（maps, globes & worlds）：** 棋子会自己移动的战术作战室沙盘、发光地图路线追踪、玻璃地球仪、地形低空掠过（terrain flyovers）、3D 照片视差效果（3d photo parallax）。
- **3 秒留存小组件与动态图形（3-second retention widgets & motion graphics）：** 指纹扫描、地图扫描、6 位验证码、手机屏幕样机、碎裂玻璃标题卡。

![Figure 4](figures/fig-04.jpg)

*Figure 4. Two-panel animated preview contrasting a 2D cartoon character standing in a wide stylized 3D hillside scene (left) with a 3D survival-story sequence where a character climbs a ladder into a wooden treehouse as a zombie approaches below (right).*

*图 4. 两分屏动态预览：左侧是站在开阔 3D 山坡风景里的 2D 卡通角色，右侧是 3D 生存故事镜头——主角正顺着木梯爬上树屋，下方树林里一只僵尸步步逼近。*

---

# 3 值得拆解的 12 个 3D 灵感频道（12 YouTube channels to study for 3d inspo (and what to steal from each)）

在敲下第一条提示词之前，先花 15 分钟看看顶尖 3D 频道是怎么掐剪辑节奏、怎么走镜头调度、怎么在前 3 秒把观众死死钩住的。下面这份就是我自己在用的灵感片单——上到坐拥 840 亿播放的 Shorts 巨无霸，下到只发了 10 条视频就起飞的潜力小号：

![Figure 5](figures/fig-05.jpg)

*Figure 5. Reference channel cards for two benchmark 3D creators: fern (`@fern-tv`, 5.8M subscribers, 774.1M total views) with moody high-contrast storytelling thumbnails, and Jared Owen (`@JaredOwen`, 4.5M subscribers, 550.3M total views) with clean mechanical cutaway thumbnails.*

*图 5. 两个标杆 3D 频道的参考卡片：上方是 fern（580 万订阅、累计 7.741 亿播放）的暗黑强对比叙事封面，下方是 Jared Owen（450 万订阅、累计 5.503 亿播放）的机械剖面科普封面（宇航服 11 层拆解、过山车原理与航天飞机任务）。*

## 爆款风格化 3D 与 2.5D 短视频（viral stylized 3d & 2.5d Shorts）

- **[Zelva](https://www.youtube.com/@zelvastudio)**（19 条视频，1260 万播放）：漫画/厚涂风布光加上戏剧张力拉满的机位角度，一眼就能从千篇一律的公版 3D 里跳出来。
- **[Ricks Clips](https://www.youtube.com/@ricksclips3000)**（23.1 万订阅，4.85 亿播放）：把极简的 2D 角色丢进色彩鲜活的 3D Blender 世界里（光一条铁轨主题的 Short 就干了 3300 万播放）。
- **[Zack D. Films](https://www.youtube.com/@zackdfilms)**（2990 万订阅，848 亿播放）：重点学他怎么第 1 帧就直接切进动作高潮、一句废话开场白都不留。和模板里的 Living X-Ray（活体透视）、Exploded View（爆炸图）绝配。

## 暗黑氛围感 3D 叙事与长视频节奏（moody 3d storytelling & long-form pacing）

- **[fern](https://www.youtube.com/@fern-tv)**（580 万订阅，7.74 亿播放）：暗黑情绪打光和缓慢 3D 镜头推进（push-ins）的行业标杆。直接对应模板里的 Station Nine、Case File 和 Detective HUD。
- **[LEMMiNO](https://www.youtube.com/@LEMMiNO)**（590 万订阅，6.88 亿播放）：学他那套极简白色标注线、档案纸张滑动和克制干净的暗色地图。对应 Light Table（灯箱台）和 Map Route Trace（地图路线追踪）。
- **[MagnatesMedia](https://www.youtube.com/@MagnatesMedia)**（190 万订阅，1.95 亿播放）：商业故事类视频的头号参考——报纸头版、钞票堆叠和 3D 照片视差效果玩得炉火纯青。

## 3D 剖面拆解、科普与地图（3d cutaways, science & maps）

- **[Jared Owen](https://www.youtube.com/@JaredOwen)**（450 万订阅，5.5 亿播放）：全 YouTube 最干净利落的机械爆炸图和带标注的 3D 剖面解说。
- **[neo](https://www.youtube.com/@neoexplains)**（300 万订阅，4.18 亿播放）：重点扒他的玻璃地球仪、地形低空掠过，以及发光的国界线与路线轨迹。

## 不到 15 条视频就起飞的小号——偷开头切角，别照抄选题（tiny breakout channels under 15 videos）

- **[Dig Deep 3D](https://www.youtube.com/@digdeep3d)**（11 条视频，1790 万播放）：「一个［平平无奇的东西］是怎么变成［离谱硬核大工程］的」这一套爆款句式。
- **[PivotAndPinion](https://www.youtube.com/@pivotandpinion)**（8 条视频，1060 万播放）：拿 3D 机械科普切进供给稀缺的小语种市场（泰米尔语）。
- **[cove3D](https://www.youtube.com/@cove3d)**（9 条视频，610 万播放）：专讲「日常人人都会犯的小错误」的 3D 科普，观众看完顺手就会甩进群聊。
- **[BuildUp 3D](https://www.youtube.com/@thebuildup3d)**（10 条视频，290 万播放）：历史名城与地标建筑的延时建造过程（比如拉斯维加斯大道、时代广场）。

---

# 4 彩蛋：压缩包里还塞了哪些狠货（bonus: what else is packed inside finn-x-blender-mcp.zip）

省得你来回倒腾五六个下载包，我直接把我整套 3D 和动画技术栈全塞进了 **finn-x-blender-mcp.zip** 里——只传一次插件，Claude 会按你的需求自动路由到对应的引擎去干活：

- **4K Blender MCP + 50 套镜头模板：** X 光透视、爆炸图、地球仪、3D 图表、地图、UI 小组件一应俱全，外带完整的搭建手册（build manual）和排障指南（triage guide）。
- **[Ricks Clips](https://www.youtube.com/@ricksclips3000) 2.5D/3D 迷你工作室（4.85 亿播放 · `ricks-clips-studio/`）：** 一整套 Claude + Three.js + Remotion 的迷你制片厂，内置 20 个已做好骨骼绑定（rigged）的角色、1930 年代闹市街区与杂货店 3D 场景、镜头语法规范、自动构图质检，以及轻量/完整两档打光方案。
- **Roblox 3D Blender 与 Minecraft 3D Blender 工作流：** 零成本的 Claude Code × Blender 故事动画全套跑法——正是那些狂揽 4 亿+ 播放的 Roblox 故事频道，以及前 9 条视频就冲破 1000 万播放的 Minecraft 3D Shorts 新号背后在用的同一套打法。
- **爆款全代码动画工作流（viral full-code animation workflows）：** **[Kurzgesagt](https://www.youtube.com/@kurzgesagt)**（40 亿播放）、**[The Infographics Show](https://www.youtube.com/@TheInfographicsShow)**（70 亿播放）、火柴人代码动画（Stickman code animations）以及地图科普（Map Explainers），全部直接挂在 **`/finn-x-blender-mcp`** 里统一调度。

---

# 5 免费领取一站式 Skill 与 50 套提示词（get the all-in-one skill + 50 prompts (free)）

点击这里领取 **finn-x-blender-mcp.zip**（全部内容已打包成单个 Claude 插件）以及完整的 50+ 提示词库：

[finnvault-56v.pages.dev/?vault=2](https://finnvault-56v.pages.dev/?vault=2)
