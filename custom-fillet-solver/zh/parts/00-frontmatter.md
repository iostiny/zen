<!-- part: 00-frontmatter | sections: 0 -->

# 我让 GPT-6.3 Astra 专为单个零件写了一套圆角求解器

**I had GPT-6.3 Astra write a custom fillet solver for one part**

**from the future（@nk）著**

发布于 2026 年 12 月 14 日 · [X 原文](https://x.com/nk/status/2132542324978966948)

![Cover](../figures/cover.jpg)

*Cover. A rendered gearbox housing modeled with a custom B-rep fillet solver written by GPT-6.3 Astra.*

*封面图. 用 GPT-6.3 Astra 定制编写的 B-rep 圆角求解器生成的变速箱壳体模型。*

---

# 引言（Introduction）

![Figure 1](../figures/fig-01.jpg)

*Figure 1. Plasticity Gearbox Lab parameter sweep animation cycling through bolt post counts and geometry configurations.*

*图 1. Plasticity Gearbox Lab 参数扫描演示动图，动态展示变速箱壳体在不同螺栓柱数量与几何配置下的实时重建。*

现实世界里那些工业制造品，到底有多少造型，其实是迁就了「CAD 软件好不好画」才长成那样的？不同的几何表示法，天生就偏向不同的造型。

*[去 Gearbox Lab 亲自上手玩交互版。](https://www.plasticity.xyz/experiments/gearbox.html)*

直到不久之前，要是你的 CAD 软件画不出你想要的形状，改设计方案可比改软件本身便宜得多。

在给这个变速箱建模的过程中，我干脆让 GPT-6.3 Astra 专门就为了这一个零件，从头写了一套定制的圆角求解器（fillet solver）——也就是把模型尖锐棱边倒圆的那段核心代码。

这事听着荒唐透顶，搁一年前更是天方夜谭。**但我觉得，AI 已经从根子上改写了开发几何算法的经济学。**

促成这次实验的，是 nTop 的 [Tristan Antonsen 发的一篇很有意思的帖子](https://www.linkedin.com/posts/tristan-antonsen-12ab291b1_ntop-is-incredible-for-ai-1-geometry-is-activity-7536101157786771456-fLAj)，讲隐式建模（implicit modeling）对 AI 的优势。他在帖子里贴了一组变速箱参数扫描对比，一边是 nTop，另一边是基于开源几何内核 OCCT 搭出来的 [CadQuery](https://cadquery.readthedocs.io/en/stable/intro.html)。

在 nTop 里，描述几何形体的一种常见办法是有向距离场（signed distance field, SDF）：空间里随便抓一个点，这个场会告诉你离表面还有多远，正负号则告诉你这个点是在物体里头还是外头。而绝大多数机械 CAD 软件——包括我们做的 Plasticity——用的都是边界表示法（boundary representation, B-rep），你可以把它想成一块块在棱边处拼在一起的曲面补丁。

我第一反应是：干这种活，SDF 的稳健性（robustness）肯定没法超越。

![Figure 2](../figures/fig-02.jpg)

*Figure 2. Original parameter sweep animation comparing nTop (1/1 exact builds) against CadQuery/OCCT (invalid solid and skipped chamfers).*

*图 2. 原帖中 nTop 与 CadQuery/OCCT 的参数扫描对比动图：左侧 nTop 顺利生成，右侧 CadQuery 报出无效实体并跳过倒角。*

我想搞清楚，哪怕是对变速箱这种相当常规的机械零件，SDF 在稳健性上到底比 B-rep 领先多少。于是我自己做了两版壳体来跑参数扫描：一版用 SDF 建模，另一版用 [Plasticity](https://www.plasticity.xyz/) 底层使用的几何内核 Parasolid。

![Figure 3](../figures/fig-03.jpg)

*Figure 3. The author's own gearbox housing model used to benchmark SDF against Parasolid.*

*图 3. 作者自建的变速箱壳体模型，用于把 SDF 与 Parasolid 拉出来正面过招。*

---

# 目录（Contents）

- [1 SDF 到底有多稳健？](#sec-01)
- [2 传统 B-rep 建模能走到哪一步？](#sec-02)
- [3 专为单个零件写一套圆角求解器](#sec-03)
- [4 这套算法的泛化能力如何？](#sec-04)
- [5 CAD 软件要不要推倒重写？](#sec-05)
- [6 为 Agent 设计的 CAD 会长什么样？](#sec-06)
- [7 我们还需要通用算法吗？](#sec-07)
