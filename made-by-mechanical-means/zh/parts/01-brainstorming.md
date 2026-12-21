<!-- part: 01-brainstorming | sections: 1 -->

# 1 头脑风暴，找个新方向（Brainstorming a new direction）

开头跟我带设计团队时一样：先把一大堆灵感往桌上一倒。里头有 90 年代的锐舞（rave）海报、我喜欢的电影、打动过我的广告、我总忍不住翻回去看的照片，甚至只是一些我喜欢的概念。

十个线程同时去探这些方向，我几乎没给什么指示。有一个拿出了几版作品集方案，像是给一个特别爱去国家公园露营的人做的；另一个则设想了 80 年代的《攻壳机动队》（*Ghost in the Shell*）要是有网站，会长什么样。结果这两个我都觉得有点用力过猛。我想做的是新东西，而不是把已有的东西再克隆一遍。

每当碰上我喜欢的方向，我就让 Claude 加码往下做，放开了发挥，同一个方向再给我来五个变体。

![Figure 3](../figures/fig-03.jpg)

*Figure 3. Twenty of the 25 brainstorm sites. Top left: the VHS direction that became the room.*

*图 3. 头脑风暴做出的 25 个网站里的 20 个。左上角就是 VHS 录像带方向，后来长成了那个房间。*

多数方向用的是 HTML、Three.js 和其他一些库，替我圆了一部分念想；但没过多久，我就发现自己总在催 Claude 用 Blender。Claude 不会去 Blender 的界面里点来点去，而是写代码，把 Blender 当成一个 Python 模块来用。我一度动过念头，想把网站做成一片温馨的露营地，Claude 二话不说就建好了一个模型。

![Figure 4](../figures/fig-04.jpg)

*Figure 4. Some of Claude's first Blender models for an abandoned idea (a cozy camp fire)*

*图 4. Claude 最早做的一批 Blender 模型，属于一个后来放弃的点子（温馨的营地篝火）*

我喜欢复古科技这个方向（Game Boy、唱片机、Walkman 之类），任务又是想一个有创意的作品集展示方式，Claude 琢磨到最后，提议用 VHS 录像带。

![Figure 5](../figures/fig-05.jpg)

*Figure 5. Claude's prototype for a portfolio where every gallery item is a VHS tape*

*图 5. Claude 做的作品集原型：每件作品都是一盘 VHS 录像带*

我们把 Claude 的点子（VHS 录像带）和我自己对网站的设想揉到了一起。我想要的是一个能互动的房间，就是 90 年代德国电影里会给记者安排的那种。

![Figure 6](../figures/fig-06.jpg)

*Figure 6. The VHS direction's second version*

*图 6. VHS 方向的第二版*

Claude 的第二稿吸收了我对房间布置的要求，加上我鼓励它放手用 Blender 发挥，结果好得*吓人*。最终上线的版本大约迭代了 60 轮，但这个第二稿在我第一次交代需求之后 39 分钟就到手了，一眼就能认出是你今天看到的那个房间。

早在一开始，Claude 就决定代码要做成模块化的，好让各个线程并行去做房间里的不同部件。举个例子，每盘录像带都是一个独立文件，往一块 2D 画布（canvas）上作画。

```js
export default {
  id: "notion",
  title: "Notion",
  years: "2023–2025",
  mount({ canvas, ctx, width, height, audio }) {
    return {
      frame(t, dt) { /* draw one frame */ },
      input(event) { /* play, stop, next, prev, click */ },
      stop() { /* clean up */ },
    };
  },
};
```

每迭代完一步，Claude 就发布一版新的 artifact，也就是一个私密网页，我在电脑和手机上都能看到当前版本。我不停地要它给几个选项，挨个点开看，回几句意见，然后该干嘛干嘛去。在手机上这么干，感觉尤其带劲：我骑着车，路上冒出几个想法，飞快地甩给 Claude，等到下一个咖啡歇脚点，再看成果。
