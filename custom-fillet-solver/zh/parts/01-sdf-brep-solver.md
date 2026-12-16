<!-- part: 01-sdf-brep-solver | sections: 1-4 -->

# 1 SDF 到底有多稳健？（How robust are SDFs?）

我用 SDF 踩到的第一个坑，是两条加强筋（rib）交叉的地方鼓出来一个包。

![Figure 4](../figures/fig-04.jpg)

*Figure 4. SDF comparison before smoothing the union (left) versus with a 2.5 mm blend setting (right), showing a raised bulge where the two ribs intersect.*

*图 4. SDF 平滑并集前后对比：左为未平滑前，右为施加 2.5 mm 过渡后，两条加强筋交叉处顶面明显鼓起一块包。*

我用来把两条筋侧面融在一起的 `smooth min`（平滑最小值函数），顺手把它们顶面重合的地方也堆出了一块多余材料。

![Figure 5](../figures/fig-05.jpg)

*Figure 5. Cross-section along A–B at the rib crossing (75 mm above the base, 4× vertical scale): while min(0, 0) = 0, smoothMin(0, 0) ≈ −0.732 mm, raising the surface by +0.732 mm.*

*图 5. 沿加强筋交叉点 A–B 剖面（距底面 75 mm，纵向放大 4 倍）：常规 min(0, 0) = 0，而 smoothMin(0, 0) ≈ −0.732 mm，直接把原本平齐的筋顶凭空垫高了 0.732 mm。*

回头凑近细看 nTop 原来那段动图，我觉得好几处也有类似的鼓包，尤其是螺栓柱（bolt post）和六角螺塞（hex plug）正下方的法兰边（flange）一带。

![Figure 6](../figures/fig-06.jpg)

*Figure 6. Magnified frames 136/160 and 147/160 from the original nTop GIF, with arrows highlighting edge distortion under the bolt post and hex plug.*

*图 6. 放大检视原版 nTop 动图第 136 帧与第 147 帧：箭头所指的螺栓柱与六角螺塞下方边缘均出现明显形变。*

