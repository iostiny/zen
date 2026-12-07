<!-- part: 03-good-tests-good-results | sections: 3 -->

# 3 好测试，才出好结果（Good tests, good results.）

一路跑下来我们摸透了一个理儿：给 Agent 配上一条反馈硬核的验证通路，局面立竿见影地不一样。把你的验证层当成一套正经系统来养——让它站在待审改动够不着的地方，拿你真在乎的线上 bug 去考它，每次漏了网就把教训写成规则免得踩第二遍坑，再定期修剪这些规则，让它们始终跑得值当。

把这些都做到位，你的活儿就彻底变了样：不再是埋头肉眼审每一份 diff，而是定义清楚什么才算「做完（done）」，再盯着验证吐出来的证据拍板——这也正是你能同时开起一大群 Claude 并行干活的底气所在。

![Figure 2](../figures/fig-02.png)

*Figure 2. Pangram AI-detection badge showing "Fully Human-Written" (AI 0%, AI-assisted 0%, Human 100%) — "Analysis by Pangram suggests that this text was written by a human."*

*图 2. Pangram 文本检测徽章，显示「Fully Human-Written（纯人类撰写）」（AI 0% · AI 辅助 0% · 人类 100%）——「Pangram 分析表明，本文由人类撰写。」*
