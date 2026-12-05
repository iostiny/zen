<!-- part: 03-papercuts-and-conclusion | sections: 7-13 -->

# 7 持续进化：让 Agent 自己给自己提 Bug（Continuous Improvement and Agents Filing Their Own Bugs）

一个 Skill 随时可能因为一千种理由突然失灵：底层模型升级改了读指令的习惯、某个命令行工具换了参数名、或者运行底座改了执行逻辑。

关键在于：**Agent 自己其实清清楚楚什么时候某个 Skill、工具或流程不好使了。** 当它为了按你的要求干活，硬生生跟一个莫名其妙的报错搏斗了 100 轮，它心里门儿清——它亲眼看见帮助文档里写着的参数被工具拒收、命令明明报错却返回退出码 `0`，或者本该命中结果的查询莫名其妙返回空值。

Agent 有时确实能靠绕路把活糊弄过去，但代价是白白烧掉一大把 Token 和宝贵的上下文。我们发现，只要全员挂载一个常驻 Skill，让 Agent 把自己亲身碰到的摩擦和 Bug 直接上报出来，就能瞬间启动一只极其强劲的**自进化飞轮**。

**问题发现（Problem Discovery）**

我们把每一份这类报告叫做一条 **papercut（体验毛刺）**。Agent 通过常驻技能 `log-papercut` 提交报告——因为默认全局可见，任何 Agent 撞墙时不用人催就会主动立项上报。这不仅造福未来的会话，甚至能当场帮到正在踩坑的本次会话：Agent 知道环境有时确实会出幺蛾子，学会察觉自己正在原地打转，甚至能顺手查一查以前其他 Agent 是怎么绕过同一个坑的。

每份报告都会结构化写清：Agent 试图做什么、原本预期什么、实际发生了什么，以及它认为该怎么修。所有报告汇聚到同一张大盘里，按 Skill 自动归类。

![Figure 15](../figures/fig-15.png)

*Figure 15. The parts of a papercut: structured fields (text, kind, ref, signature, blocked, agent) plus an actionable report detailing what the agent tried, expected, observed, worked around, and recommends fixing.*

*图 15. 一份 `papercut` 故障报告的完整结构：上方记录精炼故障特征字段，下方还原“试图做什么 → 跑了什么命令 → 预期是什么 → 实际发生了什么 → 临时绕法 → 修复建议”，直接喂给维护者。*

**问题闭环（Problem Resolution）**

一条 `papercut` 进入流水线后，会经历**归类聚类 → 分诊立项 → 根因分析 → 生成修复 → 跑评测验证 → 人工审批**。修复发上线后，系统还会持续监控线上指标、确认没有引发回归，才会最终关单。

![Figure 16](../figures/fig-16.jpg)

*Figure 16. From papercut to released fix: 01 Capture → 02 Promote (human) → 03 Case and baseline → 04 Fix and review (human) → 05 Rerun on merged version → 06 Close (reopens automatically if a matching papercut regresses).*

*图 16. 从毛刺上报到发布修复的六步闭环：Agent 会话内捕获 → 人工一键升级立项 → Agent 写用例测基线 → Agent 提修复 PR、负责人评审合入 → 合并后重跑验证 → 关单（若后续再次捕获同类毛刺则自动重开）。*

短短三个月，Agent 们就自己提交了**数千条** `papercut`，其中数百条已经完成修复，大幅提升了工作流稳定性与 Token 效率。下面挑几条挺有意思的真实修复案例：

- 提 PR 的 Skill 把 commit message 写进了同一个共享临时文件，导致两个并发会话把彼此的 PR 说明给改乱了；
- 某个部署 Skill 教 Agent 传“秒级时间戳”，可后端 API 实际要的是“毫秒级”；
- 某个配置查询 Skill 在请求的 key 不存在时，竟然不报错，而是静默返回了另一条毫不相干的属性；
- 某个 PR Skill 在一个压根没配 CI 的仓库里傻等 CI 检查，反复撞 404 直到超时。

**人类反馈信号（Human Signals）**

除了 Agent 自己的体感，我们在会话之外同样引入了人类评审信号。在 Uber 的自动化软件维护工厂 **Fawkes** 里，代码维护 Skill 会自动提 PR；只要某个 PR 收到了人工修改评论、经历了反复打磨，或者直接被拒，我们就会立刻把这些信号反哺回去优化生成它的 Skill，并把被拦截的 PR 直接沉淀进 Eval 评测集。这套打法已经被我们复制到了公司各个业务线和 Agent 平台上。

---

# 8 结语（Conclusion）

Skill 真正把“白纸黑字的文字”转化成了“可执行、可验收的行动与结果”。随着调用量暴涨、基础模型持续跃迁，我们的重心正从“怎么把 Skill 写出来”，全面转向**“如何守住 Skill 的质量与做好评测”**。眼下依然悬而未决的硬骨头，是如何评测那些**运行频率极低、但一旦出错后果极重、又极难客观裁定**的高风险工作流。顺着这个方向，我们正持续重注轨迹与调用链（trace）分析、结构化人工标注，以及智能技能路由。