我看不到 [nTop 内部的具体实现](https://support.ntop.com/hc/en-us/articles/360041442674-How-to-use-boolean-operations)。但在我自己的 SDF 模型里，把法兰顶面的圆角半径调大，居然连带着把法兰底面都顶变形了。

![Figure 7](../figures/fig-07.jpg)

*Figure 7. SDF flange edge at 2.5 mm (left) versus 9 mm (right): enlarging the top fillet visibly warps the bottom face of the flange.*

*图 7. SDF 模型法兰边 2.5 mm（左）与 9 mm（右）对比：把上面圆角调大，底面竟然跟着鼓包变形。*

我还试了 Blake Courter 和他团队正在开发的 [Omega](https://www.blakecourter.com/2026/02/07/geometry-as-code.html)。我拿 Omega 自带的三个圆角方体，单把加强筋交叉口重搭了一遍。2.5 mm 时效果确实漂亮；可调到 9 mm，在原本应该顺滑流淌融为一体的拐角处冒出了一块小竖面，两根筋交叉的顶面上也鼓出了一丁点小包。

![Figure 8](../figures/fig-08.jpg)

*Figure 8. Rib intersection rebuilt in Omega at 2.5 mm (left) versus 9 mm (right), with arrows pointing to an unexpected vertical face and a subtle top bump.*

*图 8. 在 Omega 中重建的加强筋交叉处对比：2.5 mm（左）表现干净；到 9 mm（右）时，箭头所指处冒出多余的竖面和顶面微凸。*

Omega 用牛顿法（Newton's method）来定位滚球位置。在另一组测试里加大迭代次数确实压下去了一个鼓包，但对上面这块竖面几乎毫无改观。**我拿 SDF 折腾下来，冒出来的这类瑕疵和怪脾气简直层出不穷。**

这些瑕疵在程序眼里全都不算「失败」。可反过来，当 Parasolid 告诉我它成功造出了指定半径的滚球圆角（rolling-ball fillet）时，我是真能验证几何体实打实满足这条性质的。

---

# 2 传统 B-rep 建模能走到哪一步？（How far can we get with traditional B-rep modeling?）

果然如我所料，在我这版壳体上，Parasolid 的成功率比 nTop 演示里的 CadQuery/OCCT 高出一大截。

不过 Parasolid 模型的稳健性很挑倒圆角的先后顺序。在 544 种参数配置的扫描里，有 83 种必须先倒外凸圆角（convex rounds）才能建出来，另有 11 种则必须先倒内凹圆角（concave fillets）才行。

于是我让 Agent 写了个脚本：先按一种顺序试，崩了就推倒重来换另一种顺序。这在代码里不过举手之劳，可放进传统的特征树（feature tree）里，想表达出来可费劲多了。

![Figure 9](../figures/fig-09.jpg)

*Figure 9. Parasolid fillet order comparison: applying convex rounds first (left) versus cast concave fillets first (right) produces markedly different corner topologies.*

*图 9. Parasolid 倒角顺序对比：先倒外凸圆角（左）与先倒铸造内圆角（右），拐角处的曲面拓扑截然不同。*

还有 158 种配置，两种顺序全军覆没。我其实也不确定这 158 种里，到底有多少种在几何上真塞得下我指定半径的滚球圆角。**说不定，求解器报错罢工反而是对的。**

我不是制造工艺专家，但要是这零件得用球头立铣刀（ball end mill）铣出来，一把固定半径的刀具能加工出的过渡形态本来就有硬限制。一味放松约束、放任 SDF 随心所欲地揉面团，未必总是好事。

话虽如此，我做 Plasticity 最在意的还是工业设计、交通工具设计和艺术创作。我完全不介意放弃「必须是标准滚球圆角」的死规矩——说实话，我一般还更喜欢带 G2 曲率连续（G2 curvature continuity）的过渡面。

但就算严丝合缝过了 G2 公差，过渡面照样可能长得难看。真正要紧的是过渡面实打实的造型质感。我尤其着迷 SDF 过渡那种行云流水般的流畅感——前提是得把那些莫名其妙的鼓包干掉。

---

# 3 专为单个零件写一套圆角求解器（Writing a fillet solver for one part）

我想在 B-rep 里做出有点像 SDF 过渡、又不完全一样的味道——说到底，我就是想要一个顺眼的形状。

我冒出来的第一个念头是：先对 SDF 采样，给过渡区域拟合出样条曲面（spline surfaces），再缝回没倒角的 B-rep 里。结果吐出来一堆纠缠成一团的细长碎面（sliver surfaces），外加动辄几百段跨距的样条，乱得没法看。

于是我索性让 [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) 从零写了一套圆角求解器，同时借用 Parasolid 干底层 B-rep 脏活：把面片拼装成封闭实体，再校验几何合法性。

在几何内核里，圆角求解器历来是最棘手、最复杂的硬骨头之一。

哪怕你能沿着模型每一条单独的棱边都生成一条完美过渡面，到了顶点处还是得头疼怎么把这些曲面严丝合缝地编织到一起。而且半径一调大，连压根不共享顶点的两条棱边上的圆角都会撞车打架。

![Figure 10](../figures/fig-10.jpg)

*Figure 10. Increasing fillet radius from 2 mm (left) to 6 mm (right) causes blends on non-adjacent edges to collide, creating complex pairwise (yellow) and three-way (red) intersection regions.*

*图 10. 半径从 2 mm（左）放大到 6 mm（右）：原本不相邻的棱边圆角撞在一起，冒出复杂的两两相交区（黄）与三方交汇区（红）。*

正是这种多到数不清的边界特例，让我觉得像 OCCT 这样的开源内核想跟 Parasolid 硬碰硬实在太难。

我们最后磨出来的，是一套半通用的求解器。喂给它尖锐棱边和相邻曲面，它就能排布出成链的样条曲面片（spline patches），并解开扎堆相交的过渡面。

举个例子，当两条圆角把它们中间夹着的平面彻底吃干抹净时，我们可以把那一整片直接换成两条圆角之间的顺滑过渡。

![Figure 11](../figures/fig-11.jpg)

*Figure 11. At 2.9 mm (left) a blue flat face remains between two bosses; at 12 mm (right) the custom solver replaces the consumed face with one continuous bridge between the blends.*

*图 11. 2.9 mm（左）时两凸台之间还留着蓝色平面；放大到 12 mm（右）平面被吃光，定制求解器直接用一块顺滑过渡面把两边圆角连成一体。*

内凹圆角还可以一路顺着漫过相邻的外凸圆角。这叫平滑溢出（smooth overflow），在我看来，这是传统 B-rep 过渡最逼近 SDF 观感的状态。

![Figure 12](../figures/fig-12.jpg)

*Figure 12. Smooth overflow: at 2.9 mm (left) the concave fillet stops cleanly before the flange rim; at 12 mm (right) it flows seamlessly across the adjacent convex edge.*

*图 12. 平滑溢出示意：2.9 mm（左）时内凹圆角规矩停在法兰边缘前；到 12 mm（右）时它顺滑漫过外凸棱边，浑然一体。*

我挑了壳体的其中一组配置，把圆角尺寸从 2.9 mm 一路按 0.1 mm 步进拉到 12 mm。

两种顺序都试遍，我的 Parasolid 脚本只在 **4/92** 个尺寸上造出了要求的标准圆弧圆角。

而我们的求解器在 **92/92** 个尺寸上全都交出了合法的过渡实体。它把用户给的尺寸当成一个目标值，每一回都会灵活调整过渡面与相邻曲面的交界线，不死保「必须严丝合缝是指定半径的圆弧」。**我们在这儿解的本来就是另一道题，更贴近当初用 SDF 解的那道题。** 我们要的是看着顺眼、原则上也造得出来的过渡面，但不硬卡「非得能用一把指定半径的球头铣刀一刀铣出来」。

![Figure 13](../figures/fig-13.jpg)

*Figure 13. Side-by-side comparison at the rib junction: Parasolid at 3.2 mm radius (left), the custom solver at 12 mm setting (middle), and Zebra curvature stripe analysis (right).*

*图 13. 加强筋交叉口三图并排对比：左为 Parasolid 3.2 mm 半径，中为自研求解器 12 mm 设定，右为 12 mm 下的斑马纹（Zebra）曲率流向检视。*

说来让人意外，我写这套求解器花掉的精力里，有老大一块其实是在盯着明明几何上完全合法的结果，冲着 Agent 摇头说：「这形状我不喜欢。」

![Figure 14](../figures/fig-14.jpg)

*Figure 14. Close-up of the custom solver's blend shape at 6 mm (left) and 12 mm (right), refined iteratively for visual flow.*

*图 14. 定制求解器在 6 mm（左）与 12 mm（右）下的过渡细节特写，经多轮审美微调打磨出流畅高光。*

---

# 4 这套算法的泛化能力如何？（How generalizable is the algorithm?）

我一拿这套算法去试别的零件，马上就露馅了——泛化能力并不行。我们从 [NIST 的 CAD 测试集](https://www.nist.gov/ctl/smart-connected-systems-division/smart-connected-manufacturing-systems-group/mbe-pmi-0)里挑了 8 个模型、各跑 9 种尺寸来重建圆角，结果只啃下了 **18/72** 个用例。

不过转念一想，这求解器本来是照着一个变速箱量身定制的，能跑通不是零就已经挺有苗头了。于是我拉了几个 Agent 并行干了几个小时，拿 NIST 模型、其他公开模型库里的零件，以及它们自己专门编出来「专挑毛病」的合成测试用例反复磨。我给它们下了死命令：必须提炼通用的几何规则，不准照着测试集硬凑补丁。

再回到同一套 NIST 测试集上，我们的求解器现在有 **63/72** 个用例通过了几何与连续性检验。拿来对比，我的 Parasolid 脚本跑出的合法实体是 **60/72**。同样地，只要能让过渡面看着更有说服力，我很乐意放手让求解器自己微调圆角宽度。

等我把时间额度、token 预算和理智全烧光的时候，我们攒出了大约 8,500 行 C++ 代码，跑了成千上万个测试——其中大半是对一小批核心零件的参数变体。

这代码量真不小，我估摸着真要做到全面通用，后面还得再添几万行。回头看看 SDF 那边，几乎一行代码就能把加强筋全融平滑。怪不得那么多人死磕着想把 SDF 做成。

![Figure 15](../figures/fig-15.jpg)

*Figure 15. A gallery of 18 test cases across NIST and synthetic CAD models solved by the custom fillet solver (green surfaces indicate generated blends).*

*图 15. 定制求解器在 NIST 与合成测试集上跑通的 18 组零件展示（绿色区域为自动生成的过渡圆角面）。*

另一组测试则把 Parasolid 的底蕴照得明明白白：我们在 41 个模型上各挑两条相邻棱边，要求一条圆角尺寸是另一条的两倍；所有相邻面都是平面，但夹角各不相同。横跨 369 组配置，我们的求解器产出合法实体的比例是 88%，而 Parasolid 高达 99%。换一套更多样化的测试集，Parasolid 的优势八成还会拉得更大。不过话说回来，我还是忍不住好奇：要是把这种实验连着跑上几个星期，究竟能推进到哪一步？
