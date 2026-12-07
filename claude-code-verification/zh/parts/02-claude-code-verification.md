<!-- part: 02-claude-code-verification | sections: 2 -->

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
