<!-- part: 01-foundations | sections: 1-5 -->

# 1 蒸汽机与电动机（The engine and the motor）

大约从 1900 年起，美国工厂开始把蒸汽机（steam engine）换成电动机（electric motor）。但许多工厂依然沿用老厂房的布局——整栋楼里横七竖八架着传动轴（line shafts）和皮带，厂房盖成多层，只为了让每台机器都能挨近主轴。结果呢？生产率几乎没怎么变化！

直到 20 世纪 20 年代，工厂才开始真正围绕电动机重新设计：每台机器配独立电机，厂房改成单层，产线顺着工艺流程（workflow）排布。经济史学家 Paul David 在 1990 年的论文 *The Dynamo and the Computer* 中，就用这个例子来解释为什么当时计算机已经普及，却迟迟没有体现在生产率统计数据里。

![Figure 1](../figures/fig-01.jpg)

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

![Figure 2](../figures/fig-02.png)

*Figure 2. The job we give an agent is the ceiling for what we can discover about its ability.*

*图 2. 你交给 Agent 的任务层级，就是你能发现它能力上限的天花板：只派小活，它就只显得“适合干小活”；按超级智能的标准交办业务级任务，它的真实边界才会浮现。*

不妨先假装你的 Agent 是一个**超级智能（superintelligence）**。你心里信不信无所谓，直接把那个“假设它是超级智能才会交给它”的重磅任务丢过去跑一跑。只要你先这么假设（不管真信假信），它最终交出来的答卷，多半会让你大吃一惊。

另一个需要警惕的坑，是**模型自己给出的评估（estimates）**。模型是从人类语料里学会“干活是怎么回事”的，所以很多时候它只是在复读人类记忆中“这事得花多久”的刻板印象。同样的思维惯性，也让模型在划定任务范围（scope）时显得过分谦虚。有时这确实算稳健，但更多时候，它只是把语料作者那套谨小慎微的条件反射（reflex）继承了下来。你得推着模型往前走，走得比它自己敢提议的更远。也就是说，你要跨越两层保守预估：**你自己的，和模型的。** 把更大的目标、安全护栏（guardrails）和清晰的完成标准（definition of done）交过去，别像带徒弟一样一步步写死执行脚本（script the steps），而是让一套深思熟虑的校验机制（check）来帮着把关。

---

# 3 垃圾产出同样会指数级膨胀（Slop also scales）

这件事残酷就残酷在它的对称性：凡是能把“做对一件事”的成本打下来的因素，也同样会把“做砸一件事”的成本打下来——甚至打得更低，因为根本没人做验证。无数事实已经证明，如今制造 AI 垃圾产出（slop）的成本，比两年前便宜了一千倍。

**野心（ambition）设定你想去的目标，验证（verification）则让 Agent 知道自己离目标还有多远。**

其实太阳底下没有新鲜事。印刷术发明几十年后，印书变便宜了，但一本正经胡说八道（confident gibberish）的废话也同步变便宜了。人类又花了好几个世纪，才建立起筛选好书的验证基建——编辑制度、可信赖的出版社，再到后来的同行评审（peer-reviewed）科学期刊。核心瓶颈，从“生产（production）”彻底转移到了“验证（validation）”。

![Figure 3](../figures/fig-03.jpg)

*Figure 3. Books got cheap within a few decades of the press. Validating them took a couple of centuries more.*

*图 3. 印刷机出现后几十年，印书就变便宜了；但建立起验证好书的体系，人类又多花了几个世纪。*

对产品团队来说，“验证”远不止“单测全绿”这么简单：

![Figure 4](../figures/fig-04.png)

*Figure 4. Validation layers for product teams: automated rejection, safe exposure, real signal, and a specification written down first.*

*图 4. 产品团队的四层验证体系：自动拦截（测试、eval 评测集、类型系统、视觉 Diff、性能预算）、安全灰度（预览环境、功能开关、分阶段放量、一键熔断开关）、真实信号（可信的埋点监控与极短的用户反馈闭环），以及动工前先落纸面的 specification（提前对齐“什么才算好”——团队最爱跳过的一环）。*

