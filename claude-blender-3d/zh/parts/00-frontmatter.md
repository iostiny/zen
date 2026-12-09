<!-- part: 00-frontmatter | sections: title, intro, toc -->

# 用 Claude + Blender 做出顶尖 1% 的 3D 动画

**How to Make Top 1% 3D Animations With Claude + Blender (50+ Free Prompts)**

**Finn（@finnardley）著**

发布于 2026-12-07 · 原文链接：[x.com/finnardley/status/2129835160669446371](https://x.com/finnardley/status/2129835160669446371)

![Cover](../figures/cover.jpg)

*Cover. Three viral 3D and 2.5D animation styles side by side: a comic-outlined character in a top hat and green coat (Zelva style), a 2D cartoon figure inside a dimly lit 3D room (Ricks Clips style), and a 3D human figure alongside a full red anatomical vascular cutaway (Zack D. Films style).*

*封面图。三种当红 3D 与 2.5D 动画风格并排展示：左为美漫描边风高礼帽绿外套角色（Zelva 风格），中为置身昏暗 3D 室内场景的 2D 卡通小人（Ricks Clips 风格），右为 3D 人体模型与通体猩红血管解剖透视并列（Zack D. Films 风格）。*

---

# 引言（Overview）

眼下大多数想拿 Claude 做 3D 动画的人，都还卡在扁平的 HTML / Three.js 画面里。这招一个月前确实管用，我自己当时也在发这类作品：

> 嵌入推文 [@finnardley](https://x.com/finnardley/status/2120993184561995884)（2026-11-12）：「刚用纯 HTML 代码让 Claude 生成了一整段动画视频——单文件 HTML 里用 JavaScript 在 Canvas 上逐帧手绘机器人、铁锈和每一颗铆钉，零外部素材；在无头浏览器里自己把帧渲染出来，自己盯着看、哪儿显得廉价就当场改掉；最后导出所有帧，用 ffmpeg 拼成完整视频。」

问题在于，现在满大街 500 个账号都在刷一模一样的扁平风，早就看腻了。要是转头去用 AI 视频生成工具（AI video generators），一旦开始批量自动化、反复重抽镜头（remaking shots）来挑能用的画面，账单很快就会炸掉——更别提画面里的文字动不动就扭曲变形，镜头也始终给不出干净利落的运镜爆发感（camera movement bursts）。

过去两周，我实打实烧了 2000 多美元的额度，攒出了一套能直接操控 Blender 的 Claude skill，外加 50 套提示词模板。有了这套东西，你就能直接在本地做出真正的 3D 动画，拿去发 Shorts、TikTok、知识解说、产品宣传片，或者完整的 YouTube 长视频都没问题。先看看眼下信息流里最能打的几种 3D 风格：

![Figure 1](../figures/fig-01.jpg)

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