---

# 9 要点速览（TL;DR）

- **一套格式、一座仓库，通吃所有 Agent。** 同一份 Skill 既能在工程师笔记本上的 Claude Code™、OpenAI Codex™、OpenCode™ 和 Cursor® 里跑，也能在公司所有云端托管 Agent 里跑；统一命令行工具 `aifx` 接管全端身份、技能分发与 MCP 连接。
- **Skill 面向全员，不只是工程师的玩具。** 工程师拿它做根因分析和实验解读，非研发团队同样拿它拉业务指标、起草评审文档、帮客户经理回复商户工单。
- **先写 `spec`。** 用 `spec.md` 钉死 Skill 的目标产出及支持的 Agent 与模型；创作工具 Skill Workshop 据此编译出 `SKILL.md` 与测试 Prompt，确保模型和工具换代时技能不失效。
- **有时少即是多。** 同一批真实 Prompt 跑“开 Skill / 关 Skill”消融盲评——模型变强后，一部分老 Skill 必须瘦身甚至光荣退役。
- **从真实 Trace 里迭代 Skill。** 作者翻看自己会话里 Skill 真实翻车的地方，把每一次失败直接转化成一条永久测试用例。
- **让 Agent 自己给自己提 Bug。** 只要撞上失效参数、过时文档或静默报错，Agent 就会自动提交一份结构化的 *papercut* 报告，直达对应责任人。

---

# 10 下一步方向（What's Next?）

下面这些方向，是我们接下来正全力攻坚的重点：

- **给 Skill 跑 A/B 测试。** 我们打算大规模对 Skill 内容做 A/B 实验，从而像发布核心线上服务一样，给关键 Skill 做金丝雀灰度（canary）。
- **按模型家族分别编译 Skill。** 随着各家大模型的提示词偏好逐渐分化，我们发现不同措辞与篇幅的 `SKILL.md` 在不同模型家族上的表现差异明显。
- **采集并深度挖掘 Skill 运行 Trace。** 按 Eval 维度为海量会话建立索引，记录用户原始意图、执行过程、踩过哪些坑、最终成没成，从中提炼“哪里该修”以及“哪些神级最佳实践值得推广给更多人”。
- **主动推荐 Skill。** 不再等用户自己搜，直接精准提示“你当下就该用这几个 Skill”。
- **统一任务路由器（Task Router）。** 无论用户想干什么，只需向同一个入口开口，由路由器自动匹配最合适的 Agent、Skill 与上下文。

---

# 11 致谢与商标声明（Acknowledgments）

这项成果凝聚了 AIFX、Developer Platform、Michelangelo、uReview、Fawkes、Minion、Cortana、Agentic XP 与 Conan AI 团队，以及 Uber 内部数百位编写并维护市场 Skill 的工程师的共同心血。

*封面图致谢：由 ChatGPT 生成。*

*Anthropic® 为 Anthropic PBC 注册商标；Claude Code™ 与 Claude® 为 Anthropic, PBC 商标。*

*Cloudflare® 为 Cloudflare, Inc. 注册商标。*

*Cursor® 为 Anysphere, Inc. 注册商标。*

*Git 及 Git 徽标为 Software Freedom Conservancy, Inc.（Git 项目在美国及其他国家/地区的依托机构）的注册商标或商标。*

*Linear 为 Linear Orbit, Inc. 注册商标。*

*OpenCode™ 为 Anomaly Innovations, Inc. 商标。*

*OpenAI®、OpenAI Codex™ 及其徽标为 OpenAI® 注册商标。*

*Slack® 为 Slack Technologies, Inc. 注册商标及服务标志。*

*其余所有产品名称、徽标及品牌均归其各自所有者所有。*

---

# 12 参考文献（References）

1. Shyam Sankar 接受 Ben Thompson 访谈，*Stratechery*，2026 年 10 月 29 日。

---

# 13 作者简介（Written By）

- [**Andrew Mager**](https://x.com/Mager)：Uber Frontier Tech Labs 主任工程师（Staff Engineer），负责打造 Software Factory Playbook 与 Uber Skill 平台，助力产品团队借助 spec 驱动、Agent 执行的开发模式加速交付。
- [**Jason Varbedian**](https://x.com/JasonVarbedian)：Uber Mobility Applied AI 工程师，专注于 Agent 工作流、评测体系（evals）以及以 Agent 为核心的产品交付。
- [**Uday Kiran Medisetty**](https://x.com/udaykiran)：Uber 副总裁、杰出工程师（VP, Distinguished Engineer），主导全公司工程效能演进（涵盖 Agent 编程、AI 调试、代码评审与大规模重构），并联合牵头塑造 Uber 架构、工程文化与标准的公司级技术社区。

官方博客原文：[uber.com/us/en/blog/optimizing-ubers-agent-skills](https://www.uber.com/us/en/blog/optimizing-ubers-agent-skills/)
