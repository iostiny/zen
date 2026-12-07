<!-- part: 03-anatomy-and-walkthrough | sections: 6-7 -->

# 6 解剖一座 AI 软件工厂（Anatomy of an AI Software Factory）

一座 AI 软件工厂由八个部件组成。每一件都严丝合缝地对应现实产线上的一个工位，而且在 Claude Code 里，每一件都是一份纯文本文件。

![Figure 9](../figures/fig-09.png)

*Figure 9. Mapping table of "The eight parts of an AI software factory" across factory floor, AI software factory, and Claude Code: (1) Customer order → Intake (`issue + "factory" label`), (2) Kanban board → Work ledger (`factory/tickets/*.md`), (3) Engineering drawing → Spec before any code (`spec-writer` agent), (4) Work cell → Isolated station (`one worktree per builder`), (5) Line worker → Builder (`builder agent, fresh context`), (6) Quality inspector (highlighted) → Independent inspection (`evaluator, no edit tools`), (7) Andon cord → Gates and the stop cord (`builder-gate.sh + approver`), (8) Process engineer → Measure and improve (`runs/*.json + kaizen.md`).*

*图 9. AI 软件工厂八大部件三栏对照表：从厂房车间到软件工厂再到 Claude Code 实现——接单口、工单台账、动代码前先写 spec、独立工位、干净上下文的构建 Agent、高亮强调的独立质检（只读无编辑权限）、安灯拉绳与闸门、以及运行记录与持续改善台账。底部一句点明核心：写代码的绝不给自己打分，单这一条规矩就撑起了产出的可信度。*

摊开成一个项目，整座工厂就装在下面这棵小小的目录树里。

```plaintext
ai-software-factory/
├── CLAUDE.md                       # 每个 Agent 必读的项目规则
├── .claude/settings.json           # 权限配置与 worktree 根目录
├── plugins/factory/                # 工厂本体，打包成 Claude Code 插件
│   ├── agents/
│   │   ├── spec-writer.md          # 写工单说明（work order）
│   │   ├── builder.md              # 在独立 worktree 里干活
│   │   ├── evaluator.md            # 只读验收官
│   │   └── approver.md             # 拍板合并或升级人工
│   ├── skills/
│   │   ├── run/SKILL.md            # 产线工段长，/factory:run
│   │   ├── init/SKILL.md           # 把工厂装进你的仓库
│   │   └── board, approve, reject, add
│   ├── hooks/
│   │   ├── hooks.json              # 挂载下面两道钩子
│   │   ├── check-edit.sh           # 每次改完文件立刻跑一遍检查
│   │   └── builder-gate.sh         # 构建 Agent 想收工时卡一道门
│   ├── bin/factory                 # 把 CLI 挂进 Claude 的 PATH
│   └── scripts/
│       ├── cli.ts                  # 所有确定性步骤
│       └── listen-issues.sh        # 监听 GitHub Issue 自动接单
└── factory/
    ├── config.json                 # 命令清单、编辑检查、升级规则
    ├── tickets/                    # 共享台账，一单一份文件
    ├── specs/                      # 工单说明（work orders）
    ├── runs/                       # 运行记录与开销
    ├── evidence/                   # 验收官采回来的截图证据
    └── kaizen.md                   # 针对工厂自身的改进记录
```

工厂本体以 Claude Code 插件的形式交付，而每个接入的项目只在 **`factory/`** 目录下保存自己的状态。这么一拆，你随时可以清零台账而不动工厂，也可以升级工厂而不丢历史记录。

整条线的工段长（line supervisor），就是一条叫 **`/factory:run`** 的 skill。它负责把每张工单从上一站推到下一站，能并行的就并行拉起 Agent，但它自己从不亲手写一行产品代码。

## 1. 接单口：活怎么进来（Intake, where work enters）

每张工单就是 `factory/tickets/` 里的一个 Markdown 文件，既可以手写，也可以由监听器从打了 `factory` 标签的 GitHub Issue 自动生成。根本不用人去敲提示词，活自己就进了产线。

## 2. 台账：大家共看的一块进度看板（The ledger, a shared board of what is in progress）

每份工单文件都带着状态字段，从 `ready` 一路挪到 `merged`，活脱脱一张看板卡片。整条线上只有工段长有权改状态，所以并行干活的 Agent 绝不会抢着改看板把账搞乱。

## 3. 派工单：动代码前先把 spec 写死（The work order, a spec written before any code）

`spec-writer` Agent 会把每张工单拆成 3 到 6 条验收标准，而且每条都写死用哪个测试或哪张截图来作证。要是工单本身含糊不清，它绝不瞎猜，直接举手叫人来拍板。

