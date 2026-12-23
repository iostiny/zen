<!-- part: 01-essay | sections: full -->

# 正文（Full Essay）

1948 年，软件时代开张。此前几十年，给机器编程靠的是实体的打孔卡和开关；从机器码起，我们开始把虚拟的指令装进计算机内存。接着，第一批高级语言造了出来，往后几十年越做越精巧：从 COBOL 到 Prolog，再到 Python、Haskell、Java，以及夹在中间的各门各派。到了今天，我们写的是提示词（prompt），源代码由模型照着去生成。

要是按语言把[天底下的程序都画到一张图上](https://claude.ai/code/cshk_01VZTty4Yxz4ZChr33PmboDWT8MSEt2pkYuJSayKAV7jby)，就能比一比：同一个程序，在不同年代要写多少代码才表达得出来。横轴是每门语言问世的年份。

![Figure 1](../figures/fig-01.png)

*Figure 1. Chart of how many characters it takes to express the universe of programs over time*

*图 1. 表达同样一批程序要敲多少个字符，随年代的变化。纵轴是每个程序的字符数（对数刻度），最左边的黑点是机器码和汇编，最右边的橙点是提示词*

我把这个东西叫*摩擦*（friction），经济学家可能会叫它*交易成本*（transaction cost）：从人想要一样东西，到机器真把它做出来，中间白白耗掉的那部分力气。拿字符数来衡量它，并不算严丝合缝，但透过这个角度看过去，软件编程清清楚楚分成三个时代：

1. 机器码与汇编（1948–1957）
2. 高级语言（1957–2024）
3. 给 AI 写提示词（2024 年至今）

比起计算机硬件认的那堆 0 和 1，高级语言离英语更近。从汇编一路走过来的人，会发现凭空变出一个程序的摩擦降了一个数量级：写出能跑的软件，键盘敲得少了，需要的专门训练和领域功底也少了。一部分苦活甩给了编译器，程序员的产出就上去了；抽象层次一高，门槛跟着降低，更多人进得了这一行。于是，程序员越来越抢手，世上的软件量像吹气球一样膨胀，反过来又让人更容易想到拿软件去解决五花八门的问题。用了大半个世纪，软件从一门主要服务于政府和科研的小众技术，长成了现代生活大半的底座：交通、金融、医疗、商业、娱乐，处处靠它撑着。可即便如此，能用软件解决的问题，绝大多数还是没人去解决，因为全世界的程序员终究太少。很多时候，就是成本太高，划不来。

![Figure 2](../figures/fig-02.png)

*Figure 2. How many people in the world can program, over time, visualized as planets*

*图 2. 把各个年代会写软件的人数画成星球：1955 年写机器码和汇编的有 1,200 人，小得只剩一个点；2025 年用高级语言的有 4,700 万人；而靠提示词，潜在人数是 83 亿*

几年前，摩擦*又一次*开始往下掉，又是一个数量级：大语言模型（LLM）强到了一定程度，我们不必再手写源代码，写提示词就能造出程序。而且它还在接着掉：今天写一个程序要费的提示词，比一年前又少了。模型能独自做完多长的任务，按熟练人类所需的工时来算，2025 年 3 月是[五十分钟上下](https://arxiv.org/html/2503.14499v1)，如今[大约是三四十个小时](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)，实际用起来往往还要长得多。我们从硬件走到机器码，从机器码走到高级语言，再走到 Agent，现在又走到了[Agent 管 Agent](https://code.claude.com/docs/en/claude-projects)。

模型写代码的本事越来越好，整个行业里由它们写的代码，占比也就越来越高。2025 年 2 月 Claude Code 刚发布那会儿，Anthropic 合并的代码里，Claude 写的只占百分之几。十五个月后，超过了 80%。今天已经接近 [100%](https://www.youtube.com/watch?v=Ghu6Od2nCuA)，我自己也有一年多没亲手写过一行代码了。在 Google，新代码里由 AI 写的份额，大约一年半就[翻到三倍，占到了四分之三](https://www.semafor.com/article/04/24/2026/google-ceo-says-75-of-companys-new-code-is-ai-generated)。让 LLM 写更多的代码，在[全](https://techcrunch.com/2026/02/12/spotify-says-its-best-developers-havent-written-a-line-of-code-since-december-thanks-to-ai/)[行业](https://www.fool.com/earnings/call-transcripts/2026/05/05/shopify-shop-q1-2026-earnings-transcript/)[已经](https://techcrunch.com/2026/05/08/airbnb-says-ai-now-writes-60-of-its-new-code/)[越来越](https://www.carscoops.com/2026/04/gm-ai-autonomy-code/)[常见](https://cointelegraph.com/news/over-95-of-coinbases-code-is-now-written-with-ai)。

写代码的摩擦小了，软件开发的步子自然就快了。在 Anthropic，如今一个产品工程师的产出，抵得上几年前的 [10 到 100 个](https://www.sec.gov/Archives/edgar/data/2130357/000162828026068676/anthropicpbc-sx1ax1.htm#:~:text=the%20preceding%20quarter.-,Operating,-Efficiency)工程师，而且产出增长的速度本身还在加快（这里说的加速，指的不是[模型研究](https://www.anthropic.com/institute/recursive-self-improvement)，而是我们给自己、给客户做产品的速度）。代码越写越多，流到线上的缺陷反倒[大幅减少](https://claude.dev/blog/solving-code-review-at-anthropic/)，可靠性和性能也跟着变好。过去一年里，我们很多人已经不再亲手写代码、调 bug、做优化；把代码一路护送到生产环境的那套流程，也越来越多地交给了自动化。Claude Code 是用 Claude 写的，我们把代码发布到生产环境的那套工具，也是。

走到这一步，路并不是笔直的。今年 3 月，我发布的一个改动带了 bug，[害得 Claude 健忘了](https://www.anthropic.com/engineering/april-23-postmortem)两个星期，而我们手里所有的人工检查和自动检查，它全都混了过去。事后我们把全部代码摆在眼前，重放了一遍当时的评审：Opus 4.6 还是没看出来，十周后发布的 Opus 4.7 抓住了。从高级语言走到提示词，这样的跟头我栽过很多次；每一次失败，我都当成一个测试用例，拿来细看、反复改，再把解法做成自动化，让它别再犯第二回。

![Figure 3](../figures/fig-03.png)

*Figure 3. Speech, then printing press, then software, then AI*

*图 3. 先有语言，再有印刷机，然后是软件，如今是 AI：同样是一个人，头顶撑开的枝丫一代比一代繁茂*

产品开发能提速，一部分靠的是反复找瓶颈、拆瓶颈：[设计](https://claude.com/product/design)、[编码](https://claude.com/product/claude-code)、[权限确认](https://claude.com/resources/articles/auto-mode-default-in-claude-code)、[代码评审](https://claude.com/product/code-review)、[合并代码](https://code.claude.com/docs/en/approvals)、[安全评审](https://support.claude.com/en/articles/11932705-automated-security-reviews-in-claude-code)，还有其他环节，一个一个来。我们的基础设施本身就是用代码写的，所以模型等于加了两道杠杆：代码是它写的，基础设施也被它改得更好，代码送到用户手里就更快、更便宜。提速还有很大一块来自文化：在 Anthropic，每个人都可以放手去试新点子，可以主动提出并扛下一大块产品、一整条业务线，干活时也没多少没必要的繁文缛节和官僚流程。结果就是，一个人能扛的摊子越铺越大：过去要几十上百个工程师才撑得起的产品和功能，现在常常一两个人就包了。一些极小的团队，有时就一两个人，正在造新的[编程语言](https://github.com/anthropics/rattle)、[浏览器](https://github.com/senko/swb)和[操作系统](https://omarchy.org/)（这几样，都属于我们这个行业造过的最复杂的软件）。在越来越多的领域里，我们得不停地去找更难的题，才够模型做。

造软件的摩擦越小，干完一件活的时间就缩得越厉害。以前我做的软件项目，工期都是按周、按月、按年算的。大型新产品、重大的基础设施迁移、全新的系统，有时要成百上千个工程师干上好多年。现在，要拖这么久的项目已经少之又少。从前几百个工程师干几年的事，如今几个工程师[几个月](https://www.anthropic.com/research/migrating-api-to-rust)就能拿下。从一个点子到上线，距离还在不断缩短。我自己的工作是这样，同事的工作是这样，跟朋友、[客户](https://www.salesforce.com/news/stories/how-engineering-became-agentic/)和 [CTO 们](https://claude.com/office-hours)聊天，听到的也是这样。

例外当然还有：有些大型基础设施项目，照样要做上好几个月；影响大批用户的重大产品改动，或者要很多团队一起配合的事，也还是快不起来。多数时候，拖后腿的是跟非工程部门、别的团队和别的组织之间的协调，或者公司自己的流程。也有些时候，要让模型写出正确的代码、搭出前后自洽的系统、做出真正好用的产品，还得靠人花大力气去掌舵。这一点我自己也很头疼，不过我估计，用不了多久，更先进的模型就会让情况好转。

![Figure 4](../figures/fig-04.png)

*Figure 4. Approaching an event horizon*

*图 4. 逼近事件视界（event horizon，黑洞的边界，越过它就再也看不见里面、也回不了头）*

往前看，越来越看不清了。刚组建 Claude Code 团队的时候，我们会做六个月的路线图，标好产品要往哪儿走。第一份路线图上的事，花了 4 到 6 个月才做完；第二份花了 2 到 3 个月；再往后，一个月就做完了。后来我们干脆不做长期路线图了，把心思放在改进*流程*上：怎么迭代，怎么想清楚下一步该做什么。我们整个团队先定一个目标，商量好共同的打法，至于怎么走到那儿，就交给每个人和各个小组自己定。我越来越觉得，做软件的大头已经不在写代码了，而在*说清楚*（articulate）到底该做什么：产品要解决什么问题，系统的整体设计是什么样，用什么流程去验证那些假设。这几样一旦讲明白，执行就交给 Claude，我们接着去琢磨下一个大点子。

我常常问自己：未来的软件会长什么样？想象一下，你要跟 1950 年的程序员解释什么是 Chromium，或者跟 70 年代的游戏开发者解释什么是《侠盗猎车手》（Grand Theft Auto）。那时候抽象的台阶还没垒到那么高，做软件又是件又慢又磨人的事，这么大规模的应用，人们很难想象得出来，更别说想到市场会抢着要更多的互联网应用和家用电子游戏了。我也会想，该怎么跟我爷爷解释：他是六七十年代的程序员，而现在，靠写提示词，不是工程师的人也能一眨眼就写出自己想要的软件。我们顺着抽象的梯子一级级往上爬，如今又有了一门更高级的语言来表达代码，而它居然就是英语（或者日语、西班牙语……）！放在几十年前，这两件事听着肯定都像天方夜谭。那么，十年后会有什么东西，是今天的我们听了也觉得不可能的？

当程序员，很容易一头扎进每天的琐事里出不来。可退后一步看，过去这两年其实是一次相变（phase shift）。一个小团队，能干的活多了一个数量级，速度也快了一个数量级，啃的还是最硬的那种软件项目；搁在以前，团队太小，或者学历、经验不对口，这种项目你连边都摸不着。前方越来越难看清，因为等我们想象得出来的时候，直接就能把它造出来了。每一天我都觉得，卡住我的已经不再是代码，而是我自己还能不能想出下一步。

我们正在进入软件奇点（software singularity）：到了这个点，把软件造出来，比把它规划出来还快。跟 [Good](https://gwern.net/doc/ai/1966-good.pdf)、[Vinge](https://edoras.sdsu.edu/~vinge/misc/singularity.html)、[Kurzweil](https://www.thekurzweillibrary.com/images/SingularityisNear_Chapter1.pdf) 和 [Hanson](https://spectrum.ieee.org/economics-of-the-singularity) 说的那个奇点相比，这个概念要窄一些。它不要求机器比我们聪明，只要求机器把点子变成能用的软件，比我们决定下一步做什么还快。而它也许正是第一份证据，说明一场更普遍的奇点正在成形。

接下来会怎样？这要看我们每一个人。

![Figure 5](../figures/fig-05.png)

*Figure 5. A prompt, waiting for input*

*图 5. 一个命令行提示符，光标停在那里，等你输入（原图无图注）*
