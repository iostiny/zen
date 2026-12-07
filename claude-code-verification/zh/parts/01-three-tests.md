<!-- part: 01-three-tests | sections: 1 -->

# 1 测试并非生而平等：最值得投入的三种测试（Not all tests are created equal: 3 tests worth investing in）

不管你挑哪种测试，有几个坑都得先绕开。

测试要是时好时坏（flaky），你等于在手把手教坏 Agent——它学到的不是去修出毛病的代码，而是多跑几遍碰运气。测试要是跑得太慢，Agent 就会攒一大批改动才测一回，真出了错连定位都费劲。那些跑起来重的测试，最适合卡在提交改动之前那一关。

话说到这儿，下面这三种测试，是我觉得眼下最值得花力气投入的。

## 端到端测试（E2E tests）

要是你只能盯死一种测试，选端到端测试（end-to-end）准没错。它测的就是真实用户走一遍流程：把商品加进购物车、去结账、跳转到确认页。

端到端测试之所以这么顶用，是因为它极难糊弄——整个功能要么真能走通，要么就是坏的。它的验收标准一清二楚，出了问题也能直截了当地告诉你到底哪儿断了。

![Figure 1](../figures/fig-01.jpg)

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