## 4. 独立工位：一人一份代码副本（Isolated stations, one checkout per agent）

每个 builder 都在自己专属的 git worktree 里开工——独立目录、独立分支——哪怕两个 builder 同时改同一个文件，彼此也看不见对方改到一半的烂摊子。把这事配妥，在 builder 定义里只需要一行配置。

```markdown
---
name: builder
description: Implements exactly one factory ticket from its spec inside its own git worktree...
isolation: worktree
tools: Read, Edit, Write, Bash, Glob, Grep
model: sonnet
---
```

## 5. 构建员：一单开一个全新会话（Builders, one ticket per fresh session）

一个 builder 专心实现一份 spec，顺手补齐覆盖验收标准的测试、跑过检查再提交。要是被打回返工，也会另起一个全新的 builder 会话——通过 git 接手上一轮留下的代码，再把验收官的挑刺意见塞进提示词里。

## 6. 独立验收：写代码的绝不给自己打分（Independent inspection, where the builder never grades its own work）

另一个独立的 `evaluator` Agent 从没见过构建过程，它自己去重跑测试、给跑起来的应用截图，拿亲手采来的证据逐条核对验收标准。它手里压根没有编辑工具，所以只管挑毛病、上报问题，绝不可能偷偷替人擦屁股。

## 7. 闸门、安灯拉绳与合并队列（Gates, the stop cord and the merge queue）

两道钩子（hooks）充当产线的安灯拉绳（一拉就能叫停整条线）。`check-edit.sh` 会在每次编辑完立刻跑一遍快速类型检查——第一次试跑时，它就当场抓到一个 builder 导入了两个自己还没写的函数；`builder-gate.sh` 则在检查没过或代码还没提交时拦住 builder 不让它收工，同时设了重试上限，防止它陷进死循环。

验收过了之后，轮到 `approver` Agent 拍板：这笔改动是可以自动合并，还是必须交给真人看。凡是碰了数据库结构（schema）、工厂自身配置或依赖项的改动，一律硬性转交人工，没得商量。

![Figure 10](../figures/fig-10.png)

*Figure 10. "Gates and the stop cord": two stop mechanisms protect `main` — stop cord 1 (`builder-gate.sh`) blocks a builder from finishing if checks fail or work is uncommitted (with a retry cap so it escalates instead of looping forever), and stop cord 2 (`approver`) either merges or escalates to a person (database schema, factory config, and dependencies always require a human with no override).*

*图 10. 「闸门与安灯拉绳」两道防线：第一道是 `builder-gate.sh` 钩子，检查失败或改动未提交就打回 builder，并设上限防死循环；第二道是 `approver` 审批官，拍板自动合并还是转交人工——碰了数据库 schema、工厂配置或依赖项的改动一律锁死走人工，审批官无权放行。*

获批的改动会排进一条**合并队列（merge queue）**，一次只合一条分支，并在合完后的代码上把检查整个重跑一遍，全绿了才真正提交。这种绝不能看心情发挥的活，全写死在确定性脚本——也就是 factory CLI 里，你在命令行里照样可以直接用 **`npm run factory --`** 调它。

这样一来，工厂里该确定的部分永远稳稳当当，压根不指望大语言模型临时发挥。

## 8. 度量与改善产线本身（Measurement and improvement of the line itself）

每张工单跑完，都会在 `factory/runs/` 留下一份运行记录，耗时、构建轮次、验收结论、最终结局一笔一笔记得清清楚楚。工厂自身暴露的毛病则记进 `factory/kaizen.md`——改一次 Agent 的作业指导书，后面排队的每一张工单都能直接受益。

八大部件全摊开了，想看清它们怎么咬合着转起来，最直截了当的办法就是跟着一张真实工单从头走到尾。

---

# 7 跟着一张真实工单走完全程（Following One Ticket Through the Line）

下面这张，是工厂在仓库自带的演示应用 Paper Tracker 上首次试跑时的真实工单。我特意把这个应用做得很简单，好让你把心思全放在看懂工厂怎么运转上，不用花精力琢磨业务代码。

工单 T-002 要加的功能很简单：一个边打字边筛选列表的搜索框。

![Figure 11](../figures/fig-11.png)

*Figure 11. "One ticket through the line": end-to-end flow from GitHub issue labeled `"factory"` → Spec writer → Builder (in its own worktree, gated by checks) → Evaluator (on FAIL, feedback goes to a fresh builder session; on PASS, moves on) → Approver → Merge queue → `main` (posting a comment on the issue), with hard human-review rules and `factory/runs/T-001.json` run records.*

