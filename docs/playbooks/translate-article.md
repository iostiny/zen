# 剧本：把一篇英文文章做成「译文 · Bilingual」双语精读页

输入：一个文章链接。输出：`<slug>/` 子目录上线 + 首页卡片 + README 一行 + 一个 commit 推到 `origin main`。
一次只做一篇。现有 6 篇（agent-ambition … uber-skill-evals）都是照这套做的，拿不准格式就去看它们。

## 翻译约定（iostiny 明确要求）

- **中文要符合中国人的思考方式**：按中文的语序和说法重组句子，不逐字硬译；读起来像中文作者写的。
- **风格要口语、有中文的劲儿**，和已有几篇保持一致：可以用中文的俗语和说法来意译（如「像保姆一样喂活」），但不添原文没有的事实和观点。2026-12 试译对比过，iostiny 选的是这种风格，不要贴着原文的克制直译。
- **中英对照**：页面左中右英逐段对齐，所以译稿的段落必须和原文一一对应，不合并、不拆分、不删段。
- **图一律用原图**，不改画成列表或表格；图下先放英文图注，再放中文图注。
- **英中夹注**：中文译名会丢掉英文多义性或语感的地方，把关键英文词括注在旁，如「运行手册（runbook）」；英文惯用语保留原样并附短释义。同一节首次出现带英文，之后只在语义变化或易混处再带，不要括得太密。
- 代码、命令、文件名、人名、产品名、论文题名、参考文献条目保持英文。
- 不写「规格」，一律保留英文 specification。
- 带箭头的关键流程链保留英文原文，如 `Build → Run → Measure → Evaluate → Improve`。

## 步骤

### 0. 查重、定 slug

- 在 `README.md` 和 `tools/build_bilingual.py` 的 `CONFIGS`（`source_url`）里查这篇是否已做过；做过就停。
- slug：kebab-case，2–3 个英文词，名词性，如 `assume-entropy`、`uber-skill-evals`。
- 特辑编号 = 首页现有最大 `特辑 № NN` + 1。

### 1. 抓原文和配图

- X / Twitter 长文：`python3 tools/fetch_x_article.py <链接> <slug>`。正文按块写成纯文本（路径打印在最后，中间产物，不进仓库），封面和全部配图按出现顺序下载到 `<slug>/zh/figures/`（`cover.*`、`fig-01.*` …；动图另存同号 `.mp4`）。
- 其他网站：`curl` 取 HTML，自己把正文转成 `original.md`（保留加粗、斜体、链接；去掉链接上的 `?ref=` 等跟踪参数；页眉、导航、订阅框不要）。图片按同样的命名下载到同一个目录；站点提供多种尺寸时取约 1200–1400px 宽的那档，不取 2000px 以上的原图。
- 抓不到全文（付费墙、登录墙、只是一条短推文）就停下报告，不凭摘要翻译。

### 2. 看图

每张图都打开看一遍，弄清它画的是什么，后面写图注用。动图看缩略图。

### 3. 写原文、译稿，合并完整中文版

**`<slug>/original.md`**（英文原文，格式固定，生成脚本按它解析）：

```markdown
# <英文标题>

**By <作者>** (@<handle>)
Published: YYYY-MM-DD
Source: <原文链接>

![Cover](zh/figures/cover.jpg)

---

<引言段落……>

## <第一节标题>

<段落……>

![Figure 1](zh/figures/fig-01.png)
```

**`<slug>/zh/parts/NN-<名字>.md`**（分段译稿，**真源**，以后改译文只改这里）：按节切成 3–5 份，每份首行写 `<!-- part: NN-<名字> | sections: a-b -->`。
- `00-frontmatter.md`：`# <中文标题>`、英文标题加粗、`**<作者>著**`、发布日期与原文链接、封面图加中英图注、`# 引言（…）`、`# 目录（Contents）`。
- 正文每节：`# N 中文节名（English Section Name）`，节与节之间用 `---` 分隔。
- 图在 parts 里写 `../figures/`：

```markdown
![Figure 1](../figures/fig-01.png)

*Figure 1. <英文图注>*

*图 1. <中文图注>*
```

对齐规则（违反了生成脚本会直接报错，报错信息会列出两边的段落类型）：
- 英文按 `## ` 分节，中文按 `# ` 分节；英文第一个 `## ` 之前的引言对应中文的 `# 引言`。中文的标题页和 `# 目录` 由脚本自动跳过。
- 每节内的段落、列表、引用块、图要一一对应。中文的 `## ` 小标题本身算一段，英文那边要有对应的一段。
- Prompt 模板之类用 `>` 引用块，不用 ``` 代码块（脚本不认）。

**合并**：`python3 tools/merge_parts.py <slug> <中文标题去掉空格和标点>-完整中文版.md`（去掉 part 注释，`../figures/` 改成 `figures/`，各份之间加 `---`；出现「规格」会拒绝合并）。完整中文版是生成物，不手改。

### 4. 生成页面，更新首页和 README

1. 在 `tools/build_bilingual.py` 末尾的 `CONFIGS` 里追加一项，照最近一篇抄结构：`slug`、`zh_file`、`zh_title`、`en_title`、`author`、`issue_no`、`pub_date`、`source_url`、`meta_desc`（一句话概括）、`lede_html`（导语，1–2 处 `<strong>`）、`normalize: lambda en, zh: None`、`toc_anchors`（{节序号: (锚点 id, 编号, 四字以内短名)}，挑 5–6 个节）、`ornament_after`（在哪几节后放 ◆ 装饰线，2–3 处）。非 X 来源再加 `source_bar_label` 和 `source_colophon_label`（如 `"博客原文"`），不加就显示「X 原文」。
2. `python3 tools/build_bilingual.py <slug>`，必须打印 `Built …` 且不报错。
3. 首页 `index.html`：在「译文 · Bilingual」分区末尾照 № 14 的样子加一张 `.issue` 卡（编号、作者 · 双语、中文标题、英文标题 · 年份、一句 pull-quote、`N 节 · <主题> · 中英对照`）。
4. `README.md`「译文 · Bilingual」列表末尾加一行。

### 5. 自检，提交，推送

- 打开 `<slug>/index.html` 看一眼：图都显示、动图会动、四种阅读模式能切换。
- `git status --short` 只应有 `<slug>/`、`index.html`、`README.md`、`tools/build_bilingual.py`；出现别的改动不要卷进来。
- 精确提交并推送（`AGENTS.md` 的硬性规则）：

```sh
git add -- <slug> index.html README.md tools/build_bilingual.py
git commit -m "特辑 № NN · 译文分区：新增 <作者> <主题> 双语精读页" -- <slug> index.html README.md tools/build_bilingual.py
git push origin main
```

- 汇报：线上地址 `https://zen.iottiny.top/<slug>/`、commit 号、节数与图数。
