<!-- part: 03-penguin-and-music | sections: 3-4 -->

# 3 造一只虚无主义企鹅（Creating the nihilistic penguin）

接下来说说整个项目里我最喜欢的部分：恶搞那只“[虚无主义企鹅](https://www.youtube.com/watch?v=O_XehlRTz_U)”（nihilistic penguin）。它出自 Werner Herzog 的纪录片《在世界尽头相遇》（*Encounters at the End of the World*）：一只企鹅离开族群，独自朝内陆的群山走去。

我和 Claude 从简单的做起，先弄了一段充满童趣、完全用 SVG 画的动画。有了它，我们才好讨论我到底想要哪种恶搞。

![Figure 12](../figures/fig-12.jpg)

*Figure 12. The first version, drawn in code.*

*图 12. 第一版，用代码画的。*

等我想要什么基本聊清楚了，我就让 Claude 做一版 CGI，先尽量贴着原片还原，好让我们之后再往里加我的改动。据说，Claude 的做法跟专业视觉特效师（VFX artist）是一个路数：

- 把整段戏拆成八个镜头，剪切点就卡在原片的镜头分界上。
- 逐帧跟踪摄影机，尽力对上手持镜头的每一次摇移、变焦和晃动。
- 用代码在 Blender 里搭出了整个世界（惊不惊喜），走的还是“用 Python 操控 Blender”那条路。你看到的一切都在内：雪、山、碎石、企鹅。

它一共渲染了 2,787 帧 640×480 的画面，帧率 23.976 fps，最后得到一段 116 秒的视频。

![Figure 13](../figures/fig-13.jpg)

*Figure 13. Claude's comparisons of original (left) and the CGI reproduction (right)*

*图 13. Claude 做的逐镜头对比：原片（左）和 CGI 复刻（右）*

好的恶搞，妙就妙在跟原作几乎一模一样，只动几个小地方：冰面上摆一张放着电脑的桌子；孤独企鹅的去路上横着一排公司旗帜（我待过的每家公司各一面）；再来个傻乎乎的梗，调侃我那个差不多一年才更新一篇的博客。

![Figure 14](../figures/fig-14.jpg)

*Figure 14. Oh look, the penguin is turning into an engineer*

*图 14. 哎哟快看，这只企鹅要变成工程师了*

Claude 的声音设计总体上非常出色，不过旁白一开始用的是几个免费开源模型。能用，但质量差了点意思，所以我注册了一个 ElevenLabs Starter 账号，直接把 API key 给了 Claude。

---

# 4 合成音乐（Synthesizing music）

哦对了，我有没有说过，网站上的三段配乐也是 Claude 从零作曲、合成出来的？它用的（又一次，惊不惊喜！）是 Python：先写乐谱，再写一个合成器引擎。做音乐我*一窍不通*。我问 Claude 是怎么做的，它说：“Deep Field 是升 C 小调上的六个和弦，每个四小节（C#m(add9)、Amaj7(#11)、F#m9、F#m(add9)/G#、C#m(add9)、B），底下垫着一条 34.6 Hz 的 C# 持续低音（drone）。Late Shift 是 32 小节的 AABA 曲式。”这些话什么意思，我*完全不懂*，但这不妨碍我用 Rick Rubin 的路子给 Claude 提意见：“这个我喜欢”，或者“不对，再……别那么兴奋”。