*图 11. 一张工单的产线全旅程：从打上 `"factory"` 标签的 GitHub Issue 进场，依次经过 Spec writer、独立 worktree 里的 Builder（卡着检查闸门）、Evaluator（不通过就打回全新 builder 会话返工，通过则放行）、Approver、合并队列，最后落入 `main` 并回帖通知；下方标出不可绕过的人工红线与 JSON 运行台账。*

**1.** 工单本身是 `factory/tickets/` 里的一份 Markdown 文件，手写或由监听器抓带 **factory** 标签的 GitHub Issue 生成都行。这一轮我敲了 `/factory:run 3`，一口气拎起了 T-002 和另外两张工单。

```markdown
---
id: T-002
title: Search papers by title or author
status: ready
priority: 2
---

## Request

在列表上方加一个搜索框，用户边输入边按论文标题或作者实时过滤，不区分大小写。
```

**2.** `spec-writer` 读完这张工单、`CLAUDE.md` 和现有代码，写出 `factory/specs/T-002.md`。它拟了六条验收标准，下面挑两条看，每条后面都挂着对应的检查手段：

```markdown
2. 输入 `dao` 时恰好显示 3 篇论文。其中 Mamba 只能通过作者字段
   "Gu and Dao" 匹配命中。（check: e2e test）
6. 在 1280px 和 390px 两种宽度、浅色和深色两套主题下，搜索框均显示在
   列表上方，按 Tab 切入焦点时带有清晰焦点环。（check: screenshot）
```

**3.** builder 在自己的独立 worktree 里开工，旁边另外两个 builder 也在并行干活。它把搜索框、实时过滤和空状态全写好了，补了五条 Playwright 端到端测试，跑完检查并提交。这是它汇报收工时的结尾：

```markdown
TICKET: T-002
TESTS: e2e/search.spec.ts (5 条测试覆盖标准 1-5) | check: pass | e2e: pass (35/35)
NOTES: 标准 6（截图验收）只验了一半。[...] 我没有肉眼核对 Tab 焦点环。
```

下面是它改完前后的对比效果。

![Figure 12](../figures/fig-12.jpg)

*Figure 12. Before-and-after demo video of T-002 on Paper Tracker: left ("Before T-002: scroll and scan") requires scrolling through all 40 papers manually; right ("After T-002: type to filter") narrows the list instantly as you type `flash` into the new search box.*

*图 12. T-002 改动前后对比动图：左侧改动前只能在 40 篇论文里手动滚屏翻找，右侧加上搜索框后，敲下 `flash` 瞬间筛出 2 篇 FlashAttention 论文。*

**4.** 验收官压根不信 builder 的自述报告。它亲自跑到 builder 的 worktree 里把两套测试重跑了一遍，截了四张图，还自己动手写了个小脚本去模拟按 Tab 键切进搜索框——把 builder 留下的那块空白给补严实了。

```json
{
  "ticket": "T-002",
  "verdict": "PASS",
  "checks": { "check": "pass", "e2e": "pass" },
  "criteria": [
    { "n": 6, "met": true, "evidence": "两种宽度与两套主题下按 Tab 均可聚焦到搜索框，计算样式 outline 为 '2px solid' 且使用 --focus 主题色。" }
  ]
}
```

**5.** 接下来 `approver` 跑一遍升级检查。8 个文件、171 行改动，一条硬红线都没踩中，于是它审完 diff 自己拍了板。

```json
{
  "ticket": "T-002",
  "decision": "MERGE",
  "reason": "升级检查全部通过；改动仅限前端搜索框，严守 spec 边界，未涉及存储数据、安全逻辑或服务端。"
}
```

**6.** 因为几分钟前 T-011 刚合进去，合并队列先把 T-002 合到最新代码上，对着合并后的整份代码重跑一遍检查，确认没冲突没翻车才落盘提交。

```plaintext
$ npm run factory -- merge T-002 worktree-agent-ad561de7bc404e381
{"id":"T-002","result":"merged","branch":"worktree-agent-ad561de7bc404e381"}
```

每一步全都留档在 `factory/runs/T-002.json` 里。从写 spec 到合入主干一共花了 9 分钟，下面就是最终落进 `main` 的真实效果。

![Figure 13](../figures/fig-13.jpg)

*Figure 13. Demo video of the merged T-002 feature live on `main`: typing `dao` into the Paper Tracker search box filters the 40-paper library down to the exact 3 matching papers — including Mamba matched via its authors "Gu and Dao" — and switches cleanly across sidebar views.*

*图 13. 合入 `main` 后的实机演示动图：在搜索框输入 `dao`，40 篇论文精准筛出 3 篇（其中 Mamba 正是通过作者「Gu and Dao」命中），与左侧阅读状态切换顺畅联动。*
