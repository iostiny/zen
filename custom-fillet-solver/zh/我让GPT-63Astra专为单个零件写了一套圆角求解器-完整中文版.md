# 我让 GPT-6.3 Astra 专为单个零件写了一套圆角求解器

**I had GPT-6.3 Astra write a custom fillet solver for one part**

**from the future（@nk）著**

发布于 2026 年 12 月 14 日 · [X 原文](https://x.com/nk/status/2132542324978966948)

![Cover](figures/cover.jpg)

*Cover. A rendered gearbox housing modeled with a custom B-rep fillet solver written by GPT-6.3 Astra.*

*封面图. 用 GPT-6.3 Astra 定制编写的 B-rep 圆角求解器生成的变速箱壳体模型。*

---

# 引言（Introduction）

![Figure 1](figures/fig-01.jpg)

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

![Figure 2](figures/fig-02.jpg)

*Figure 2. Original parameter sweep animation comparing nTop (1/1 exact builds) against CadQuery/OCCT (invalid solid and skipped chamfers).*

*图 2. 原帖中 nTop 与 CadQuery/OCCT 的参数扫描对比动图：左侧 nTop 顺利生成，右侧 CadQuery 报出无效实体并跳过倒角。*

我想搞清楚，哪怕是对变速箱这种相当常规的机械零件，SDF 在稳健性上到底比 B-rep 领先多少。于是我自己做了两版壳体来跑参数扫描：一版用 SDF 建模，另一版用 [Plasticity](https://www.plasticity.xyz/) 底层使用的几何内核 Parasolid。

![Figure 3](figures/fig-03.jpg)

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

---

# 1 SDF 到底有多稳健？（How robust are SDFs?）

我用 SDF 踩到的第一个坑，是两条加强筋（rib）交叉的地方鼓出来一个包。

![Figure 4](figures/fig-04.jpg)

*Figure 4. SDF comparison before smoothing the union (left) versus with a 2.5 mm blend setting (right), showing a raised bulge where the two ribs intersect.*

*图 4. SDF 平滑并集前后对比：左为未平滑前，右为施加 2.5 mm 过渡后，两条加强筋交叉处顶面明显鼓起一块包。*

我用来把两条筋侧面融在一起的 `smooth min`（平滑最小值函数），顺手把它们顶面重合的地方也堆出了一块多余材料。

![Figure 5](figures/fig-05.jpg)

*Figure 5. Cross-section along A–B at the rib crossing (75 mm above the base, 4× vertical scale): while min(0, 0) = 0, smoothMin(0, 0) ≈ −0.732 mm, raising the surface by +0.732 mm.*

*图 5. 沿加强筋交叉点 A–B 剖面（距底面 75 mm，纵向放大 4 倍）：常规 min(0, 0) = 0，而 smoothMin(0, 0) ≈ −0.732 mm，直接把原本平齐的筋顶凭空垫高了 0.732 mm。*

回头凑近细看 nTop 原来那段动图，我觉得好几处也有类似的鼓包，尤其是螺栓柱（bolt post）和六角螺塞（hex plug）正下方的法兰边（flange）一带。

![Figure 6](figures/fig-06.jpg)

*Figure 6. Magnified frames 136/160 and 147/160 from the original nTop GIF, with arrows highlighting edge distortion under the bolt post and hex plug.*

*图 6. 放大检视原版 nTop 动图第 136 帧与第 147 帧：箭头所指的螺栓柱与六角螺塞下方边缘均出现明显形变。*

我看不到 [nTop 内部的具体实现](https://support.ntop.com/hc/en-us/articles/360041442674-How-to-use-boolean-operations)。但在我自己的 SDF 模型里，把法兰顶面的圆角半径调大，居然连带着把法兰底面都顶变形了。

![Figure 7](figures/fig-07.jpg)

*Figure 7. SDF flange edge at 2.5 mm (left) versus 9 mm (right): enlarging the top fillet visibly warps the bottom face of the flange.*

*图 7. SDF 模型法兰边 2.5 mm（左）与 9 mm（右）对比：把上面圆角调大，底面竟然跟着鼓包变形。*

我还试了 Blake Courter 和他团队正在开发的 [Omega](https://www.blakecourter.com/2026/02/07/geometry-as-code.html)。我拿 Omega 自带的三个圆角方体，单把加强筋交叉口重搭了一遍。2.5 mm 时效果确实漂亮；可调到 9 mm，在原本应该顺滑流淌融为一体的拐角处冒出了一块小竖面，两根筋交叉的顶面上也鼓出了一丁点小包。

![Figure 8](figures/fig-08.jpg)

*Figure 8. Rib intersection rebuilt in Omega at 2.5 mm (left) versus 9 mm (right), with arrows pointing to an unexpected vertical face and a subtle top bump.*

*图 8. 在 Omega 中重建的加强筋交叉处对比：2.5 mm（左）表现干净；到 9 mm（右）时，箭头所指处冒出多余的竖面和顶面微凸。*

Omega 用牛顿法（Newton's method）来定位滚球位置。在另一组测试里加大迭代次数确实压下去了一个鼓包，但对上面这块竖面几乎毫无改观。**我拿 SDF 折腾下来，冒出来的这类瑕疵和怪脾气简直层出不穷。**

这些瑕疵在程序眼里全都不算「失败」。可反过来，当 Parasolid 告诉我它成功造出了指定半径的滚球圆角（rolling-ball fillet）时，我是真能验证几何体实打实满足这条性质的。

---

# 2 传统 B-rep 建模能走到哪一步？（How far can we get with traditional B-rep modeling?）

果然如我所料，在我这版壳体上，Parasolid 的成功率比 nTop 演示里的 CadQuery/OCCT 高出一大截。

不过 Parasolid 模型的稳健性很挑倒圆角的先后顺序。在 544 种参数配置的扫描里，有 83 种必须先倒外凸圆角（convex rounds）才能建出来，另有 11 种则必须先倒内凹圆角（concave fillets）才行。

于是我让 Agent 写了个脚本：先按一种顺序试，崩了就推倒重来换另一种顺序。这在代码里不过举手之劳，可放进传统的特征树（feature tree）里，想表达出来可费劲多了。

![Figure 9](figures/fig-09.jpg)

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

![Figure 10](figures/fig-10.jpg)

*Figure 10. Increasing fillet radius from 2 mm (left) to 6 mm (right) causes blends on non-adjacent edges to collide, creating complex pairwise (yellow) and three-way (red) intersection regions.*

*图 10. 半径从 2 mm（左）放大到 6 mm（右）：原本不相邻的棱边圆角撞在一起，冒出复杂的两两相交区（黄）与三方交汇区（红）。*

正是这种多到数不清的边界特例，让我觉得像 OCCT 这样的开源内核想跟 Parasolid 硬碰硬实在太难。

我们最后磨出来的，是一套半通用的求解器。喂给它尖锐棱边和相邻曲面，它就能排布出成链的样条曲面片（spline patches），并解开扎堆相交的过渡面。

举个例子，当两条圆角把它们中间夹着的平面彻底吃干抹净时，我们可以把那一整片直接换成两条圆角之间的顺滑过渡。

![Figure 11](figures/fig-11.jpg)

*Figure 11. At 2.9 mm (left) a blue flat face remains between two bosses; at 12 mm (right) the custom solver replaces the consumed face with one continuous bridge between the blends.*

*图 11. 2.9 mm（左）时两凸台之间还留着蓝色平面；放大到 12 mm（右）平面被吃光，定制求解器直接用一块顺滑过渡面把两边圆角连成一体。*

内凹圆角还可以一路顺着漫过相邻的外凸圆角。这叫平滑溢出（smooth overflow），在我看来，这是传统 B-rep 过渡最逼近 SDF 观感的状态。

![Figure 12](figures/fig-12.jpg)

*Figure 12. Smooth overflow: at 2.9 mm (left) the concave fillet stops cleanly before the flange rim; at 12 mm (right) it flows seamlessly across the adjacent convex edge.*

*图 12. 平滑溢出示意：2.9 mm（左）时内凹圆角规矩停在法兰边缘前；到 12 mm（右）时它顺滑漫过外凸棱边，浑然一体。*

我挑了壳体的其中一组配置，把圆角尺寸从 2.9 mm 一路按 0.1 mm 步进拉到 12 mm。

两种顺序都试遍，我的 Parasolid 脚本只在 **4/92** 个尺寸上造出了要求的标准圆弧圆角。

而我们的求解器在 **92/92** 个尺寸上全都交出了合法的过渡实体。它把用户给的尺寸当成一个目标值，每一回都会灵活调整过渡面与相邻曲面的交界线，不死保「必须严丝合缝是指定半径的圆弧」。**我们在这儿解的本来就是另一道题，更贴近当初用 SDF 解的那道题。** 我们要的是看着顺眼、原则上也造得出来的过渡面，但不硬卡「非得能用一把指定半径的球头铣刀一刀铣出来」。

![Figure 13](figures/fig-13.jpg)

*Figure 13. Side-by-side comparison at the rib junction: Parasolid at 3.2 mm radius (left), the custom solver at 12 mm setting (middle), and Zebra curvature stripe analysis (right).*

*图 13. 加强筋交叉口三图并排对比：左为 Parasolid 3.2 mm 半径，中为自研求解器 12 mm 设定，右为 12 mm 下的斑马纹（Zebra）曲率流向检视。*

说来让人意外，我写这套求解器花掉的精力里，有老大一块其实是在盯着明明几何上完全合法的结果，冲着 Agent 摇头说：「这形状我不喜欢。」

![Figure 14](figures/fig-14.jpg)

*Figure 14. Close-up of the custom solver's blend shape at 6 mm (left) and 12 mm (right), refined iteratively for visual flow.*

*图 14. 定制求解器在 6 mm（左）与 12 mm（右）下的过渡细节特写，经多轮审美微调打磨出流畅高光。*

---

# 4 这套算法的泛化能力如何？（How generalizable is the algorithm?）

我一拿这套算法去试别的零件，马上就露馅了——泛化能力并不行。我们从 [NIST 的 CAD 测试集](https://www.nist.gov/ctl/smart-connected-systems-division/smart-connected-manufacturing-systems-group/mbe-pmi-0)里挑了 8 个模型、各跑 9 种尺寸来重建圆角，结果只啃下了 **18/72** 个用例。

不过转念一想，这求解器本来是照着一个变速箱量身定制的，能跑通不是零就已经挺有苗头了。于是我拉了几个 Agent 并行干了几个小时，拿 NIST 模型、其他公开模型库里的零件，以及它们自己专门编出来「专挑毛病」的合成测试用例反复磨。我给它们下了死命令：必须提炼通用的几何规则，不准照着测试集硬凑补丁。

再回到同一套 NIST 测试集上，我们的求解器现在有 **63/72** 个用例通过了几何与连续性检验。拿来对比，我的 Parasolid 脚本跑出的合法实体是 **60/72**。同样地，只要能让过渡面看着更有说服力，我很乐意放手让求解器自己微调圆角宽度。

等我把时间额度、token 预算和理智全烧光的时候，我们攒出了大约 8,500 行 C++ 代码，跑了成千上万个测试——其中大半是对一小批核心零件的参数变体。

这代码量真不小，我估摸着真要做到全面通用，后面还得再添几万行。回头看看 SDF 那边，几乎一行代码就能把加强筋全融平滑。怪不得那么多人死磕着想把 SDF 做成。

![Figure 15](figures/fig-15.jpg)

*Figure 15. A gallery of 18 test cases across NIST and synthetic CAD models solved by the custom fillet solver (green surfaces indicate generated blends).*

*图 15. 定制求解器在 NIST 与合成测试集上跑通的 18 组零件展示（绿色区域为自动生成的过渡圆角面）。*

另一组测试则把 Parasolid 的底蕴照得明明白白：我们在 41 个模型上各挑两条相邻棱边，要求一条圆角尺寸是另一条的两倍；所有相邻面都是平面，但夹角各不相同。横跨 369 组配置，我们的求解器产出合法实体的比例是 88%，而 Parasolid 高达 99%。换一套更多样化的测试集，Parasolid 的优势八成还会拉得更大。不过话说回来，我还是忍不住好奇：要是把这种实验连着跑上几个星期，究竟能推进到哪一步？

---

# 5 CAD 软件要不要推倒重写？（Does CAD software need to be rewritten from the ground up?）

我埋头做 CAD 软件这么多年，至今还在消化这次实验背后的冲击波。

从前我最享受的事，就是给现成软件做一点一滴的渐进打磨。现在却总泛起一阵失落感，因为绝大多数编程活计，模型干得已经比我好了。

我觉得你现在要是干程序员这行，**心里盘算要造的东西，野心必须得猛地往上提一大截。** 自己写个几何内核、操作系统、编程语言，什么都行。兴许只有这么玩，未来几年才还剩点乐子。

---

# 6 为 Agent 设计的 CAD 会长什么样？（What would CAD look like if we designed it for agents?）

像 Plasticity 这样靠鼠标点点拖拖的交互式 CAD，为了保证用户拖鼠标时画面丝滑跟手，工程师得做一大堆妥协：增量计算、时不时放宽公差，每走一步只做局部的实体合法性校验。

可换到由 Agent 驱动的 CAD（agentic CAD），延迟的大头往往变成 Agent 自己琢磨问题、探索参数空间花掉的时间。

这么一来，工程取舍就能彻底翻个个儿。你可以并行建出几百个模型，把计算公差收得极严，放手让 Agent 去试那些人类压根没耐心折腾的绕路方案；你甚至可以直接构造拓扑——就像我们这套求解器干的那样——不必非得顺着人类直觉，拿拉伸（extrusions）和布尔运算（booleans）一步步搭积木；还能顺带跑严密得多的缺陷检查。

还记得前面那个正反两种顺序都试一遍的脚本吗？代码可比特征树灵活太多了，而且模型写起代码来简直炉火纯青。我怀疑如今拿特征树和二维约束干的大半活计，以后都会落到代码里表达。

一个零件的几何形态越是由工程约束、配合零件或者我早已拍板的设计决策锁死，能甩手交给 AI 干的建模活就越多。我完全可以想象：设计师只勾出产品的几条特征棱线（character lines），中间大片曲面造型（surfacing）全交给 Agent 去算出来。

---

# 7 我们还需要通用算法吗？（Do we even need general-purpose algorithms anymore?）

我天天收到 Plasticity 用户提来的功能需求，很多其实合情合理。可架不住受益的人太少，我算不过账，没法投入时间去实现。而这一回，我居然专门就为了「一个用户」，让人写了一整套圆角求解器。而且我这次在过渡面形状上拍的许多板，搁平时都是我替全体 Plasticity 用户「一锤定音」做出来的统一决定。

搁一年前，为单个零件手写一套定制圆角求解器简直是白日做梦；今天呢，顶多算有点不划算罢了。

但转念想想，一款消费品在量产之前，团队光打磨外观曲面就要耗上几个月甚至几年——真为了某一款产品专门开发几套定制几何算法，在我看来已经相当靠谱了。

短短几个小时，Agent 就把我们的求解器在 NIST 测试集上的成绩从 18/72 推到了 63/72。整体上确实还远不及 Parasolid，但那才只是几个小时。我觉得拿今天市面上已有的 AI 模型，用不了多久，就会有人攒出一个比商业内核更稳健的通用开源圆角求解器。

半年前我还会斩钉截铁地说，AI 生成的每一行代码进生产前都必须逐行评审。现在我没那么笃定了。对于边界清晰、接口明确、配齐海量测试套件的独立模块（何况模型自己也极擅长写测试），就算落在软件的关键部位，我们也得认真考虑直接交付大片「黑盒代码」——毕竟第三方库我们几十年来一直就是这么用的。

我真不知道，那些由成群博士耗时几十年打磨出来的庞大商业 CAD 软件，以后该往哪儿摆——这里面也算上我自己的软件。

我见过的大多数「文字生成 CAD」或「STEP 转特征树」演示，至今还理所当然地假设：你将来要用到的一切 CAD 底层命令，早就有人替你写好了。

可我给这一个零件建模的工夫，已经从「让 Agent 换个倒角顺序试试」，一路走到了「让 Agent 自己把倒角命令写出来」。

我想，我们以后会设计出前所未见的新形态——既是因为手头的工具在变，更是因为我们如今自己就能改写工具。
