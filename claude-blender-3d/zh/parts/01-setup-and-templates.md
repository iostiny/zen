<!-- part: 01-setup-and-templates | sections: 1-2 -->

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

![Figure 2](../figures/fig-02.jpg)

*Figure 2. Claude Desktop workspace ("Back at it, Finn") with `blender-mcp` and `higgsfield` connected on Opus 5.5, invoking `/finn-x-blender-mcp` for a 4-second 3D detective case-file shot above a four-step pipeline: `1. approve ref still first`, `2. build in Blender MCP`, `3. check 1x 4K test frame`, `4. render 180 frames`.*

*图 2. Claude Desktop 实操界面：在 Opus 5.5 下同时挂载了 `blender-mcp` 与 `higgsfield` 连接器，输入 `/finn-x-blender-mcp` 要求生成一段 4 秒的侦探案卷 3D 镜头（封面页滑开露出底下的蓝图），下方列出四步工作流：`1. 先拍板参考静帧` → `2. 用 Blender MCP 搭场景` → `3. 检查单张 4K 测试帧` → `4. 渲染 180 帧`。*

---

# 2 这 50 套 3D 模板里到底装了什么（what u actually get inside the 50 3d templates）

这 50 套模板几乎把 Shorts、TikTok、YouTube 和商业接单里真正在用的 3D 视觉风格一网打尽了，而且你可以把里面的主体随便换成任何产品、物件或主题。从风格化短视频，到机械剖面拆解、暗黑系 3D 科普应有尽有：

![Figure 3](../figures/fig-03.jpg)

*Figure 3. Six-tile style showcase of the 3D templates: Zelva (Stylized 3D), Ricks Clips (2.5D in Blender), Zack D. Films (3D Explainers), Jared Owen (Mechanical 3D roller coaster), fern (Dark Cinematic 3D night-vision HUD), and `/finn-x-blender-mcp` (4K living X-ray shark with white anatomical callouts).*

*图 3. 模板库六宫格风格一览：Zelva 风格化 3D、Ricks Clips Blender 2.5D、Zack D. Films 3D 科普解剖、Jared Owen 机械过山车 3D、fern 暗黑电影感夜视 HUD 镜头，以及 `/finn-x-blender-mcp` 实测出品的 4K 鲨鱼活体 X 光透视与白色标注线。*

- **3D 科普解说与剖面拆解（3d explainers & cutaways）：** 活体 X 光透视镜头（living x-ray shots）、暗色工作台上的机器/产品爆炸图（exploded views）、神经网络、DNA 双螺旋、多米诺骨牌链、微缩房间。
- **商业、财经与 SaaS（business, finance & SaaS）：** 向上拔起的 3D 柱状图、股价折线图、堆叠钞票、雕塑价位带（statue price bands）、时间轴轨道、人群统计阵型、正反对比画面。
- **叙事镜头与视觉钩子（storytelling & visual hooks）：** 侦探案卷桌（顶页滑开露出底下的蓝图）、HUD 扫描界面、发光灯箱台（light tables）、报纸头版头条、复古电视机画框、带白色细标注线的暗调主角物件。
- **地图、地球仪与宏大场景（maps, globes & worlds）：** 棋子会自己移动的战术作战室沙盘、发光地图路线追踪、玻璃地球仪、地形低空掠过（terrain flyovers）、3D 照片视差效果（3d photo parallax）。
- **3 秒留存小组件与动态图形（3-second retention widgets & motion graphics）：** 指纹扫描、地图扫描、6 位验证码、手机屏幕样机、碎裂玻璃标题卡。

![Figure 4](../figures/fig-04.jpg)

*Figure 4. Two-panel animated preview contrasting a 2D cartoon character standing in a wide stylized 3D hillside scene (left) with a 3D survival-story sequence where a character climbs a ladder into a wooden treehouse as a zombie approaches below (right).*

*图 4. 两分屏动态预览：左侧是站在开阔 3D 山坡风景里的 2D 卡通角色，右侧是 3D 生存故事镜头——主角正顺着木梯爬上树屋，下方树林里一只僵尸步步逼近。*
