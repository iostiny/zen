# 你的野心，才是 Agent 真正的瓶颈

**Your Ambition is your Agent's Bottleneck.**

**Addy Osmani（@addyosmani）著**

发布于 2026-12-02 · 原文链接：[x.com/addyosmani/article/2128026328871952420](https://x.com/addyosmani/article/2128026328871952420)

![Cover](figures/cover.jpg)

*Cover. Your Ambition is your Agent's Bottleneck — 2x, 5x, 10x, 100x: Every zero is a new bottleneck.*

*封面图。你的野心，才是 Agent 真正的瓶颈——2x、5x、10x、100x：每多加一个零，就是一个新瓶颈。*

---

# 引言（Overview）

**以今天大模型的能力来看，把你的目标放大 10 倍甚至 100 倍，落地难度可能远比你想象的低。**真正拖后腿的，往往是你自己。因为你不仅要打破自己对能力边界的惯性判断，还得打破模型对自身能力的保守预估（estimate）。一旦跨过这道心理门槛，你会发现真正卡住你的，很少是“它干不干得了活”，而是你有没有能力**验证结果（verify）、拍板决策（make decisions），以及果断砍掉不该留的东西（kill it）**。这篇文章，主要就聊这三件事。

---

# 目录（Contents）

- [1 蒸汽机与电动机（The engine and the motor）](#1-蒸汽机与电动机the-engine-and-the-motor)
- [2 真正卡住上限的，通常是你自己（You're usually the limiting factor）](#2-真正卡住上限的通常是你自己youre-usually-the-limiting-factor)
- [3 垃圾产出同样会指数级膨胀（Slop also scales）](#3-垃圾产出同样会指数级膨胀slop-also-scales)
- [4 进阶阶梯：2x、5x、10x、100x（The ladder: 2x, 5x, 10x, 100x）](#4-进阶阶梯2x5x10x100xthe-ladder-2x-5x-10x-100x)
- [5 为什么不能明天就交？（Why not tomorrow?）](#5-为什么不能明天就交why-not-tomorrow)
- [6 产品野心一：把早就达成共识的需求池彻底清空（Product ambition 1: Clear out your agreed-upon backlog）](#6-产品野心一把早就达成共识的需求池彻底清空product-ambition-1-clear-out-your-agreed-upon-backlog)
- [7 产品野心二：宁可做 20 次实验，也别开 1 次扯皮会（Product ambition 2: Experiment 20 times, don't argue once）](#7-产品野心二宁可做-20-次实验也别开-1-次扯皮会product-ambition-2-experiment-20-times-dont-argue-once)
- [8 产品野心三：把“不知道行不行”的东西直接做出来探路（Product ambition 3: Build what you don't know）](#8-产品野心三把不知道行不行的东西直接做出来探路product-ambition-3-build-what-you-dont-know)
- [9 产品野心四：孵化下一代产品，甚至下一条业务线（Product ambition 4: The next product, the next business）](#9-产品野心四孵化下一代产品甚至下一条业务线product-ambition-4-the-next-product-the-next-business)
- [10 在 10x 和 100x 的关口，真正卡死你的是什么（What actually stops you at 10x and 100x）](#10-在-10x-和-100x-的关口真正卡死你的是什么what-actually-stops-you-at-10x-and-100x)
- [11 一步步挣出每一个“零”（Earning each zero）](#11-一步步挣出每一个零earning-each-zero)
- [12 维护一份“目前还做不到”清单（Keep an impossible list）](#12-维护一份目前还做不到清单keep-an-impossible-list)
- [13 把机器挪个位置（Move the machines）](#13-把机器挪个位置move-the-machines)

---

# 1 蒸汽机与电动机（The engine and the motor）

大约从 1900 年起，美国工厂开始把蒸汽机（steam engine）换成电动机（electric motor）。但许多工厂依然沿用老厂房的布局——整栋楼里横七竖八架着传动轴（line shafts）和皮带，厂房盖成多层，只为了让每台机器都能挨近主轴。结果呢？生产率几乎没怎么变化！

直到 20 世纪 20 年代，工厂才开始真正围绕电动机重新设计：每台机器配独立电机，厂房改成单层，产线顺着工艺流程（workflow）排布。经济史学家 Paul David 在 1990 年的论文 *The Dynamo and the Computer* 中，就用这个例子来解释为什么当时计算机已经普及，却迟迟没有体现在生产率统计数据里。

![Figure 1](figures/fig-01.jpg)

*Figure 1. Around 1900: the steam engine came out and a motor went in. The line shaft, belts and floors stayed.*

*图 1. 大约在 1900 年：蒸汽机拆掉了，电动机装了进去，但传动轴、皮带和多层厂房布局原封未动。*

**把新电机装进老厂房，跑出来的还是老结果。**

大家通常从流程（process）角度解读这个故事。Paul David 的解释也有经济学考量：把还能正常运转的厂房推倒重建，在当时未必划算，厂主们并不傻。但对今天的我们来说，这里面更藏着一堂关于**胆识（courage）**的课——如今尝试一套新打法的成本，可比推倒重建一座工厂低太多了。可现实是，“换个更强的动力源”依然显得顺理成章，而“推翻重来设计一套全新做法”依然让人觉得离谱。每周我都能看到团队在用 Agent 时重蹈覆辙：“我们能提速 3 倍，原来要干 90 天，现在 30 天搞定。”方案还是老方案，功能还是那三个，无非做得快了点。他们把原本分给实习生的小活丢给 Agent，再拿它干这些小活的表现，去给 Agent 下定论。

执掌 Alphabet 旗下“登月工厂” X 的 Astro Teller 多年来一直在说：**实现 10 倍提升，往往比提升 10% 更容易。** 提升 10% 是在旧框框里死磕，而 10 倍提升则是直接换一套新框架（framework）。过去这只是少数前沿探索团队的信条，如今它已经是所有产品团队的日常现实。所以这篇文章把话挑明了说：用 Agent 的时候，野心要大到让你自己都觉得“不合常理”。很多时候，现有模型已经足以撑起你那个 10 倍、100 倍的目标，只是你和模型都先入为主地觉得“这不可能”。接下来我们会拆解背后的原因，以及你必须补齐哪些基础设施，才能避免最终只生产出一堆规模化的 AI 垃圾（scaled-up slop）。

如今把产出翻 10 倍并不难，但真正的目标应该是**经过验证的 10 倍有效产出（10x validated production）**。我说的验证（validation），核心就三件事：确认东西做对了、判断值不值得上线、不值得就果断砍掉。[^1]

[^1]: 原文此段末尾因编辑疏漏少了前半句与左括号（原文为 `colleague Felix Rieseberg's essay, How to be more ambitious: A tutorial for humans with models)`），大意为本文受同事 Felix Rieseberg 的文章 [*How to be more ambitious: A tutorial for humans with models*](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/) 启发。

---

# 2 真正卡住上限的，通常是你自己（You're usually the limiting factor）

这种剧本我已经见过几十次了：有人让 Agent 干一个体量小、没风险、边界死板（small, benign and bounded）的活。Agent 干得很漂亮，他很满意，于是又派了一个同样琐碎安全的小任务。半年过去，他给 Agent 下了评价：“这玩意儿只适合干点小活。”——**你的 Agent 之所以“只适合干小活”，纯粹是因为你从头到尾只让它干过小活。**

我们总是在不知不觉中用过于保守的任务，亲手缚住了 Agent 的手脚（hobble）。**你派给 Agent 的任务难度，直接决定了你能探测到的能力天花板（ceiling）。** 如果你永远只让它修边幅、打补丁，就永远发现不了它能扛起核心大功能甚至整个产品的潜力；而你不去试探的能力，在你眼里就等于不存在。

![Figure 2](figures/fig-02.png)

*Figure 2. The job we give an agent is the ceiling for what we can discover about its ability.*

*图 2. 你交给 Agent 的任务层级，就是你能发现它能力上限的天花板：只派小活，它就只显得“适合干小活”；按超级智能的标准交办业务级任务，它的真实边界才会浮现。*

不妨先假装你的 Agent 是一个**超级智能（superintelligence）**。你心里信不信无所谓，直接把那个“假设它是超级智能才会交给它”的重磅任务丢过去跑一跑。只要你先这么假设（不管真信假信），它最终交出来的答卷，多半会让你大吃一惊。

另一个需要警惕的坑，是**模型自己给出的评估（estimates）**。模型是从人类语料里学会“干活是怎么回事”的，所以很多时候它只是在复读人类记忆中“这事得花多久”的刻板印象。同样的思维惯性，也让模型在划定任务范围（scope）时显得过分谦虚。有时这确实算稳健，但更多时候，它只是把语料作者那套谨小慎微的条件反射（reflex）继承了下来。你得推着模型往前走，走得比它自己敢提议的更远。也就是说，你要跨越两层保守预估：**你自己的，和模型的。** 把更大的目标、安全护栏（guardrails）和清晰的完成标准（definition of done）交过去，别像带徒弟一样一步步写死执行脚本（script the steps），而是让一套深思熟虑的校验机制（check）来帮着把关。

---

# 3 垃圾产出同样会指数级膨胀（Slop also scales）

这件事残酷就残酷在它的对称性：凡是能把“做对一件事”的成本打下来的因素，也同样会把“做砸一件事”的成本打下来——甚至打得更低，因为根本没人做验证。无数事实已经证明，如今制造 AI 垃圾产出（slop）的成本，比两年前便宜了一千倍。

**野心（ambition）设定你想去的目标，验证（verification）则让 Agent 知道自己离目标还有多远。**

其实太阳底下没有新鲜事。印刷术发明几十年后，印书变便宜了，但一本正经胡说八道（confident gibberish）的废话也同步变便宜了。人类又花了好几个世纪，才建立起筛选好书的验证基建——编辑制度、可信赖的出版社，再到后来的同行评审（peer-reviewed）科学期刊。核心瓶颈，从“生产（production）”彻底转移到了“验证（validation）”。

![Figure 3](figures/fig-03.jpg)

*Figure 3. Books got cheap within a few decades of the press. Validating them took a couple of centuries more.*

*图 3. 印刷机出现后几十年，印书就变便宜了；但建立起验证好书的体系，人类又多花了几个世纪。*

对产品团队来说，“验证”远不止“单测全绿”这么简单：

![Figure 4](figures/fig-04.png)

*Figure 4. Validation layers for product teams: automated rejection, safe exposure, real signal, and a specification written down first.*

*图 4. 产品团队的四层验证体系：自动拦截（测试、eval 评测集、类型系统、视觉 Diff、性能预算）、安全灰度（预览环境、功能开关、分阶段放量、一键熔断开关）、真实信号（可信的埋点监控与极短的用户反馈闭环），以及动工前先落纸面的 specification（提前对齐“什么才算好”——团队最爱跳过的一环）。*

我听过太多吐槽说“AI 净产垃圾”，但往深了看，这些团队往往连“什么是好”的 specification 都没写清楚。没有任何验收基准可对照，模型可不就只能瞎猜吗？

假设 Agent 替你写了 50 个看起来像模像样的功能，这周五你敢拍着胸脯把其中几个推上生产环境，说一句“这就是我的产品，我为它背书（stand by it）”？肯定不是 50 个。**你真正敢上线的那个数字，才是你的真实研发速度（real velocity）。**

---

# 4 进阶阶梯：2x、5x、10x、100x（The ladder: 2x, 5x, 10x, 100x）

每当有人问我“具体该怎么放大野心”，我都会让他先选一个倍数（multiplier）。不是为了喊生产力口号，而是拿来拷问自己：**如果做成这件事的成本降低到原来的 1/2、1/5、1/10 甚至 1/100，我会怎么干？** 用倍数来思考之所以管用，是因为每一档倍数都会在不同的地方把旧体系撞碎。

![Figure 5](figures/fig-05.jpg)

*Figure 5. The bottleneck at each multiplier.*

*图 5. 每一档倍数对应的真正瓶颈：2x 卡在工具，5x 卡在流程，10x 卡在验证，100x 卡在决策。*

顺着 2x 的老路猛踩油门，你是绝对冲不到 5x 的，你必须换掉某些环节。而那个“非改不可的环节”，恰恰指明了真正的瓶颈所在。

![Figure 6](figures/fig-06.png)

*Figure 6. The 2x, 5x, 10x, 100x ladder: what you're really doing, what has to change, where the bottleneck moves, and the question to ask.*

*图 6. 2x / 5x / 10x / 100x 进阶阶梯对照表：拆解各层级真正在做的事、必须改变的环节、瓶颈转移方向，以及该问自己的核心问题。*

表中的“瓶颈转移（Where the bottleneck moves）”那一列，简直就是未来几年软件行业的演进路线图。其中有两行与 Felix Rieseberg 的框架不谋而合：2x（把老事做快）对应他说的“速度（Speed）”，100x（提出截然不同的问题）则接近他说的“射程（Range）”。

**每多加一个零，就意味着你要去围猎一个全新的瓶颈。所谓野心，本质上就是主动去把下一个瓶颈揪出来的习惯。**

关于上面这张表，有几点值得划重点：

- **我聊过的大多数人其实停留在 2x，却以为自己已经到了 10x。** 这不是贬低——2x 的收益实打实很重要，也是每个人的起点。但危险在于：如果一个团队身处 2x 却误以为自己在 10x，他们就永远不会去补齐 10x 必需的验证基建，最后踩了坑，反倒得出结论说“AI 只会产垃圾”。
- **从“你能验证得住的最高难度”起步。** 阶梯可以跳级，但校验机制绝对不能省。如果一个团队没有协同机制（coordination）就直接上马 20 个实验，会被混乱的协同直接吞没；如果没有自动化验证就硬冲 10x，代码 Review 能把团队彻底拖垮。
- **真正改变战局的是最高两档（10x 和 100x），它们属于产品世界。** 2x 和 5x 不过是多了几双干活更快的手；到了 10x，路线图（plan）本身就变了；到了 100x，整家公司的形态都会变。到这个阶段，它早已不是工程问题，而是产品问题。

---

# 5 为什么不能明天就交？（Why not tomorrow?）

大家一聊“要有野心”，落地时往往只敢给工期打个“体面的折扣”（a "respectable" discount）：“有了 AI，原来 90 天的活，咱们 30 天搞定！”全场频频点头。听起来挺激进，但本质上还是在“人工手敲代码（human-typing）”的框架里挤出 3 倍提速，根本没人敢追问一句：**为什么不能 3 天搞定？**

**工期评估（estimates），其实是对过去的回忆。** 你听过的所有“这事得干多久”，全是基于过去跑了几个迭代（sprints）的历史故事，而那套经验的底层锚点，是“人手敲代码有多快”。当实现成本断崖式下跌时，你的排期直觉并不会自动重算，它只会习惯性地在旧数字上打个折。

你可以拿任意一个工期评估来做个思维实验：**把原定工期除以 30**——3 个月变成 3 天，3 周变成明天。别真去立军令状，而是拿它逼问自己：“要想在【那天】把事做成，必须满足哪些前提？”把所有阻碍一条条写下来，你会发现它们刚好落进三堆里：

![Figure 7](figures/fig-07.png)

*Figure 7. Three piles of constraints when dividing estimates by 30: real constraints, inherited constraints, and verification constraints.*

*图 7. 把工期除以 30 后浮现的三类约束：硬性约束（Real constraints，应趁开发前立刻并行启动）、惯性约束（Inherited constraints，逐条拷问旧规矩）、验证约束（Verification constraints，重兵投入的真正速度天花板）。*

举个再普通不过的例子：为企业客户接入单点登录（SSO）。项目原排期一个季度。除以 30 之后，答案一目了然：写代码根本不是瓶颈——Agent 一天就能把测试身份提供商（IdP）的对接跑通。**硬性约束**是安全评审和对接企业客户的 IT 管理员，这些事你今天就该启动；**惯性约束（assumed/inherited constraint）**是那套“两轮技术方案评审文档”，当年设立它是因为原型没法快速做出来；而**缺失的验证（missing verification）**，则是针对真实 IdP 沙箱的自动化测试。最终整个项目可能需要两周而不是三天，但绝不会是一个季度——而且现在你清清楚楚知道时间花在了哪儿。

帝国大厦（Empire State Building）当年只花了大约 13 个月就拔地而起，钢结构甚至能以每周好几层的速度往上蹿。这靠的不是什么超人般的神技，而是整套工程方案从头到尾就是“为速度而设计”的：建材按精准时间点进场，构件全部预切割好方便快装，各工种衔接严丝合缝，没人干等。**速度是方案本身的属性，而不是靠人硬拼出来的。**

![Figure 8](figures/fig-08.png)

*Figure 8. The Empire State Building took about thirteen months. Materials arrived when they were needed.*

*图 8. 帝国大厦仅用约 13 个月建成：钢材按节点准时到场，每周往上拔高数层——速度源于工程规划本身。*

补充两点提醒。第一，别把“除以 30”当成压给团队的死承诺（commitment），把它当成一次实验。先私下悄悄跑一遍“明天就交付”的版本（under the radar）——就算没成，它至少能把“原来那三周到底耗在什么地方”照得一清二楚，这比绝大多数排期估算靠谱得多。第二，别忘了速度本身的意义所在：如果原来一个月上线的东西现在一天就能发出去，你就赢回了一整个月的真实用户反馈，而不是在会议室里空想（speculating）一个月。

**快本身不是目的。快能让你更早拿到真实证据（evidence），从而更早决定什么该留、什么该砍。**

---

# 6 产品野心一：把早就达成共识的需求池彻底清空（Product ambition 1: Clear out your agreed-upon backlog）

每个产品团队都有一个需求池（backlog）——上面密密麻麻排着早已写清需求、评过工时、全员认可的事项。说白了，**需求池就是一份“你们早就拍板值得做、却一直没空做”的清单**。过去没做是因为人手产能（capacity）不够，但现在，产能已经彻底变了。

别再问“下个迭代咱们挑哪三个做？”了，有野心的问法应该是：**“要想在一个月内把需求池前 50 项全上线，还差什么条件？”** 只要认真一想，拦路虎立马全冒出来：50 个代码 Review 谁来看？含糊其辞的 specification（比如“优化新手引导”）怎么验收？彼此打架的需求怎么协调？用户一下子消化不了 50 个改动怎么办？你看，**这些拦路虎里，没有一条是“写代码”。**

![Figure 9](figures/fig-09.png)

*Figure 9. Sort the backlog by risk and by how easy it is to verify.*

*图 9. 按“风险高低”与“验证难易”重构需求池四象限：低风险且易验证的批量清扫，高风险且难验证的才留给人类时间。*

试着给需求池加两个分类维度：除了优先级，再按**风险（risk）**和**验证难易（verification）**分一分。

![Figure 10](figures/fig-10.png)

*Figure 10. Backlog matrix by risk (low/high) and verifiability (easy/hard), with the matching workflow for each quadrant.*

*图 10. 需求池四象限处理策略：低风险/易验证（细碎体验痛点 papercuts、文案、无障碍等）交由 Agent 批量开发 + 自动化卡口 + 开关上线、不开会；低风险/难验证小范围灰度观察；高风险/易验证由 Agent 实现、人审证据（测试、影子流量 shadow runs、指标）；高风险/难验证（定价、核心 UX 等关乎用户信任的工作）则投入人类全部核心时间。*

需求池里一大半东西都落在左上角。团队动辄拖上好几年不碰，因为每次迭代规划会上都觉得它们太细碎、不值当拿出来排期，很多公司只能靠一年一度的“集中修 Bug 周（fixit week）”来还债。但有了 Agent 和靠谱的验证体系，完全可以把它变成每晚自动跑的日常习惯。重点从来不是为了凑数硬发 50 个需求，而是**让自动化验证替你扛走那 45 个常规活，把你的判断力全部留给真正需要人拿主意的那 5 件事。**

---

# 7 产品野心二：宁可做 20 次实验，也别开 1 次扯皮会（Product ambition 2: Experiment 20 times, don't argue once）

这种场景我们都经历过：开会拍板新版新手引导交互（onboarding UX），桌上有三个方案——设计师画了两版线框图（wireframes），某位高管坚信第三种思路才对。三周开了四场会，最后终于拍板做一个。下个迭代花了一整轮把它做出来，至于另外两个方案会不会其实更好？永远没人知道了。

当做一个方案要耗掉一整个迭代时，先开会讨论很合理；但现在一下午就能做出来，这套流程就说不通了。**当做出来的时间比开会的时间还短（build time < meeting time），就别开会了。**

说出来挺扎心：曾在 Amazon 和 Microsoft 负责个性化业务的 Ronny Kohavi 透露，Amazon 上线测试的改动里，有超过一半根本没撬动预期指标——而且这些都还是经过层层筛选、优先级排在前面的好点子。[Booking.com](https://booking.com/) 把这份对未知的谦卑（humility）融进了产品文化骨子里：据他们的工程师介绍，平台在任何时刻都同时跑着上千个实验。

“可我们不是 Booking.com 啊。”放在过去，这借口挺站得住脚。但现在开发耗时已经不是瓶颈，唯一站得住脚的反驳只剩一条：“我们哪来那么多流量同时跑 20 个 A/B 测试？”说得没错，所以别直接全丢去做 A/B，**改用漏斗式验证（test in a funnel），每一层都用更便宜的手段筛掉一批**：

- **做出 10 个真原型，别画线框图。** 要是真代码、真界面、接真后端交互，跑在沙箱（sandbox）里。
- **团队自己全用一遍，花一天内部试用（dogfood）。** 光这一关你八成就能毙掉一半，而且踩出来的雷，光看线框图根本想象不到。
- **剩下的方案，每个找 5 位真实用户做可用性测试。** Jakob Nielsen 那条“测 5 个用户就能发现绝大多数可用性问题”的经典经验依然有效——而且他真正强调的从来不是“5”这个数字，而是低成本快速迭代。
- **最后胜出的两三个方案，用假门测试（fake-door，先放入口观察真实点击意愿）或小群体灰度（small cohort test）验证**，跟踪早期核心指标。
- **拿最终剩下的那 1 个，用你手头现有的流量，和线上老版本跑正式 A/B 测试。**

![Figure 11](figures/fig-11.png)

*Figure 11. Most ideas get cut at the top, in dogfooding and five-user tests.*

*图 11. 实验筛选漏斗（10 个真原型 → 内部试用留 5 个 → 小群体测试留 2–3 个 → 最终 1 个上 A/B 测试）：绝大多数点子在最上层的内部试用和 5 人测试阶段就被筛掉了。*

绝大多数点子在漏斗最上层——内部试用和 5 人用户测试阶段——就被筛掉了。你不再是一个埋头写 specification 的文档作者，你成了实验漏斗的设计师，负责定门槛（thresholds）、设成功标准（success criteria）。**原型本身就是你的 specification，而实验复盘记录（learning log），就是你的新版 PRD。**

---

# 8 产品野心三：把“不知道行不行”的东西直接做出来探路（Product ambition 3: Build what you don't know）

产品团队手里总会攒着一张“将来也许要做”的备选清单：要不要开放公共 API？要不要出移动端 App？三家竞品都接了 Slack，咱们跟不跟？

这些议题能在规划文档里躺上几个月甚至好几年。过去，“验证有没有需求（cost of discovery）”的成本几乎等同于“重仓押注把它做出来（cost of commitment）”的成本，所以我们只能靠嘴上辩论、靠类比（analogizing）来做决定：“竞品 X 有，那我们也得上。”靠拍脑袋类比，而不是靠数据——因为人家是在为自己的用户押注。可如今，**探索真伪的成本几乎归零**：按你最靠谱的猜测直接做一个可用版本，加上开关（flag），先开放给提过需求的用户，一周后答案自然见分晓。

**做得便宜，意味着弄清楚真相也便宜（cheap to build means cheap to know）。** 当然，这里有一个极硬核的反驳（以及它的反制方案）：**做得便宜，绝不等于维护便宜。** 你每多做一个功能，背后都绑着客服工单、说明文档、边界 Bug（edge cases）、安全攻击面（security exposure），以及界面上又多出一个没人点的按钮。一个产品很少是被“开发成本”压垮的，但被“维护成本”拖死的比比皆是。如果哪个团队觉得“反正开发不要钱，啥都往上堆”，用不了多久，就会堆出一个功能臃肿、逻辑混乱、谁都看不懂的四不像。

**写代码很便宜，但给用户的承诺很贵（Code is cheap. Promises aren't.）。**

所以必须把“为探路学习而做（build for learning）”和“为长期维护而做（build for maintaining）”彻底划清界限，具体做法如下：

- **上线前先把硬指标写死（Put your metrics upfront）：** 比如“上线 30 天后，如果当初提需求的用户里至少有 15% 保持周活，就保留”。写进文档，标好日期，**发版前就定死**。
- **贴上强制下线日（Put a kill date on it）：** “到【某日】如果没明确决定保留，一律自动下线。”**默认结局就是砍掉。** 只要事前留好退路，砍功能同样零负担。
- **控制爆炸半径（Minimize blast radius）：** 做好隔离标记，只放给特定测试人群（cohort），明明白白打上“experimental（实验性功能）”标签，别含糊。
- **把“主动砍项目”当喜事庆祝（Celebrate the kill）：** Astro Teller 的 X 实验室最出名的文化，就是重奖那些尽早亲手毙掉自己点子的人——而不是像大多数公司那样，嘴上鼓励试错，背地里却给失败者冷眼。如果砍掉一个项目会影响晋升和绩效，那以后谁也不会真去做实验。

---

# 9 产品野心四：孵化下一代产品，甚至下一条业务线（Product ambition 4: The next product, the next business）

1985 年，Intel 陷入了绝境。他们赖以起家的核心业务——存储芯片，沦为了毫无利润的红海标品（commodity），眼看就要陷入死亡螺旋。于是 Andy Grove 问了 Gordon Moore 那个后来载入管理学史册的经典问题：“如果董事会把咱俩炒了，请来一位新 CEO，你觉得他会干什么？”Moore 脱口而出：“立刻退出存储业务。”Grove 说：“那咱俩干脆现在走出这扇门，再转回来，自己把这事干了得了。”

Intel 就这样转型成了微处理器巨头。这就是典型的 **100x 级问题**：如果今天有一支全新团队闯进你的赛道，他们会做什么？不是在现有产品上再加个小功能，而是**如果今天从零起盘，一个全新的产品该长什么样？**

![Figure 12](figures/fig-12.png)

*Figure 12. Walk out, come back in, and ask what a new team would build.*

*图 12. 走出这扇门再走进来，像一支全新的团队那样追问：如果今天重头开始，我们会造什么产品？*

多留心两类金矿：一是你们公司内部那些藏着产品潜力的自研工具（Slack 最初是一家快黄了的游戏工作室的内部聊天工具，Basecamp 最初是网页设计公司的内部项目看板）；二是**用户为了绕开你们产品局限而自己拼凑的土办法（workarounds）**——每周一手动导出的 CSV、东拼西凑的 Zapier 自动化、甚至专门雇个实习生在你们产品和另一款软件之间人工倒数据。**每一个粗糙的土办法背后，都藏着一个用户极度渴望、却还没人做好的产品。**

再看看那家“将来会把你赶出市场”的创业公司。假设你今天出来创业，要怎么向投资人推销一家能把你们老东家干掉的公司？假设它只有极小团队，底层原生围绕 AI Agent 构建——它的早期原型会长什么样？别光做战略 PPT，挑一两个工程师，花几周真把原型写出来，摆在你们现有产品旁边硬碰硬比一比。如果比完发现别人真能做出比你强得多的东西，这将是你今年最值钱的一条认知。自己提前发现，总比眼睁睁看着竞争对手开发布会强。**趁别人动手之前，自己先把那个能替代你的公司（产品）做出来。**

当然，也别在这儿自欺欺人。真正昂贵的苦活依然难啃：渠道分发（distribution）、品牌信任（trust）、销售体系、客户支持，以及成千上万次关于“什么坚决不做”的取舍。“把产品写出来”从来就不是唯一的难关，而现在它占的比重更是大幅缩水。好消息是：如今你不用先去融一轮资、或者拉起一个独立事业部，才能验证一个新点子值不值得你去砸后面那些重资产。

---

# 10 在 10x 和 100x 的关口，真正卡死你的是什么（What actually stops you at 10x and 100x）

当“造东西”变得越来越便宜，瓶颈就彻底转移到了三件事上：**验得清、拍得板、砍得下**。这三件事 Agent 都能搭把手，但最终的判断权（judgment）还是握在人手里。这就回到了开篇那个工厂车间的隐喻——只把电机转速拉满、却不改造厂房布局，你很快就会一头撞上下列几堵南墙：

![Figure 13](figures/fig-13.png)

*Figure 13. Five constraints that stop teams at 10x and 100x (customer attention, decision cadence, the rest of the company, collisions, and taste), why agents don't fix them, and what to do.*

*图 13. 10x 与 100x 阶段的五大现实瓶颈：用户注意力、组织决策节奏、公司其他职能部门、多线并行冲突，以及产品品味（taste）——拆解为何 Agent 解决不了，以及对应的破局办法。*

精益制造（lean manufacturing）里有个特别贴切的词，正好形容上表第二行（决策节奏跟不上）：**“库存积压”（inventory）**——东西早就造好了，却发不出去，干晾在那里直到过时作废。很多闷头猛提研发速度的团队很快就会惊觉：自己压根不是在敏捷交付，而是在经营一座巨大的半成品仓库。

![Figure 14](figures/fig-14.png)

*Figure 14. Work that is done but has not shipped is inventory.*

*图 14. 已经做完却迟迟没有上线交付的工作，本质上就是积压在货架上的库存（inventory）。*

我思考最多的是最后一行：**品味（Taste）**。过去开发成本高昂，“资源稀缺（scarcity）”本身就替我们干了大量筛选工作——很多功能不是我们克制才不做，而是根本没人力做。现在稀缺性没了，我们必须找到新的手段来倒逼团队保持纪律（discipline），而归根结底，这全靠**有判断力的人，以及敢于拍板说“不”的魄力（guts）。**

**真正定义一款产品的，是你选择不做的那些东西。**

---

# 11 一步步挣出每一个“零”（Earning each zero）

![Figure 15](figures/fig-15.png)

*Figure 15. Prerequisites and arrival criteria for earning each level (2x, 5x, 10x, and 100x).*

*图 15. 逐级解锁 2x、5x、10x、100x 的前置基建清单与达标标志：2x 靠清晰任务与人工看 Diff；5x 靠分支 CI、独立预览环境与基于证据的 Review；10x 靠自动化评测护栏、灰度开关与书面质量标准；100x 靠前置门槛与强制下线日的周级实验决策机制。*

给三大核心瓶颈各盯死一个量化信号：
- **验证能力**看：**回滚率（revert rate）**；
- **决策能力**看：**从拿到证据到拍板落地的耗时（time from evidence to decision）**；
- **止损能力**看：**未达标实验中真正按时砍掉的比例**。

**回滚率就是你的“AI 垃圾探测仪（slop meter）”，第一顺位就盯它。**

![Figure 16](figures/fig-16.jpg)

*Figure 16. Add zeros one at a time, and watch the revert rate.*

*图 16. 一次只多加一个零，并紧盯回滚率：跳过验证硬冲（虚线）会让回滚率一路飙升；先把验证补齐（实线）才能在 10x、100x 下保持平稳。*

如果你正准备给目标后面多加一个零，结果发现回滚率开始往上蹿，立刻退回上一级，把偷工减料跳过的校验机制补齐。**验证体系能跟多快，你的野心才能多加几个零。**

---

# 12 维护一份“目前还做不到”清单（Keep an impossible list）

在代码仓库里建一个 `IMPOSSIBLE.md`，专门记录你的 Agent 试过但翻车了的事：当时是什么任务、用了什么 Prompt、给了哪些上下文（context）、具体挂在哪条校验上。以后再有人质疑“AI 真能跨出这一步吗？”，最有说服力的回答，就是甩出这份清单以及它一路以来的演变记录。大模型每隔几个月就在换代，今天谁要是斩钉截铁地说“Agent 绝对干不了 X”，三个月后多半就会被打脸。下次重跑这份清单时，顺手把输入和校验标准也升级一下——因为**很多看似“不可能”的任务，其实只是当初没把要求说透（underspecified）。**

这份“不可能清单”，是用真实战果来同时校准两个预估——你的预估，和模型的预估。随着模型变强、校验变严，隔阵子就重跑一遍，让你的野心跟着实测结果水涨船高。

下面是我自己用来倒逼重构路线图的几段 Prompt：

![Figure 17](figures/fig-17.png)

*Figure 17. Prompts to stress-test a quarterly roadmap and backlog under 10x cheaper building and a two-person AI-native startup lens.*

*图 17. 用来给季度路线图和需求池做压力测试的两段实战 Prompt：其一假设开发成本降为十分之一（而 Review 精力、用户注意力与决策流程不变），要求重写路线图、把工期除以 30 拆出三类约束、把扯皮决策改为带达标线与下线日的低成本实验，且不许迎合旧节奏把方案改温和；其二从“手握最新 AI 工具的两人创业公司如何抢走我们客户”的视角反推切入点、刻意不做的功能，以及我们两周内自己就能做出来的部分。*

---

# 13 把机器挪个位置（Move the machines）

趁早挑一个项目动手试试——最好是那个你一直因为“工程量太大”而一拖再拖的项目。把原排期除以 30，然后追问：要想在那天交付，必须先搞定哪些条件？把所有拦路虎全写下来。

今天就开始解决这些拦路虎。其中一部分流程，纯粹是当年“开发太慢”遗留下来的产物——试着把它们拿掉直接推进；剩下的，是你目前还没建好的验证卡口——先把这些验证补齐。然后，把清晰的目标、安全护栏、明确的验收标准（definition of done）以及自检方式交给 Agent，看看它到底能跑多远。

成了，就挑个更大的硬骨头继续试！没成，就查清楚到底卡在哪儿。

翻车原因无非三种：目标太模糊、校验有漏网、或者当前模型确实还不行。能改的立刻改，改不了的记进 `IMPOSSIBLE.md`，等下一代模型发布再拿出来重跑。同时盯紧你的三个仪表盘：回滚率、决策耗时、按时砍项目的比例。只要回滚率开始抬头，先修验证，再谈把目标多加一个零。

电动机确实帮了工厂大忙，但只要厂房还围着老传动轴排布，威力就永远发挥不出来。想要彻底榨干电动机的潜能，唯一的办法就是**把机器重新挪个位置**。

你手里那份计划，多半是在“开发很贵”的旧时代定下来的。在催着 Agent 替你加速执行之前，先问自己一句：**如果今天重新定计划，我还会这么排吗？** 如果答案是“不会”，那就从推翻旧计划这一步开始。

我知道，我写这些文字是站在 AI 实验室从业者的视角，而大多数人还得精打细算 Token 预算（token budget）。我并不是劝你去盲目烧钱。在现有计划里，挑出**最能帮你摸清 Agent 真实上限的那 1 个有野心的任务**，就从那里开始。

![Figure 18](figures/fig-18.png)

*Figure 18. Pangram authorship analysis: Fully Human-Written (Human 99%, AI-assisted 0%, AI 1%).*

*图 18. 文末附带的 Pangram 文本归属检测结果：纯人类撰写（人类 99%、AI 辅助 0%、AI 1%）。*