我听过太多吐槽说“AI 净产垃圾”，但往深了看，这些团队往往连“什么是好”的 specification 都没写清楚。没有任何验收基准可对照，模型可不就只能瞎猜吗？

假设 Agent 替你写了 50 个看起来像模像样的功能，这周五你敢拍着胸脯把其中几个推上生产环境，说一句“这就是我的产品，我为它背书（stand by it）”？肯定不是 50 个。**你真正敢上线的那个数字，才是你的真实研发速度（real velocity）。**

---

# 4 进阶阶梯：2x、5x、10x、100x（The ladder: 2x, 5x, 10x, 100x）

每当有人问我“具体该怎么放大野心”，我都会让他先选一个倍数（multiplier）。不是为了喊生产力口号，而是拿来拷问自己：**如果做成这件事的成本降低到原来的 1/2、1/5、1/10 甚至 1/100，我会怎么干？** 用倍数来思考之所以管用，是因为每一档倍数都会在不同的地方把旧体系撞碎。

![Figure 5](../figures/fig-05.jpg)

*Figure 5. The bottleneck at each multiplier.*

*图 5. 每一档倍数对应的真正瓶颈：2x 卡在工具，5x 卡在流程，10x 卡在验证，100x 卡在决策。*

顺着 2x 的老路猛踩油门，你是绝对冲不到 5x 的，你必须换掉某些环节。而那个“非改不可的环节”，恰恰指明了真正的瓶颈所在。

![Figure 6](../figures/fig-06.png)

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

![Figure 7](../figures/fig-07.png)

*Figure 7. Three piles of constraints when dividing estimates by 30: real constraints, inherited constraints, and verification constraints.*

*图 7. 把工期除以 30 后浮现的三类约束：硬性约束（Real constraints，应趁开发前立刻并行启动）、惯性约束（Inherited constraints，逐条拷问旧规矩）、验证约束（Verification constraints，重兵投入的真正速度天花板）。*

举个再普通不过的例子：为企业客户接入单点登录（SSO）。项目原排期一个季度。除以 30 之后，答案一目了然：写代码根本不是瓶颈——Agent 一天就能把测试身份提供商（IdP）的对接跑通。**硬性约束**是安全评审和对接企业客户的 IT 管理员，这些事你今天就该启动；**惯性约束（assumed/inherited constraint）**是那套“两轮技术方案评审文档”，当年设立它是因为原型没法快速做出来；而**缺失的验证（missing verification）**，则是针对真实 IdP 沙箱的自动化测试。最终整个项目可能需要两周而不是三天，但绝不会是一个季度——而且现在你清清楚楚知道时间花在了哪儿。

帝国大厦（Empire State Building）当年只花了大约 13 个月就拔地而起，钢结构甚至能以每周好几层的速度往上蹿。这靠的不是什么超人般的神技，而是整套工程方案从头到尾就是“为速度而设计”的：建材按精准时间点进场，构件全部预切割好方便快装，各工种衔接严丝合缝，没人干等。**速度是方案本身的属性，而不是靠人硬拼出来的。**

![Figure 8](../figures/fig-08.png)

*Figure 8. The Empire State Building took about thirteen months. Materials arrived when they were needed.*

*图 8. 帝国大厦仅用约 13 个月建成：钢材按节点准时到场，每周往上拔高数层——速度源于工程规划本身。*

补充两点提醒。第一，别把“除以 30”当成压给团队的死承诺（commitment），把它当成一次实验。先私下悄悄跑一遍“明天就交付”的版本（under the radar）——就算没成，它至少能把“原来那三周到底耗在什么地方”照得一清二楚，这比绝大多数排期估算靠谱得多。第二，别忘了速度本身的意义所在：如果原来一个月上线的东西现在一天就能发出去，你就赢回了一整个月的真实用户反馈，而不是在会议室里空想（speculating）一个月。

**快本身不是目的。快能让你更早拿到真实证据（evidence），从而更早决定什么该留、什么该砍。**
