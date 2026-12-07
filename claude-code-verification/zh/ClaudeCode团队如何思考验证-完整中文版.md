# Claude Code 团队如何思考验证

**How the Claude Code team thinks about verification**

**Addy Osmani（@addyosmani）著**

发布于 2026-11-17 · 原文链接：[x.com/addyosmani/status/2122590683055993308](https://x.com/addyosmani/status/2122590683055993308)

![Cover](figures/cover.jpg)

*Cover. "How the Claude Code team thinks about verification" alongside "3 tests worth investing in": E2E (end-to-end connected flow), Property (scattered inputs checked against a hard boundary), and Differential (new implementation tracked against an oracle baseline).*

*封面图。《Claude Code 团队如何思考验证》与「最值得投入的 3 种测试」示意图：E2E 端到端测试（串联完整链路）、Property 属性测试（海量随机输入撞向硬边界）、Differential 差分测试（拿老系统当标尺比对偏离）。*

---

# 引言（Overview）

在 Claude Code 团队，绝大部分代码（约 90%）都是 Claude 自己写、再由 [Claude 自己做评审](https://claude.dev/blog/solving-code-review-at-anthropic/)的。体量一上去，怎么给 Agent 配齐家伙事儿、让它拿真凭实据来验证自己的活儿，就成了头等大事。

验证闭环（verification loops）就是那块基石，没它你根本不敢把更多活放手交给 Claude。没有验证闭环，你同时也就敢开一两个 Claude，因为每一步都得自己肉眼兜底；有了验证闭环，几十上百个并行跑起来也不怵。

道理很简单：给 Agent 搭一条[检验自己产出的路子](https://claude.com/blog/building-verification-loops-in-claude-code-with-skills)，是拔高输出质量最管用的办法。我们在结构化文件生成的内部测试里试过——派一个独立的评分员（grader）照着评分细则去核查 Claude 交上来的活，相比普通的提示词循环，任务成功率最高[硬生生拉高了 10 个百分点](https://claude.com/blog/claude-managed-agents)，而且越是硬骨头题目，涨得越猛。

过去觉得贵得要命的验证活儿——写测试、跑基准（benchmarks）、补 specification、做真实的端到端跑测——现在顺手让 Agent 干，成本低得不行。跟写业务代码一样，测试、基准和 specification 也能让 Agent 刷刷生成出来；而且一旦落成代码，这些测试和基准就是普通软件，想跑多少遍就跑多少遍，几乎不再多花什么 token。

更进一步，你还可以把验证结果反哺回去，把闭环彻底合上，让 Agent 下次干这活更顺手。打个比方，要是 Agent 反复栽在一道「检查日志里有没有漏出用户数据」的测试上，你就可以加一个 hook，或者干脆在 `CLAUDE.md` 里写一条更直白的规矩防患于未然。这么一来，同类毛病十有八九就不会再犯。

既然验证是高速产出高质量代码的命门，那到底该押注哪几种测试？又该怎么把它们嵌进整条研发流水线？这篇文章就是来回答这两个问题的，顺带把 Claude Code 团队内部正在跑的那套流程也摊开讲清楚。

---

# 目录（Contents）

- [1 测试并非生而平等：最值得投入的三种测试](#1-测试并非生而平等最值得投入的三种测试not-all-tests-are-created-equal-3-tests-worth-investing-in)
- [2 Claude Code 团队如何思考验证](#2-claude-code-团队如何思考验证how-the-claude-code-team-thinks-about-verification)
- [3 好测试，才出好结果](#3-好测试才出好结果good-tests-good-results)

---

# 1 测试并非生而平等：最值得投入的三种测试（Not all tests are created equal: 3 tests worth investing in）

不管你挑哪种测试，有几个坑都得先绕开。

测试要是时好时坏（flaky），你等于在手把手教坏 Agent——它学到的不是去修出毛病的代码，而是多跑几遍碰运气。测试要是跑得太慢，Agent 就会攒一大批改动才测一回，真出了错连定位都费劲。那些跑起来重的测试，最适合卡在提交改动之前那一关。

话说到这儿，下面这三种测试，是我觉得眼下最值得花力气投入的。

## 端到端测试（E2E tests）

要是你只能盯死一种测试，选端到端测试（end-to-end）准没错。它测的就是真实用户走一遍流程：把商品加进购物车、去结账、跳转到确认页。

端到端测试之所以这么顶用，是因为它极难糊弄——整个功能要么真能走通，要么就是坏的。它的验收标准一清二楚，出了问题也能直截了当地告诉你到底哪儿断了。

![Figure 1](figures/fig-01.jpg)

*Figure 1. Unit test failure vs. End-to-End test failure: `checkout.test.ts` fails blindly with `Error: Timeout after 30s` ("No step, no trace"), whereas `checkout.spec.ts` gives a step trace (`Register` ✓, `Add item to cart` ✓, `Checkout` ×), a live browser screenshot showing "Payment form failed to load" with a disabled "Place order" button, and an explicit description of what failed.*

*图 1. 单元测试失败 vs 端到端测试失败对比：左侧 `checkout.test.ts` 只甩出一句 `Error: Timeout after 30s`，两眼一抹黑（无步骤、无追踪）；右侧 `checkout.spec.ts` 直接给出完整步骤轨迹（注册 ✓、加购 ✓、结账 ×）、真实页面截图（显示「Payment form failed to load」且下单按钮置灰），以及精准的故障说明。*

单元测试确实跑得快、也更稳当，但完全可能单测全绿、功能照样稀碎。原因很简单：写代码的 Agent 和跑单测的用例，俩都没真正吃透整个任务的全貌。

跑端到端测试时，最管用的做法是给 Agent 配上「手和眼」，让它直接上手摸真正在跑的系统。你可以写一个 skill，借助 [CDP](https://chromedevtools.github.io/devtools-protocol/)、模拟器（simulators）或者 API 测试脚手架（API harnesses），让 Agent 自己拉起应用、操作交互、再检查结果。

功能清单图谱（feature map）拿来给 Agent 当路标和评分细则再合适不过——它通常站在用户视角，把每个功能的路径、快捷键、元素选择器（selectors）和预期结果都列得明明白白。

## 属性测试：绝不能打破的铁律（Property tests: constraints that can’t break）

平常写的很多测试，测的都是「你料到可能会出事」的地方；属性测试（property tests）专挑人最容易漏掉的边界条件（edge cases）下手——而那些角落，恰恰是 Agent 最容易翻车的重灾区。

玩法很简单：先写下一条你断定「绝不会破」的断言，再交给测试库（JS/TS 用 [fast-check](https://fast-check.dev/)，Python 用 [Hypothesis](https://hypothesis.readthedocs.io/en/latest/)，Rust 用 [proptest](https://proptest-rs.github.io/proptest/) 等），让它疯狂生成几千组五花八门的输入，想方设法把你的断言干翻。

几乎每个软件项目里，都有一大把现成的属性可以测，比如：

- **往返编解码（Round-trip encoding）**：「把 X 编码再解码回来，必须还是原样的 X。」这套逻辑放到解析（parsing）和序列化（serialization）上同样成立。
- **不变量（Invariants）**：无论怎么折腾都必须死守的底线，比如「账户余额永远不能变成负数」。
- **幂等性（Idempotency）**：同一件事（数据迁移、归一化、重试）干两遍，和干一遍的结果一模一样。
- **等价性（Equivalence）**：优化后的代码，算出来的结果必须和笨办法但保准对的朴素实现分毫不差。

属性测试库专治 Agent 的「自我蒙蔽」——它甩出来的刁钻边界输入，跟写代码那个 Agent 脑子里的盲区完全不重合，逼着 Agent 老老实实把代码写扎实。遇上老系统重写，当初那份 specification 早跟线上真实行为跑偏、没法拿来当验收依据的时候，属性测试更是救命稻草。

## 差分测试：拿老系统当标尺（Differential tests: the old system is the oracle）

遇到[大规模迁移](https://claude.com/resources/articles/ai-code-migration)这种「底子大换血、功能丝毫不能变」的硬仗，差分测试（differential tests）最好使。做法直白得很：拿同一批输入同时喂给老系统和新系统，看两边吐出来的结果一不一样。只要对不上，多半就是新系统藏了 bug，或者悄悄引入了破坏性变更，得赶紧修。

跑差分测试的窍门，是要用随机生成的输入，或者直接抽一批线上真实流量来灌。同时别忘了把空白字符这类无关紧要的差异先做归一化，还得攒一张「经批准的差异清单」，记下那些新环境本来就该跟老环境不一样的地方，免得误报。

---

# 2 Claude Code 团队如何思考验证（How the Claude Code team thinks about verification）

之前我们已经写过 [Anthropic 内部是怎么做代码评审的](https://claude.dev/blog/solving-code-review-at-anthropic/)，这篇咱们往深里挖一层，细讲我们到底是怎么验证每一笔改动的。

## 验证就是把改动真跑起来（Verification means running the change）

把整个应用端到端真跑一遍，比光跑测试重要得多。你自己改完 iOS 代码，总不至于连模拟器都没打开试一下就敢发版吧？让 Claude 干活，也是一个理儿。

Claude 完全可以像真人或者 QA 工程师那样，把整个应用从头到尾测一遍：改网页就让它上 Claude Chrome 扩展，改移动端就接 iOS 或 Android MCP，改桌面端就用 computer use，写后端就直接在本地把服务拉起来跑。

想把「怎么拉模拟器、怎么跑应用」这套操作固化下来，就建一个叫 `verify` 的 skill。把它放进仓库的 `.claude/skills/` 目录下，离对应业务代码越近越好，需要几个就建几个。Claude 自己晓得在提交改动前先跑一遍 `verify` skill。

接下来，花点心思把这个 `verify` skill 打磨得又快又稳。直接让 Claude 自己反复迭代、压测它。这是你的冒烟测试（smoke test）基座，必须砸得稳如磐石。

一旦你给 Claude 配齐了端到端冒烟测试的手段，产出质量立马往上窜一大截。你会看着它像真人一样边跑边改，把真毛病揪得飞快。在 Anthropic，我们几乎所有改动都是这么验的。

## 跑挂的测试，才叫人来盯（Failing tests require human attention）

没人看得过来每一笔改动，所以我们拿「挂了没有」当一道筛子，决定哪些活儿该叫真人下场。Claude 自己跑检查、自己尝试修掉报错；要是连着折腾三轮还没过，Claude 就停手，把人请过来。

## 谁的代码，谁来写检查项（Code owners write their own checks）

谁是这块代码的负责人（code owner），就由谁来写对应的检查项，而且一路打磨，直到这套检查拦下来的问题跟负责人亲眼看出来的一模一样。另外，检查一旦把评审员拉进场，必须把「为啥拉你」写明白，别让人家还得从 diff 里自己猜。

## 靠 diff 精准触发可靠性检查（Reliability checks trigger on the diff）

我们维护着一份 39 条的可靠性检查清单（reliability checklist），每一条都配齐三样东西：能直接从 diff 里识别出来的触发条件、具体的检查动作，以及背后踩过的故障或 PR 案底。举个例子，其中一条叫「`--resume` 必须能加载老版本会话记录（old transcripts）」——只要 diff 动到了会话存储或消息类型，就会触发追问：新加的字段能不能安全加载？毕竟老记录里压根没这字段。

Claude 读完 diff，只挑触发条件命中的那几条来查——通常也就 3 到 10 条。这么一来，谁也不用靠脑子死记硬背过去出过的线上事故。

## 一个评审员，多轮迭代（One reviewer, multiple rounds）

想把评审质量提上去，我们的思路不是往上面叠更多评审员。在主评审员之上再摞一个更贵的二审，效果往往还不如把主评审员调教到位。我们改用一份 [`REVIEW.md`](https://code.claude.com/docs/en/code-review-customize)，把这块代码评审时到底该盯哪儿写清楚。

同时我们坚信，一轮轮的评审和验证应该是层层接力、滚雪球式的。每一轮都带着前面几轮的上下文和踩过的失败记录接着查，而不是次次从零重查一遍——这么干既省钱，抓出来的毛病还更多。

## 改动绝不能改自己的考卷（Changes can't modify their own checks）

如果一笔改动自己就能篡改审它的检查规则，那这道防线就废了。Code Review 读取 `REVIEW.md` 时一律认 base 分支或默认分支里的版本，[绝不认 PR 自己带进来的改动](https://code.claude.com/docs/en/code-review-customize)。Claude Code 团队死守一条铁律：用来卡关的规则，必须放在待审改动碰不到的分支上。

我们还有一条规矩：评审只认敲定的 commit。如果评审正跑着，作者又往里猛推新提交，那这轮评审结果就直接作废——给一个已经过期的 commit 盖「通过」章，屁用没有。

另外，便宜的检查一定排在最前面跑。Agent 要是连本地测试都没跑就往上推，把本可以自己秒抓的 bug 甩给公共评审和 CI 去耗时间，纯属浪费大家资源。在我们团队，Claude 开 PR 之前必须先在本地过完测试、构建和 linter。想把这个习惯锁死，可以挂一个 [hook](https://code.claude.com/docs/en/hooks) 让 Claude 收尾时自动跑测试，或者干脆下达一个「测试套件全绿」的 [`/goal`](https://code.claude.com/docs/en/goal)。

## 新卡口先开观察模式（Start a new gate in observe mode）

在我们自己的仓库里，每笔 commit 都会盖个戳，标明它是怎么验证过的——连「没验过（none）」也照盖不误，方便回头专门捞出那些漏验的提交。

我们还搭了一道提交卡口（commit gate）：要是当前会话里既没跑过 `/code-review` 也没跑过 `/verify`，它就能直接拦下提交。这道卡口配了三档开关：`off`、`observe` 和 `enforce`。

观察模式（`observe`）只记账不真拦——把「本来会被挡掉的提交」全记下来，方便我们复盘有没有误杀（false positives），确保不耽误大伙干活。

强制模式（`enforce`）才会真动手拦提交。当然，提交信息里随时可以写明为什么这笔没做验证；而且要是同一个会话里连续被拦了两次，第三次就会放行，免得把 Claude 卡死在原地——毕竟 Claude Code 也不是完人。

## 拿真出过事的案例，去考你的检查系统（Test your checks on what actually matters）

Claude Code 团队还会定期「审一审评审员自己」。我们会持续盯三个数：合进去之后又被回滚（reverted）的改动有多少、合之前被维护者打回的有多少，再抽一批体量相当、合进去一直安稳无事的改动当对照。

这套活儿也可以做成正经的评测集（formal evaluation）。我们在那篇[代码评审文章](https://claude.dev/blog/solving-code-review-at-anthropic/)里提过，Code Review 团队拿过去真出过的线上事故和回滚记录搭了一套评测：把每个案例的仓库精准还原到当年评审那一刻的状态，再配上一句话的标准答案，写明真正的 bug 在哪儿；评审员必须把那个 bug 准确说出来才算得分。同时拿已合入且稳定运行的改动做对照组，防着系统胡乱报警（over-flagging）。用来调优的训练集（tuning set）也和评测用的固定测试集（fixed test set）严格拆开。

他们还把原始发现（raw findings）、二次核验后（post-verification）以及最终评审（final review）三个阶段的召回率（recall rate）拆开来各自算账。这么一拆，系统有没有把本来已经逮到的 bug 在后续环节给漏放了，一眼就能看穿。要是图省事只算一个端到端总分，这种细微流失压根看不出来。

除了「抓得准不准」，我们在意的另一个维度是「这毛病值不值得改」。一个像样的评审员，技术上挑刺八成都能挑对，但真人真正在乎的是：这到底属于必须修（must-fix）、建议修（should-fix），还是吹毛求疵的小细节（nit）？

Code Review 正是按这个思路设计的，它会给问题贴上 [`Important`、`Nit` 或 `Pre-existing`](https://code.claude.com/docs/en/code-review-pull-requests) 标签。其中 `Pre-existing`（历史遗留）的意思很实在：这 bug 本来就在那儿，评审员别把这口锅扣在眼前改代码的作者头上。

最后一条分寸感：Claude Code 团队往上调召回率时，会精准停在「再往前抠就变成对评测集过拟合（overfitting），而不是真能多抓 bug」的那条线之前。

## 漏网之鱼，沉淀成规则（Turn misses into rules）

在 Claude Code 仓库里，把漏掉的坑沉淀成规则，我们有两套路数。第一套，是从真人的代码评审意见和 PR 回滚记录里提炼共性模式。想晋升成候选规则，必须满足两个硬条件：至少在两个 PR 里反复出现过，而且光看 diff 就能认出来。接着会派三个 Agent 轮番去挑刺证伪，闯过关之后再提 PR 由真人评审拍板。

第二套路数，是拿已知线上事故关联的那个 PR，让三个找 bug 的 Agent（bug finders）回去重放一遍。只要至少有两个能揪出这个 bug，就说明这是个「本来查得出来」的问题；如果连这么小的 diff 都没拦住，那这就是一块货真价实的盲区，值得写进 `REVIEW.md` 补成规矩。

时好时坏的不稳定测试（flaky tests）也享受同等待遇。不许 Claude 跳过它，不许加 `sleep` 糊弄，也不许疯狂重试赌它过关。要是实在找不出根因，干脆把这条测试删了，顺手写清楚为什么删。

规则本身也得定期大扫除。测试套件、验证步骤还有各种 `.md` 文件，只要你不拦着，就只会越长越胖——所以我们定时给它们做修剪清理。

---

# 3 好测试，才出好结果（Good tests, good results.）

一路跑下来我们摸透了一个理儿：给 Agent 配上一条反馈硬核的验证通路，局面立竿见影地不一样。把你的验证层当成一套正经系统来养——让它站在待审改动够不着的地方，拿你真在乎的线上 bug 去考它，每次漏了网就把教训写成规则免得踩第二遍坑，再定期修剪这些规则，让它们始终跑得值当。

把这些都做到位，你的活儿就彻底变了样：不再是埋头肉眼审每一份 diff，而是定义清楚什么才算「做完（done）」，再盯着验证吐出来的证据拍板——这也正是你能同时开起一大群 Claude 并行干活的底气所在。

![Figure 2](figures/fig-02.png)

*Figure 2. Pangram AI-detection badge showing "Fully Human-Written" (AI 0%, AI-assisted 0%, Human 100%) — "Analysis by Pangram suggests that this text was written by a human."*

*图 2. Pangram 文本检测徽章，显示「Fully Human-Written（纯人类撰写）」（AI 0% · AI 辅助 0% · 人类 100%）——「Pangram 分析表明，本文由人类撰写。」*
