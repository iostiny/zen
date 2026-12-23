#!/usr/bin/env python3
"""Generate self-contained karesansui bilingual HTML pages for zen.iottiny.top.

用法：python3 tools/build_bilingual.py [slug ...]   不带参数则重建全部译文页。
每篇的配置在文件末尾的 CONFIGS 里；新增一篇就往里追加一项。流程见 docs/playbooks/translate-article.md。
"""

import html
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def extract_footnotes(text):
    footnotes = {}
    kept = []
    for ln in text.splitlines():
        m = re.match(r"^\[\^(\d+)\]:\s*(.*)$", ln.strip())
        if m:
            footnotes[m.group(1)] = m.group(2)
        else:
            kept.append(ln)
    return "\n".join(kept), footnotes


def parse_sections(text, is_zh=False):
    text, footnotes = extract_footnotes(text)
    lines = text.splitlines()
    sections = []
    cur_sec = {"title": "INTRO", "blocks": []}
    cur = []
    mode = None

    def flush():
        nonlocal cur, mode
        if cur:
            cur_sec["blocks"].append((mode, "\n".join(cur)))
            cur, mode = [], None

    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if s.startswith("```"):
            flush()
            lang = s[3:].strip()
            code_lines = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            if i < len(lines):
                i += 1
            cur_sec["blocks"].append(("code", (lang, "\n".join(code_lines))))
            continue
        if s.startswith("<!--") or s == "---":
            flush()
            i += 1
            continue
        if not s:
            flush()
            i += 1
            continue
        if not is_zh and s.startswith("### "):
            flush()
            cur_sec["blocks"].append(("subh", s[4:].strip()))
            i += 1
            continue
        if (is_zh and s.startswith("# ")) or (not is_zh and s.startswith("## ")):
            flush()
            if cur_sec["blocks"] or cur_sec["title"] != "INTRO":
                sections.append(cur_sec)
            cur_sec = {"title": s.lstrip("# ").strip(), "blocks": []}
            i += 1
            continue
        if not is_zh and s.startswith("# "):
            flush()
            i += 1
            continue
        if is_zh and s.startswith("## "):
            flush()
            cur_sec["blocks"].append(("subh", s[3:].strip()))
            i += 1
            continue
        if s.startswith("!["):
            flush()
            fig = [s]
            if is_zh:
                j = i + 1
                while j < len(lines):
                    t = lines[j].strip()
                    if not t:
                        j += 1
                        continue
                    if (
                        t.startswith("*Figure ")
                        or t.startswith("*图 ")
                        or t.startswith("*Cover.")
                        or t.startswith("*封面图")
                    ):
                        fig.append(t)
                        j += 1
                    else:
                        break
                i = j
            else:
                i += 1
            cur_sec["blocks"].append(("img", "\n".join(fig)))
            continue
        if s.startswith(">"):
            if mode != "quote":
                flush()
                mode = "quote"
            cur.append(s[1:].lstrip())
        elif re.match(r"^-\s+", s):
            if mode != "ul":
                flush()
                mode = "ul"
            cur.append(s)
        elif re.match(r"^\d+\.\s+", s):
            if mode != "ol":
                flush()
                mode = "ol"
            cur.append(s)
        else:
            if mode != "p":
                flush()
                mode = "p"
            cur.append(s)
        i += 1
    flush()
    sections.append(cur_sec)
    return sections, footnotes


def inline_md(text, is_zh=False):
    """Convert inline markdown (links, bold, italic, code, footnotes) safely to HTML."""
    # Placeholders for links & code
    tokens = []

    def stash(html_str):
        key = f"\x00TOK{len(tokens)}\x00"
        tokens.append(html_str)
        return key

    # Links [label](url)
    def repl_link(m):
        label = inline_md(m.group(1), is_zh=is_zh)
        url = html.escape(m.group(2), quote=True)
        return stash(f'<a href="{url}" target="_blank" rel="noopener">{label}</a>')

    text = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", repl_link, text)

    # Inline code `...` -> serif styled span (no monospace per zen AGENTS.md)
    def repl_code(m):
        inner = html.escape(m.group(1))
        return stash(f'<span class="term-code">{inner}</span>')

    text = re.sub(r"`([^`]+)`", repl_code, text)

    # Footnote refs [^1]
    def repl_fn(m):
        num = m.group(1)
        return stash(f'<sup class="fn-ref"><a href="#fn-{num}" title="查看译注 {num}">[{num}]</a></sup>')

    text = re.sub(r"\[\^(\d+)\]", repl_fn, text)

    # Escape remaining HTML
    text = html.escape(text)

    # Bold + Italic ***...***
    text = re.sub(r"\*\*\*([^*]+)\*\*\*", r"<strong><em>\1</em></strong>", text)
    # Bold **...**
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    # Italic *...*
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)

    for idx, val in enumerate(tokens):
        text = text.replace(f"\x00TOK{idx}\x00", val)
    return text


def render_block_html(btype, content, is_zh=False):
    if btype == "p":
        parts = [inline_md(p, is_zh=is_zh) for p in content.split("\n\n")]
        return "".join(f"<p>{p}</p>" for p in parts)
    if btype == "subh":
        return f'<h3 class="sub-heading">{inline_md(content, is_zh=is_zh)}</h3>'
    if btype == "quote":
        raw_lines = content.splitlines()
        # Preserve blank lines as paragraph breaks inside blockquotes (great for multi-paragraph prompts)
        non_empty = [ln for ln in raw_lines if ln.strip()]
        attr = None
        if len(non_empty) >= 2 and (non_empty[-1].startswith("–") or non_empty[-1].startswith("——")):
            attr = inline_md(non_empty[-1], is_zh=is_zh)
            # drop last non-empty line from raw_lines
            for k in range(len(raw_lines) - 1, -1, -1):
                if raw_lines[k].strip():
                    raw_lines = raw_lines[:k]
                    break
        paras = []
        buf = []
        for ln in raw_lines:
            if not ln.strip():
                if buf:
                    paras.append("<br>".join(buf))
                    buf = []
            else:
                lead = "&nbsp;&nbsp;" if ln.startswith("  ") else ""
                buf.append(lead + inline_md(ln.strip(), is_zh=is_zh))
        if buf:
            paras.append("<br>".join(buf))
        body = "".join(f"<p>{p}</p>" for p in paras)
        if attr:
            return f"<blockquote>{body}<cite>{attr}</cite></blockquote>"
        return f"<blockquote>{body}</blockquote>"
    if btype == "ul":
        items = []
        for ln in content.splitlines():
            m = re.match(r"^-\s+(.*)$", ln.strip())
            if m:
                items.append(f"<li>{inline_md(m.group(1), is_zh=is_zh)}</li>")
        return "<ul>" + "".join(items) + "</ul>"
    if btype == "ol":
        items = []
        start_num = None
        for ln in content.splitlines():
            m = re.match(r"^(\d+)\.\s+(.*)$", ln.strip())
            if m:
                if start_num is None:
                    start_num = int(m.group(1))
                items.append(f"<li>{inline_md(m.group(2), is_zh=is_zh)}</li>")
        start_attr = f' start="{start_num}"' if start_num and start_num != 1 else ""
        return f"<ol{start_attr}>" + "".join(items) + "</ol>"
    if btype == "code":
        lang, body = content
        lang_attr = f' data-lang="{html.escape(lang, quote=True)}"' if lang else ""
        return f'<pre class="code-block"{lang_attr}><code>{html.escape(body)}</code></pre>'
    if btype == "mixed":
        # content is list of (t, c)
        return "".join(render_block_html(t, c, is_zh=is_zh) for t, c in content)
    raise ValueError(f"Unknown block type: {btype}")


def render_figure_html(zh_img_block, base_dir=None):
    lines = [ln.strip() for ln in zh_img_block.splitlines() if ln.strip()]
    m = re.match(r"!\[([^\]]*)\]\(([^)]+)\)", lines[0])
    alt = html.escape(m.group(1))
    src = m.group(2)
    if src.startswith("figures/"):
        src = "./zh/" + src
    elif src.startswith("../figures/"):
        src = "./zh/figures/" + src[len("../figures/"):]
    cap_en = ""
    cap_zh = ""
    for ln in lines[1:]:
        clean = ln.strip("*").strip()
        if clean.startswith("Figure ") or clean.startswith("Cover."):
            cap_en = inline_md(clean, is_zh=False)
        elif clean.startswith("图 ") or clean.startswith("封面图"):
            cap_zh = inline_md(clean, is_zh=True)
    cap_html = ""
    if cap_en or cap_zh:
        cap_html = "<figcaption>"
        if cap_en:
            cap_html += f'<span class="cap-en">{cap_en}</span>'
        if cap_zh:
            cap_html += f'<span class="cap-zh">{cap_zh}</span>'
        cap_html += "</figcaption>"

    # If a sibling .mp4 exists for a .jpg preview, render an inline looping video
    mp4_rel = re.sub(r"\.jpg$", ".mp4", src)
    if base_dir and src.endswith(".jpg") and os.path.isfile(os.path.join(base_dir, mp4_rel)):
        media_html = (
            f'<video autoplay loop muted playsinline controls poster="{html.escape(src, quote=True)}" aria-label="{alt}">'
            f'<source src="{html.escape(mp4_rel, quote=True)}" type="video/mp4">'
            f'<img src="{html.escape(src, quote=True)}" alt="{alt}">'
            f"</video>"
        )
    else:
        media_html = f'<img src="{html.escape(src, quote=True)}" alt="{alt}" loading="lazy">'

    return f'<figure class="bi-figure">{media_html}{cap_html}</figure>'


def normalize_agent_ambition(en_secs, zh_secs):
    # Section 11: merge ZH ('p', 'ul') at indices 1,2 into one mixed block to match EN single paragraph
    z11 = zh_secs[11]["blocks"]
    assert z11[1][0] == "p" and z11[2][0] == "ul"
    z11[1:3] = [("mixed", [z11[1], z11[2]])]


def normalize_fix_your_life(en_secs, zh_secs):
    # Section 5 (V):
    # 1) Merge chain line (`Goal...`) into preceding p
    z5 = zh_secs[5]["blocks"]
    for idx, (t, c) in enumerate(z5):
        if t == "p" and c.startswith("`Goal"):
            z5[idx - 1 : idx + 1] = [("mixed", [z5[idx - 1], (t, c)])]
            break
    # 2) EN has 3 consecutive short paragraphs ("Goals determine...", "Goals determine...", "You can try...")
    #    where ZH has a 3-item ul -> merge EN those 3 paragraphs into one mixed block
    e5 = en_secs[5]["blocks"]
    for idx, (t, c) in enumerate(e5):
        if t == "p" and c.startswith("Goals determine how you see the world."):
            e5[idx : idx + 3] = [("mixed", e5[idx : idx + 3])]
            break

    # Section 6 (VI):
    # 1) Merge chain line (`Dissonance...`) into preceding p
    z6 = zh_secs[6]["blocks"]
    for idx, (t, c) in enumerate(z6):
        if t == "p" and c.startswith("`Dissonance"):
            z6[idx - 1 : idx + 1] = [("mixed", [z6[idx - 1], (t, c)])]
            break
    # 2) Merge "整套协议按一天里的三个时段编排：" + following ul into one mixed block
    for idx, (t, c) in enumerate(z6):
        if t == "p" and c.startswith("整套协议按一天里的三个时段编排"):
            assert z6[idx + 1][0] == "ul"
            z6[idx : idx + 2] = [("mixed", [z6[idx], z6[idx + 1]])]
            break
    # 3) Convert EN Part 1/2/3 bold paragraphs to subh to align visually with ZH subh
    e6 = en_secs[6]["blocks"]
    for idx, (t, c) in enumerate(e6):
        if t == "p" and c.startswith("**Part ") and c.endswith("**"):
            e6[idx] = ("subh", c.strip("*"))

    # Section 7 (VII):
    # EN has 6 separate short paragraphs ("Your vision is how you **win**." ... "Your constraints are the **rules**.")
    # ZH has a 6-item ul -> merge EN those 6 paragraphs into one mixed block
    e7 = en_secs[7]["blocks"]
    for idx, (t, c) in enumerate(e7):
        if t == "p" and c.startswith("Your vision is how you"):
            e7[idx : idx + 6] = [("mixed", e7[idx : idx + 6])]
            break


CSS_TEMPLATE = """\
:root {
  --paper:       #ece8df;
  --paper-light: #f4f1e8;
  --paper-card:  #f2eee5;
  --ink:         #1f1f1f;
  --ink-deep:    #0e0e0e;
  --ink-soft:    #5e5a52;
  --ink-faint:   #8d8a82;
  --rule:        #bab5a8;
  --rule-soft:   #d4d0c4;
  --accent:      #5e7548;
  --accent-soft: #8aa370;
  --ember:       #a08856;
}

* { box-sizing: border-box; margin: 0; padding: 0; }
html { scroll-behavior: smooth; }

body {
  font-family: 'Noto Serif SC', 'Cormorant Garamond', Georgia, 'Songti SC', serif;
  background: var(--paper);
  color: var(--ink);
  line-height: 1.85;
  font-size: 16px;
  padding: 36px 28px 64px;
  max-width: 1120px;
  margin: 0 auto;
  background-image: radial-gradient(rgba(30, 30, 30, 0.05) 1px, transparent 1px);
  background-size: 22px 22px;
  -webkit-font-smoothing: antialiased;
}

/* ========== Masthead 报头 ========== */
.masthead {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 24px;
  padding: 20px 0 18px;
  border-top: 3px double var(--ink-deep);
  border-bottom: 1px solid var(--ink-deep);
  position: relative;
  margin-bottom: 24px;
}
.masthead::after {
  content: '';
  position: absolute;
  bottom: -5px; left: 0; right: 0;
  height: 1px;
  background: var(--ink-deep);
}
.masthead-left h1 {
  font-family: 'Noto Serif SC', serif;
  font-size: 2.55rem;
  font-weight: 900;
  color: var(--ink-deep);
  letter-spacing: 1.5px;
  line-height: 1.15;
}
.masthead-left .latin {
  font-family: 'Cormorant Garamond', serif;
  font-style: italic;
  font-size: 1.12rem;
  color: var(--ink-soft);
  margin-top: 6px;
  letter-spacing: 0.3px;
}
.masthead-right {
  text-align: right;
  font-family: 'Cormorant Garamond', serif;
  color: var(--ink-soft);
  font-size: 0.95rem;
  letter-spacing: 0.5px;
  white-space: nowrap;
}
.masthead-right .vol { font-style: italic; font-size: 1rem; color: var(--accent); }
.masthead-right .by { color: var(--ink); margin-top: 4px; font-weight: 500; }
.masthead-right .by a {
  color: var(--ink);
  text-decoration: none;
  border-bottom: 1px dotted var(--ink-faint);
  transition: color 0.15s, border-color 0.15s;
}
.masthead-right .by a:hover { color: var(--accent); border-bottom-color: var(--accent); }
.masthead-right .date { color: var(--ink-faint); margin-top: 2px; font-size: 0.85rem; }

/* ========== Sticky Reading Mode Bar ========== */
.reading-bar {
  position: sticky;
  top: 12px;
  z-index: 20;
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12px 20px;
  padding: 10px 18px;
  margin-bottom: 36px;
  background: rgba(242, 238, 229, 0.88);
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
  border: 1px solid var(--rule-soft);
}
.mode-tabs {
  display: flex;
  align-items: center;
  gap: 6px;
  flex-wrap: wrap;
}
.mode-label {
  font-family: 'Cormorant Garamond', serif;
  font-style: italic;
  font-size: 0.9rem;
  color: var(--ink-faint);
  margin-right: 6px;
}
.mode-btn {
  appearance: none;
  background: transparent;
  border: none;
  border-bottom: 2px solid transparent;
  padding: 4px 10px;
  font-family: 'Noto Serif SC', serif;
  font-size: 0.88rem;
  color: var(--ink-soft);
  cursor: pointer;
  letter-spacing: 0.5px;
  transition: color 0.15s, border-color 0.15s;
}
.mode-btn:hover { color: var(--ink-deep); }
.mode-btn.active {
  color: var(--accent);
  font-weight: 600;
  border-bottom-color: var(--accent);
}
.bar-links {
  display: flex;
  align-items: center;
  gap: 14px;
  font-family: 'Cormorant Garamond', 'Noto Serif SC', serif;
  font-size: 0.9rem;
  color: var(--ink-soft);
}
.bar-links a {
  color: var(--ink-soft);
  text-decoration: none;
  border-bottom: 1px dotted var(--ink-faint);
  transition: color 0.15s, border-color 0.15s;
}
.bar-links a:hover { color: var(--accent); border-bottom-color: var(--accent); }
.bar-links .sep { color: var(--rule); }

/* ========== Cover & Lede ========== */
.cover-wrap {
  margin: 0 auto 40px;
  max-width: 820px;
  text-align: center;
}
.cover-wrap img {
  display: block;
  width: 100%;
  height: auto;
  border: 1px solid var(--rule-soft);
  background: var(--paper-card);
  padding: 8px;
  cursor: zoom-in;
}
.cover-wrap figcaption {
  margin-top: 10px;
  font-size: 0.88rem;
  color: var(--ink-soft);
  line-height: 1.65;
}
.cover-wrap .cap-en {
  display: block;
  font-family: 'Cormorant Garamond', serif;
  font-style: italic;
  font-size: 0.96rem;
  color: var(--ink-faint);
}
.cover-wrap .cap-zh { display: block; margin-top: 2px; }

.lede {
  max-width: 740px;
  margin: 24px auto 48px;
  text-align: center;
  font-family: 'Noto Serif SC', serif;
  font-size: 1.06rem;
  color: var(--ink-soft);
  line-height: 1.95;
  font-style: italic;
  padding: 0 24px;
}
.lede::before, .lede::after {
  content: '';
  display: block;
  width: 60px; height: 1px;
  background: var(--rule);
  margin: 14px auto;
}
.lede strong {
  color: var(--ink-deep);
  font-style: normal;
  font-weight: 600;
  text-emphasis: filled var(--accent);
  text-emphasis-position: under;
  -webkit-text-emphasis: filled var(--accent);
  -webkit-text-emphasis-position: under;
}

/* ========== Section 章节 ========== */
.section {
  margin-bottom: 64px;
  scroll-margin-top: 76px;
}
.section-header {
  display: flex;
  align-items: baseline;
  flex-wrap: wrap;
  gap: 8px 14px;
  padding: 0 4px 10px;
  border-bottom: 2px solid var(--ink-deep);
  margin-bottom: 26px;
  position: relative;
}
.section-header::after {
  content: '';
  position: absolute;
  bottom: -5px; left: 0; right: 0;
  height: 1px;
  background: var(--ink-deep);
}
.section-num {
  font-family: 'Cormorant Garamond', serif;
  font-style: italic;
  font-weight: 500;
  font-size: 1.45rem;
  color: var(--accent);
  letter-spacing: 1px;
}
.section-name {
  font-family: 'Noto Serif SC', serif;
  font-weight: 700;
  font-size: 1.55rem;
  color: var(--ink-deep);
  letter-spacing: 1px;
  line-height: 1.35;
}
.section-latin {
  font-family: 'Cormorant Garamond', serif;
  font-style: italic;
  font-weight: 400;
  font-size: 1.08rem;
  color: var(--ink-soft);
  letter-spacing: 0.3px;
}

/* ========== Bilingual Content Rows ========== */
.bi-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 0;
  padding: 12px 14px;
  margin: 0 -14px 6px;
  border-radius: 2px;
  transition: background-color 0.16s ease;
}
.bi-row:hover { background: rgba(242, 238, 229, 0.72); }

.bi-zh {
  min-width: 0;
  padding-right: 28px;
  border-right: 1px dashed var(--rule-soft);
  font-size: 0.98rem;
  line-height: 1.9;
  color: var(--ink);
}
.bi-en {
  min-width: 0;
  padding-left: 28px;
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-size: 1.1rem;
  line-height: 1.72;
  color: var(--ink-soft);
  transition: color 0.16s ease;
}
.bi-row:hover .bi-en { color: var(--ink); }

.bi-zh p, .bi-en p { margin-bottom: 10px; }
.bi-zh p:last-child, .bi-en p:last-child { margin-bottom: 0; }

/* 着重号仅用于中文 strong，英文保留传统衬线加粗 */
.bi-zh strong {
  color: var(--ink-deep);
  font-weight: 600;
  text-emphasis: filled var(--accent);
  text-emphasis-position: under;
  -webkit-text-emphasis: filled var(--accent);
  -webkit-text-emphasis-position: under;
}
.bi-en strong {
  color: var(--ink-deep);
  font-weight: 700;
}
.bi-zh em { font-style: italic; color: var(--ink-soft); }
.bi-en em { font-style: italic; }

.bi-zh a, .bi-en a {
  color: var(--accent);
  text-decoration: none;
  border-bottom: 1px dotted var(--accent-soft);
  transition: color 0.15s, border-color 0.15s;
}
.bi-zh a:hover, .bi-en a:hover { color: var(--ember); border-bottom-color: var(--ember); }

.term-code {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-style: italic;
  font-weight: 600;
  color: var(--accent);
  padding: 0 2px;
  border-bottom: 1px solid var(--rule-soft);
}

.sub-heading {
  font-family: 'Noto Serif SC', serif;
  font-weight: 700;
  font-size: 1.12rem;
  color: var(--ink-deep);
  padding: 10px 0 6px;
  border-bottom: 1px solid var(--rule);
  margin-top: 12px;
}
.bi-en .sub-heading {
  font-family: 'Cormorant Garamond', serif;
  font-size: 1.22rem;
  font-weight: 700;
  color: var(--ink-deep);
}

.bi-zh ul, .bi-zh ol, .bi-en ul, .bi-en ol {
  padding-left: 22px;
  margin: 6px 0;
}
.bi-zh li, .bi-en li { margin-bottom: 8px; }
.bi-zh li:last-child, .bi-en li:last-child { margin-bottom: 0; }
.bi-zh li::marker, .bi-en li::marker { color: var(--accent); }

.bi-zh blockquote, .bi-en blockquote {
  border-left: 2px solid var(--accent-soft);
  padding: 6px 0 6px 18px;
  color: var(--ink-soft);
  font-style: italic;
}
.bi-zh blockquote cite, .bi-en blockquote cite {
  display: block;
  margin-top: 8px;
  font-style: normal;
  font-size: 0.9rem;
  color: var(--ink-faint);
}

.code-block {
  background: var(--paper-card);
  border: 1px solid var(--rule-soft);
  border-left: 2px solid var(--accent-soft);
  border-radius: 2px;
  padding: 12px 14px;
  margin: 4px 0;
  overflow-x: auto;
  font-family: ui-monospace, 'SFMono-Regular', Menlo, Monaco, Consolas, monospace;
  font-size: 0.82rem;
  line-height: 1.65;
  color: var(--ink);
  white-space: pre;
}
.code-block code { font-family: inherit; }
.bi-code-single {
  margin: 14px auto 18px;
  max-width: 820px;
}
body[data-mode="stack"] .bi-code-single { max-width: 760px; }
body[data-mode="zh"] .bi-code-single,
body[data-mode="en"] .bi-code-single { max-width: 740px; }

.fn-ref a {
  font-family: 'Cormorant Garamond', serif;
  font-size: 0.82rem;
  color: var(--accent);
  border-bottom: none;
  margin-left: 2px;
}

/* ========== Figures 原图装裱 ========== */
.bi-figure {
  margin: 26px auto 30px;
  max-width: 820px;
  background: var(--paper-card);
  border: 1px solid var(--rule-soft);
  padding: 16px 18px 14px;
  text-align: center;
}
.bi-figure img,
.bi-figure video {
  display: block;
  max-width: 100%;
  height: auto;
  margin: 0 auto;
}
.bi-figure img { cursor: zoom-in; }
.bi-figure figcaption {
  margin-top: 12px;
  padding-top: 10px;
  border-top: 1px dashed var(--rule-soft);
  text-align: left;
  font-size: 0.88rem;
  color: var(--ink-soft);
  line-height: 1.7;
}
.bi-figure .cap-en {
  display: block;
  font-family: 'Cormorant Garamond', serif;
  font-style: italic;
  font-size: 0.98rem;
  color: var(--ink-soft);
  margin-bottom: 4px;
}
.bi-figure .cap-zh {
  display: block;
  font-family: 'Noto Serif SC', serif;
  color: var(--ink);
}

/* ========== Mode Switching States ========== */
body[data-mode="stack"] .bi-row {
  grid-template-columns: 1fr;
  max-width: 760px;
  margin: 0 auto 14px;
  padding: 14px 18px;
  background: rgba(242, 238, 229, 0.45);
  border: 1px solid transparent;
}
body[data-mode="stack"] .bi-row:hover {
  background: var(--paper-card);
  border-color: var(--rule-soft);
}
body[data-mode="stack"] .bi-zh {
  padding-right: 0;
  border-right: none;
  padding-bottom: 10px;
}
body[data-mode="stack"] .bi-en {
  padding-left: 14px;
  border-left: 2px solid var(--rule-soft);
  font-size: 1.05rem;
}

body[data-mode="zh"] .bi-row {
  grid-template-columns: 1fr;
  max-width: 740px;
  margin: 0 auto 6px;
  padding: 8px 12px;
}
body[data-mode="zh"] .bi-zh {
  padding-right: 0;
  border-right: none;
  font-size: 1.02rem;
  line-height: 1.95;
}
body[data-mode="zh"] .bi-en { display: none; }
body[data-mode="zh"] .section-header,
body[data-mode="zh"] .footnotes { max-width: 740px; margin-left: auto; margin-right: auto; }
body[data-mode="zh"] .bi-figure { max-width: 740px; }

body[data-mode="en"] .bi-row {
  grid-template-columns: 1fr;
  max-width: 740px;
  margin: 0 auto 6px;
  padding: 8px 12px;
}
body[data-mode="en"] .bi-zh { display: none; }
body[data-mode="en"] .bi-en {
  padding-left: 0;
  color: var(--ink);
  font-size: 1.2rem;
  line-height: 1.8;
}
body[data-mode="en"] .section-header,
body[data-mode="en"] .footnotes { max-width: 740px; margin-left: auto; margin-right: auto; }
body[data-mode="en"] .section-name { display: none; }
body[data-mode="en"] .section-latin { font-size: 1.55rem; color: var(--ink-deep); font-style: normal; font-weight: 600; }
body[data-mode="en"] .bi-figure { max-width: 740px; }

/* ========== Footnotes ========== */
.footnotes {
  margin-top: 36px;
  padding-top: 18px;
  border-top: 1px dashed var(--rule);
  font-size: 0.88rem;
  color: var(--ink-soft);
  line-height: 1.8;
}
.footnotes-title {
  font-family: 'Cormorant Garamond', 'Noto Serif SC', serif;
  font-style: italic;
  color: var(--accent);
  margin-bottom: 8px;
  font-size: 0.95rem;
}
.footnotes p { margin-bottom: 6px; }
.footnotes a {
  color: var(--accent);
  text-decoration: none;
  border-bottom: 1px dotted var(--accent-soft);
}

/* ========== Ornament 章节间分隔 ========== */
.ornament {
  margin: 0 auto 52px;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 14px;
  color: var(--rule);
  font-family: 'Cormorant Garamond', serif;
  font-style: italic;
}
.ornament::before, .ornament::after {
  content: '';
  width: 96px;
  height: 1px;
  background: var(--rule);
}
.ornament span { font-size: 1.15rem; color: var(--accent); }

/* ========== TOC 浮动锚 ========== */
.toc {
  position: fixed;
  top: 50%;
  right: 16px;
  transform: translateY(-50%);
  display: flex;
  flex-direction: column;
  gap: 14px;
  z-index: 15;
  padding: 14px 10px;
  background: rgba(246, 241, 231, 0.78);
  backdrop-filter: blur(6px);
  border: 1px solid var(--rule-soft);
  border-radius: 2px;
}
.toc a {
  font-family: 'Noto Serif SC', serif;
  font-size: 0.82rem;
  color: var(--ink-faint);
  text-decoration: none;
  text-align: center;
  letter-spacing: 1px;
  transition: color 0.15s;
  writing-mode: vertical-rl;
  text-orientation: upright;
}
.toc a:hover { color: var(--accent); }
.toc a .num {
  font-family: 'Cormorant Garamond', serif;
  font-style: italic;
  font-size: 0.75rem;
  color: var(--accent);
  writing-mode: horizontal-tb;
  display: block;
  margin-bottom: 4px;
}

/* ========== Lightbox 原图放大 ========== */
.lightbox {
  position: fixed;
  inset: 0;
  z-index: 100;
  display: none;
  align-items: center;
  justify-content: center;
  padding: 28px;
  background: rgba(20, 19, 17, 0.88);
  cursor: zoom-out;
}
.lightbox.open { display: flex; }
.lightbox img {
  max-width: 94vw;
  max-height: 90vh;
  background: var(--paper-light);
  padding: 8px;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5);
}

/* ========== Colophon ========== */
.colophon {
  margin-top: 56px;
  padding-top: 22px;
  border-top: 3px double var(--ink-deep);
  font-family: 'Cormorant Garamond', 'Noto Serif SC', serif;
  font-size: 0.88rem;
  color: var(--ink-faint);
  text-align: center;
  letter-spacing: 1px;
  line-height: 1.9;
}
.colophon a {
  color: var(--ink-soft);
  text-decoration: none;
  border-bottom: 1px dotted var(--ink-faint);
  transition: color 0.15s, border-color 0.15s;
}
.colophon a:hover { color: var(--accent); border-bottom-color: var(--accent); }
.colophon .sep { margin: 0 8px; color: var(--rule); }

/* ========== Responsive ========== */
@media (max-width: 1260px) {
  .toc { display: none; }
}
@media (max-width: 860px) {
  body { padding: 24px 16px 48px; background-size: 18px 18px; }
  .masthead { flex-direction: column; align-items: flex-start; gap: 10px; padding: 16px 0 14px; }
  .masthead-right { text-align: left; }
  .masthead-left h1 { font-size: 1.95rem; letter-spacing: 1px; }
  .bi-row {
    grid-template-columns: 1fr;
    margin: 0 0 14px;
    padding: 12px 14px;
    background: rgba(242, 238, 229, 0.48);
  }
  .bi-zh { padding-right: 0; border-right: none; padding-bottom: 10px; }
  .bi-en { padding-left: 12px; border-left: 2px solid var(--rule-soft); font-size: 1.04rem; }
  .section-name { font-size: 1.32rem; }
  .reading-bar { top: 8px; padding: 8px 12px; }
  .mode-label { display: none; }
}

@media print {
  body { background: white; padding: 0; max-width: 100%; }
  .reading-bar, .toc, .lightbox { display: none !important; }
  .bi-figure { break-inside: avoid; }
}
"""

JS_TEMPLATE = """\
(function () {
  var STORAGE_KEY = 'zen-bilingual-mode';
  var btns = document.querySelectorAll('.mode-btn');

  function setMode(mode) {
    if (!['side', 'stack', 'zh', 'en'].includes(mode)) mode = 'side';
    document.body.setAttribute('data-mode', mode);
    btns.forEach(function (b) {
      b.classList.toggle('active', b.getAttribute('data-target') === mode);
    });
    try { localStorage.setItem(STORAGE_KEY, mode); } catch (e) {}
  }

  btns.forEach(function (b) {
    b.addEventListener('click', function () {
      setMode(b.getAttribute('data-target'));
    });
  });

  var saved = null;
  try { saved = localStorage.getItem(STORAGE_KEY); } catch (e) {}
  setMode(saved || 'side');

  // Keyboard shortcuts 1-4
  document.addEventListener('keydown', function (e) {
    if (e.target && /INPUT|TEXTAREA/.test(e.target.tagName)) return;
    if (e.key === '1') setMode('side');
    if (e.key === '2') setMode('stack');
    if (e.key === '3') setMode('zh');
    if (e.key === '4') setMode('en');
    if (e.key === 'Escape') closeLightbox();
  });

  // Lightbox for figures
  var lb = document.getElementById('lightbox');
  var lbImg = document.getElementById('lightbox-img');
  function closeLightbox() { lb.classList.remove('open'); }
  document.querySelectorAll('.bi-figure img, .cover-wrap img').forEach(function (img) {
    img.addEventListener('click', function () {
      lbImg.src = img.src;
      lbImg.alt = img.alt;
      lb.classList.add('open');
    });
  });
  lb.addEventListener('click', closeLightbox);
})();
"""


def split_zh_heading(zh_title):
    """Extract (num_label, zh_name, en_name) from headings like '1 蒸汽机与电动机（The engine...）'."""
    m = re.match(r"^([0-9IVX]+)[　\s]+([^（]+?)(?:（(.+)）)?$", zh_title)
    if m:
        num = m.group(1)
        zh_name = m.group(2).strip()
        en_name = (m.group(3) or "").strip()
        return num, zh_name, en_name
    m2 = re.match(r"^([^（]+?)(?:（(.+)）)?$", zh_title)
    if m2:
        return "", m2.group(1).strip(), (m2.group(2) or "").strip()
    return "", zh_title, ""


def build_article(cfg):
    base = os.path.join(ROOT, cfg["slug"])
    en_secs, _ = parse_sections(open(os.path.join(base, "original.md"), encoding="utf-8").read(), False)
    zh_secs_raw, footnotes = parse_sections(
        open(os.path.join(base, "zh", cfg["zh_file"]), encoding="utf-8").read(), True
    )

    # Extract cover block from zh_secs_raw[0]
    cover_re = re.compile(r"cover\.(?:jpg|jpeg|png|webp)\b")
    cover_block = None
    for b in zh_secs_raw[0]["blocks"]:
        if b[0] == "img" and cover_re.search(b[1]):
            cover_block = b[1]
            break

    # Filter out title page & TOC from zh_secs
    zh_secs = [
        s
        for s in zh_secs_raw
        if not s["title"].startswith("目录")
        and s["title"] != cfg["zh_title"]
    ]
    # Clean meta lines & cover from EN INTRO
    en_secs[0]["blocks"] = [
        b
        for b in en_secs[0]["blocks"]
        if not (isinstance(b[1], str) and (b[1].startswith("**By ") or cover_re.search(b[1])))
    ]

    cfg["normalize"](en_secs, zh_secs)

    assert len(en_secs) == len(zh_secs), f"Section count mismatch: {len(en_secs)} vs {len(zh_secs)}"

    # Render cover
    cover_html = ""
    if cover_block:
        cover_html = render_figure_html(cover_block, base_dir=base).replace('class="bi-figure"', 'class="cover-wrap"')

    # Render sections
    sections_html = []
    toc_map = cfg["toc_anchors"]  # sec_idx -> (id, num, short_label)
    ornament_after = set(cfg.get("ornament_after", []))

    for idx, (es, zs) in enumerate(zip(en_secs, zh_secs)):
        assert len(es["blocks"]) == len(zs["blocks"]), (
            f"{cfg['slug']} sec[{idx}] mismatch: EN={len(es['blocks'])} vs ZH={len(zs['blocks'])}\n"
            f"EN={[b[0] for b in es['blocks']]}\nZH={[b[0] for b in zs['blocks']]}"
        )

        sec_id = toc_map[idx][0] if idx in toc_map else f"sec-{idx:02d}"
        num_str, zh_name, en_name = split_zh_heading(zs["title"])
        if not en_name and es["title"] != "INTRO":
            en_name = es["title"]

        if idx == 0:
            header_html = (
                f'<div class="section-header">'
                f'<span class="section-num">№ 00</span>'
                f'<h2 class="section-name">{html.escape(zh_name)}</h2>'
                f'<span class="section-latin">{html.escape(en_name or "Overview")}</span>'
                f"</div>"
            )
        else:
            if num_str.isdigit():
                num_disp = f"№ {int(num_str):02d}"
            elif num_str:
                num_disp = f"№ {num_str}"
            else:
                num_disp = "◆"
            header_html = (
                f'<div class="section-header">'
                f'<span class="section-num">{html.escape(num_disp)}</span>'
                f'<h2 class="section-name">{html.escape(zh_name)}</h2>'
                f'<span class="section-latin">{html.escape(en_name)}</span>'
                f"</div>"
            )

        body_parts = []
        for (et, ec), (zt, zc) in zip(es["blocks"], zs["blocks"]):
            if et == "img" and zt == "img":
                body_parts.append(render_figure_html(zc, base_dir=base))
            elif et == "code" and zt == "code" and ec == zc:
                code_h = render_block_html("code", ec, is_zh=False)
                body_parts.append(f'<div class="bi-code-single">{code_h}</div>')
            else:
                zh_h = render_block_html(zt, zc, is_zh=True)
                en_h = render_block_html(et, ec, is_zh=False)
                body_parts.append(
                    f'<div class="bi-row">'
                    f'<div class="bi-zh">{zh_h}</div>'
                    f'<div class="bi-en">{en_h}</div>'
                    f"</div>"
                )

        sections_html.append(
            f'<section class="section" id="{sec_id}">\n'
            f"  {header_html}\n"
            f"  " + "\n  ".join(body_parts) + "\n"
            f"</section>"
        )
        if idx in ornament_after:
            sections_html.append('<div class="ornament" aria-hidden="true"><span>&#9670;</span></div>')

    # Footnotes
    fn_html = ""
    if footnotes:
        items = "".join(
            f'<p id="fn-{k}"><strong>[{k}]</strong> {inline_md(v, is_zh=True)}</p>'
            for k, v in sorted(footnotes.items(), key=lambda x: int(x[0]))
        )
        fn_html = (
            '<aside class="footnotes">'
            '<div class="footnotes-title">译注 &middot; Translator\'s Notes</div>'
            f"{items}"
            "</aside>"
        )

    # TOC HTML
    toc_links = []
    for idx in sorted(toc_map.keys()):
        anchor, num, label = toc_map[idx]
        toc_links.append(f'  <a href="#{anchor}"><span class="num">{num}</span>{label}</a>')
    toc_html = '<nav class="toc" aria-label="章节导航">\n' + "\n".join(toc_links) + "\n</nav>"

    if cfg.get("source_url"):
        bar_source_html = (
            '\n    <span class="sep">&middot;</span>\n'
            f'    <a href="{cfg["source_url"]}" target="_blank" rel="noopener">'
            f'{html.escape(cfg.get("source_bar_label", "X 原文"))} &nearr;</a>'
        )
        colophon_source_html = (
            f'原文作者：{html.escape(cfg["author"])}（'
            f'<a href="{cfg["source_url"]}" target="_blank" rel="noopener">'
            f'{html.escape(cfg.get("source_colophon_label", "X Article 原文"))}</a>）'
        )
    else:
        bar_source_html = ""
        src_note = cfg.get("source_colophon_label", "")
        if src_note:
            colophon_source_html = f'原文作者：{html.escape(cfg["author"])}（{html.escape(src_note)}）'
        else:
            colophon_source_html = f'原文作者：{html.escape(cfg["author"])}'

    page = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(cfg["zh_title"])} · 双语精读 · iostiny / zen</title>
<meta name="description" content="{html.escape(cfg["meta_desc"])}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@400;500;600;700;900&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500&display=swap" rel="stylesheet">
<style>
{CSS_TEMPLATE}
</style>
</head>
<body data-mode="side">

{toc_html}

<!-- ============== Masthead ============== -->
<header class="masthead">
  <div class="masthead-left">
    <h1>{html.escape(cfg["zh_title"])}</h1>
    <div class="latin">{html.escape(cfg["en_title"])} &middot; {html.escape(cfg["author"])}</div>
  </div>
  <div class="masthead-right">
    <div class="vol">特辑 № {cfg["issue_no"]} &middot; 双语精读</div>
    <div class="by"><a href="../">iostiny / zen</a></div>
    <div class="date">{cfg["pub_date"]}</div>
  </div>
</header>

<!-- ============== Reading Mode Bar ============== -->
<div class="reading-bar" role="toolbar" aria-label="阅读模式切换">
  <div class="mode-tabs">
    <span class="mode-label">View</span>
    <button class="mode-btn active" data-target="side" title="快捷键 1">并排对照</button>
    <button class="mode-btn" data-target="stack" title="快捷键 2">上下对照</button>
    <button class="mode-btn" data-target="zh" title="快捷键 3">纯中文</button>
    <button class="mode-btn" data-target="en" title="快捷键 4">纯英文</button>
  </div>
  <div class="bar-links">
    <a href="../">&larr; 返回 zen</a>{bar_source_html}
  </div>
</div>

<!-- ============== Cover & Lede ============== -->
{cover_html}

<p class="lede">
  {cfg["lede_html"]}
</p>

<!-- ============== Main Bilingual Body ============== -->
<main>
{chr(10).join(sections_html)}
{fn_html}
</main>

<!-- ============== Colophon ============== -->
<footer class="colophon">
  {colophon_source_html}
  <span class="sep">&middot;</span>
  双语精读整理于 <a href="../">iostiny / zen</a>
  <br>
  快捷键 <span class="term-code">1</span> 并排 &middot; <span class="term-code">2</span> 上下 &middot; <span class="term-code">3</span> 纯中 &middot; <span class="term-code">4</span> 纯英 &middot; 点击图片可放大
</footer>

<!-- ============== Lightbox ============== -->
<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="图片放大预览">
  <img id="lightbox-img" src="" alt="">
</div>

<script>
{JS_TEMPLATE}
</script>
</body>
</html>
"""

    assert "规格" not in page, f"Forbidden word found in {cfg['slug']}!"
    out_file = os.path.join(base, "index.html")
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(page)
    print(f"Built {out_file} ({len(page):,} bytes, {len(en_secs)} sections)")


CONFIGS = [
    {
        "slug": "agent-ambition",
        "zh_file": "你的野心才是Agent真正的瓶颈-完整中文版.md",
        "zh_title": "你的野心，才是 Agent 真正的瓶颈",
        "en_title": "Your Ambition is your Agent's Bottleneck.",
        "author": "Addy Osmani",
        "issue_no": "09",
        "pub_date": "2026-12-02",
        "source_url": "https://x.com/addyosmani/article/2128026328871952420",
        "meta_desc": "Addy Osmani 长文双语精读：为什么真正限制 Agent 上限的不是模型能力，而是你的野心、验证体系、决策节奏与止损魄力。",
        "lede_html": "新电机装进老厂房，跑出来的还是老结果。真正卡住 <strong>10x 与 100x</strong> 产出的，不是 Agent 能不能写代码，而是你能不能<strong>验得清、拍得板、砍得下</strong>。",
        "normalize": normalize_agent_ambition,
        "toc_anchors": {
            1: ("engine", "01", "破局"),
            4: ("ladder", "02", "阶梯"),
            6: ("ambitions", "03", "四重野心"),
            10: ("constraints", "04", "瓶颈验证"),
            12: ("action", "05", "落地行动"),
        },
        "ornament_after": [5, 9, 11],
    },
    {
        "slug": "fix-your-life",
        "zh_file": "如何用一天彻底重启你的人生-完整中文版.md",
        "zh_title": "如何用一天彻底重启你的人生",
        "en_title": "How to fix your entire life in 1 day",
        "author": "DAN KOE",
        "issue_no": "10",
        "pub_date": "2026-01-12",
        "source_url": "https://x.com/thedankoe/status/2010751592346030461",
        "meta_desc": "Dan Koe 爆款长文双语精读：从身份认同解剖、心智发展九阶段、控制论纠偏，到一整天彻底重启人生的实战协议与人生游戏化框架。",
        "lede_html": "真正的蜕变不在<strong>咬牙自律</strong>，而在重写你的<strong>身份认同与目标滤镜</strong>——用一天深挖潜意识，把人生变成一场令人上瘾的电子游戏。",
        "normalize": normalize_fix_your_life,
        "toc_anchors": {
            1: ("identity", "I", "身份解码"),
            4: ("mind", "IV", "心智控制"),
            6: ("protocol", "VI", "一日协议"),
            7: ("game", "VII", "人生游戏"),
        },
        "ornament_after": [3, 5, 6],
    },
    {
        "slug": "agent-mastery",
        "zh_file": "如何把AIAgent用到炉火纯青-完整中文版.md",
        "zh_title": "如何把 AI Agent 用到炉火纯青",
        "en_title": "How to get dangerously good with AI agents (Claude, Grok Bot, Gemini etc)",
        "author": "GREG ISENBERG",
        "issue_no": "11",
        "pub_date": "2026-12-03",
        "source_url": "https://x.com/gregisenberg/status/2128546860163879229",
        "meta_desc": "Greg Isenberg 实战长文双语精读：从任务简报、外置记忆、技能沉淀、评测自进化、品味主体性，到多 Agent 并行与定时反刍，附全套可抄作业 Prompt。",
        "lede_html": "人人用的都是<strong>同一批模型</strong>，真正拉开差距的，是你在模型外围搭起的一小撮<strong>纯文本文件与验证闭环</strong>——把脑子里的判断写下来，让 Agent 读得到、测得准、日夜进化。",
        "normalize": lambda en, zh: None,
        "toc_anchors": {
            1: ("where", "00", "安家"),
            2: ("brief", "01", "简报记忆"),
            4: ("skills", "03", "技能评测"),
            6: ("taste", "05", "品味主体"),
            7: ("parallel", "06", "并行定时"),
            9: ("shortcut", "◆", "一键捷径"),
        },
        "ornament_after": [3, 5, 8],
    },
    {
        "slug": "articulate-yourself",
        "zh_file": "如何把想法讲得既有深度又有条理-完整中文版.md",
        "zh_title": "如何把想法讲得既有深度又有条理",
        "en_title": "How to articulate yourself intelligently",
        "author": "DAN KOE",
        "issue_no": "12",
        "pub_date": "2026-01-15",
        "source_url": "https://x.com/thedankoe/status/2011827303962329458",
        "meta_desc": "Dan Koe 表达与思考长文双语精读：先攒出 8–10 个反复打磨的内在“金曲精选集”，再用微型故事、金字塔原理、跨领域综合与 8 块思想乐高把想法讲透。",
        "lede_html": "如果思考是一盒散落的拼图，<strong>写作</strong>就是把拼图一块块拼起来的动作——先攒出你的<strong>内在金曲精选集</strong>，再用三套框架把思想磨利。",
        "normalize": lambda en, zh: None,
        "toc_anchors": {
            1: ("greatest-hits", "01", "金曲集"),
            2: ("writing", "02", "写作训练"),
            3: ("micro-story", "03", "微故事"),
            4: ("pyramid", "04", "金字塔"),
            5: ("synthesis", "05", "跨界综合"),
        },
        "ornament_after": [1, 2],
    },
    {
        "slug": "assume-entropy",
        "zh_file": "假定熵增必然发生-完整中文版.md",
        "zh_title": "假定熵增必然发生",
        "en_title": "Assume Entropy.",
        "author": "JA Westenberg",
        "issue_no": "13",
        "pub_date": "2026-11-23",
        "source_url": "https://x.com/jawestenberg/status/2124973478927642760",
        "meta_desc": "JA Westenberg 长文双语精读：衰败才是宇宙的默认状态，人生的大部分其实是维护——从健康、生意、关系到技能与观念，如何用系统、冗余与维护预算对抗熵增。",
        "lede_html": "衰败才是宇宙的默认状态。<strong>维护本身才是人生的正经事</strong>，创造新东西反而是少数例外——与其任由万物同时腐烂，不如提前<strong>为维护留出预算</strong>。",
        "normalize": lambda en, zh: None,
        "toc_anchors": {
            1: ("decay", "01", "衰败常态"),
            4: ("systems", "04", "维护系统"),
            6: ("realms", "06", "生意关系"),
            10: ("embrace", "10", "不自责"),
            11: ("rot", "11", "择项维护"),
            12: ("budget", "12", "维护预算"),
        },
        "ornament_after": [5, 9, 11],
    },
    {
        "slug": "uber-skill-evals",
        "zh_file": "Uber如何评测每月百万次AgentSkill调用-完整中文版.md",
        "zh_title": "Uber 如何评测每月百万次 Agent Skill 调用",
        "en_title": "How Uber Evals 1 Million Agent Skill Invocations a Month",
        "author": "Uber Engineering",
        "issue_no": "14",
        "pub_date": "2026-11-23",
        "source_url": "https://x.com/UberEng/status/2125008806249930999",
        "meta_desc": "Uber Engineering 深度长文双语精读：5,000+ 企业级 Agent Skill、月均百万次调用背后的分层治理、aifx 分发、Skill Workshop、Linter、消融实验、Code Mode 降本与 Agent 自提 papercut 闭环。",
        "lede_html": "当 Skill 从 1 个暴涨到 <strong>5,000+</strong>、月调用突破 <strong>100 万次</strong>，真正的工程挑战不再是“怎么写”，而是<strong>分发、评测、Code Mode 降本与让 Agent 自己给自己提 Bug</strong>。",
        "normalize": lambda en, zh: None,
        "toc_anchors": {
            1: ("what-is-skill", "01", "定义分发"),
            3: ("discovery", "03", "发现度量"),
            5: ("quality", "05", "质量评测"),
            6: ("efficiency", "06", "降本提效"),
            7: ("papercuts", "07", "自提缺陷"),
            9: ("tldr", "09", "速览展望"),
        },
        "ornament_after": [4, 6, 7],
    },
    {
        "slug": "ambition-tutorial",
        "zh_file": "如何变得更有野心给手握模型之人的实操教程-完整中文版.md",
        "zh_title": "如何变得更有野心：给手握模型之人的实操教程",
        "en_title": "How to be more ambitious: A tutorial for humans with models",
        "author": "Felix Rieseberg",
        "issue_no": "15",
        "pub_date": "2026-10-13",
        "source_url": "https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/",
        "source_bar_label": "博客原文",
        "source_colophon_label": "博客原文",
        "meta_desc": "Felix Rieseberg 实操教程双语精读：不止加速，从高度（Altitude）、深度（Depth）、广度（Range）三个维度放大用 AI 的野心，附提示词模板与自我效能感心理学拆解。",
        "lede_html": "“我们还是不够有野心”很容易喊，照着做却无从下手。把 AI 的用法拆成<strong>高度、深度与广度</strong>三个维度，用专家的工具、跨界的队伍和外部裁判，突破你对可能的想象边界。",
        "normalize": lambda en, zh: None,
        "toc_anchors": {
            0: ("overview", "00", "引言"),
            1: ("altitude", "01", "高度"),
            2: ("depth", "02", "深度"),
            3: ("range", "03", "广度"),
            4: ("history", "04", "破限"),
        },
        "ornament_after": [1, 2, 3],
    },
    {
        "slug": "one-free-skill",
        "zh_file": "一种新富人正在浮现一切始于一门免费技能-完整中文版.md",
        "zh_title": "一种新富人正在浮现，一切始于一门免费技能",
        "en_title": "A New Kind Of Rich Is Appearing. It Started With One Free Skill",
        "author": "Zephyr",
        "issue_no": "16",
        "pub_date": "2026-07-05",
        "source_url": "https://x.com/Zephyr_hg/status/2073867860254789703",
        "meta_desc": "Zephyr 长文双语精读：一种单枪匹马却产出堪比整家公司的新富人正在浮现——拆解「把 AI 搭成真干活系统」这门免费技能的底层逻辑，以及文件夹、连接器与例行任务的落地形态。",
        "lede_html": "工具只会越来越便宜，<strong>懂怎么驾驭工具的人</strong>却越来越值钱。把文件夹变成上下文、用连接器伸出手脚、让例行任务自动运转——市场正在按<strong>一家公司</strong>的价码，为搭系统的人买单。",
        "normalize": lambda en, zh: None,
        "toc_anchors": {
            1: ("new-rich", "01", "新富人"),
            2: ("free-skill", "02", "免费技能"),
            3: ("why-pays", "03", "凭何值钱"),
            4: ("still-open", "04", "窗口敞开"),
            5: ("shape-today", "05", "系统形态"),
            6: ("folder", "06", "从文件起"),
        },
        "ornament_after": [2, 4],
    },
    {
        "slug": "ai-app-skills",
        "zh_file": "AI工程技能图谱构建与部署AI应用-完整中文版.md",
        "zh_title": "AI 工程技能图谱：构建与部署 AI 应用",
        "en_title": "AI Engineering Skills Map: Building and Deploying AI Applications",
        "author": "Andrew Ng",
        "issue_no": "17",
        "pub_date": "2026-08-21",
        "source_url": "https://x.com/AndrewYNg/status/2090840747738374568",
        "meta_desc": "Andrew Ng 拆解 AI 工程技能图谱第一支柱「构建与部署 AI 应用」：大语言模型基础、数据锚定、Agent 系统、评测驱动开发、生产运维与机器学习基础六大核心能力。",
        "lede_html": "AI 应用和传统软件最根本的差别，在于<strong>输出没法提前打包票</strong>。真正老道的 AI 工程师，靠六门硬功夫拿一群不那么靠谱的 AI 组件，攒出一套<strong>真靠谱的软件系统</strong>。",
        "normalize": lambda en, zh: None,
        "toc_anchors": {
            1: ("llm-foundations", "01", "模型基础"),
            2: ("grounding-data", "02", "数据锚定"),
            3: ("agentic-systems", "03", "智能体"),
            4: ("eval-driven", "04", "评测驱动"),
            5: ("production-ops", "05", "生产运维"),
            6: ("ml-foundations", "06", "机器学习"),
        },
        "ornament_after": [3, 6],
    },
    {
        "slug": "ai-software-factory",
        "zh_file": "解剖一座AI软件工厂-完整中文版.md",
        "zh_title": "解剖一座 AI 软件工厂",
        "en_title": "Anatomy of an AI Software Factory",
        "author": "Akshay Pachaar",
        "issue_no": "18",
        "pub_date": "2026-12-06",
        "source_url": "https://x.com/akshay_pachaar/status/2129640314420052121",
        "meta_desc": "Akshay Pachaar 长文双语精读：超越单兵编程 Agent，从工位拆解、git worktree 隔离、独立验收官、安灯闸门、合并队列到持续改善，完整解剖可落地的 AI 软件工厂 Claude Code 插件。",
        "lede_html": "AI 软件工厂不是造一个更聪明的 Agent，而是围着普通 Agent 搭起<strong>工位、隔离与独立验收</strong>的产线——写代码的绝不给自己打分，工程师从写每一笔改动转向<strong>设计那条写代码的产线</strong>。",
        "normalize": lambda en, zh: None,
        "toc_anchors": {
            2: ("factory", "02", "何为工厂"),
            4: ("hard-part", "04", "三大难题"),
            6: ("anatomy", "06", "八大部件"),
            7: ("walkthrough", "07", "工单实录"),
            9: ("setup", "09", "装进项目"),
            10: ("takeaway", "10", "核心要点"),
        },
        "ornament_after": [3, 5, 7, 9],
    },
    {
        "slug": "claude-code-verification",
        "zh_file": "ClaudeCode团队如何思考验证-完整中文版.md",
        "zh_title": "Claude Code 团队如何思考验证",
        "en_title": "How the Claude Code team thinks about verification",
        "author": "Addy Osmani",
        "issue_no": "19",
        "pub_date": "2026-11-17",
        "source_url": "https://x.com/addyosmani/status/2122590683055993308",
        "meta_desc": "Addy Osmani 详解 Claude Code 团队的验证哲学：90% 代码由 Claude 撰写评审背后的三大核心测试（端到端、属性、差分），以及 verify skill、39 条 diff 触发清单、观察模式卡口与漏网变规则闭环。",
        "lede_html": "当 90% 的代码都由 Agent 自己写、自己审，真正决定你能同时开起几个 Claude 的，是你的<strong>验证闭环</strong>——把验证层当正经系统来养，你的活儿才能从<strong>逐行看 diff</strong>转向定义「做完」与核查证据。",
        "normalize": lambda en, zh: None,
        "toc_anchors": {
            0: ("overview", "00", "引言"),
            1: ("three-tests", "01", "三种测试"),
            2: ("claude-code", "02", "团队实践"),
            3: ("takeaway", "03", "好测试"),
        },
        "ornament_after": [1, 2],
    },
    {
        "slug": "something-big",
        "zh_file": "大事正在发生-完整中文版.md",
        "zh_title": "大事正在发生",
        "en_title": "Something Big Is Happening",
        "author": "Matt Shumer",
        "issue_no": "20",
        "pub_date": "2026-02-10",
        "source_url": "https://x.com/mattshumer_/status/2021256989876109403",
        "meta_desc": "Matt Shumer 写给圈外亲友的警示长文双语精读：从 GPT-5.3 Codex 与 Opus 4.6 的震感、METR 翻倍曲线、AI 自造下一代，到白领冲击与趁早适应的实操清单。",
        "lede_html": "这就像 2020 年 2 月的前夜。科技圈拉响警报不是在算命，是因为<strong>变天已经先落在了我们头上</strong>——眼下最大的筹码只有两个字：<strong>趁早</strong>。",
        "normalize": lambda en, zh: None,
        "toc_anchors": {
            1: ("happened-first", "01", "先落我头"),
            3: ("how-fast", "03", "狂飙速度"),
            4: ("building-itself", "04", "自造下代"),
            5: ("your-job", "05", "饭碗冲击"),
            6: ("what-to-do", "06", "实操清单"),
            7: ("bigger-picture", "07", "宏大图景"),
        },
        "ornament_after": [2, 4, 6],
    },
    {
        "slug": "critical-thinking",
        "zh_file": "当Agent替你干活如何守住批判性思维-完整中文版.md",
        "zh_title": "当 Agent 替你干活，如何守住批判性思维",
        "en_title": "Critical thinking when agents do the work",
        "author": "Addy Osmani",
        "issue_no": "21",
        "pub_date": "2026-11-03",
        "source_url": "https://x.com/addyosmani/status/2117512471930167377",
        "meta_desc": "Addy Osmani 长文双语精读：当 Agent 产出越来越顺眼、低级错误越来越少，如何避免从认知卸载滑向认知缴械——从六个自问、验证习惯、编排税、意图债到日常校准练习。",
        "lede_html": "模型越强、答案越顺眼，人越容易不知不觉从<strong>认知卸载滑向认知缴械</strong>——干活和大部分审计都能外包，唯独<strong>责任外包不出去</strong>。",
        "normalize": lambda en, zh: None,
        "toc_anchors": {
            1: ("spectrum", "01", "三阶光谱"),
            2: ("questions", "02", "六个自问"),
            3: ("verification", "03", "验证习惯"),
            5: ("quality", "05", "输入意图"),
            6: ("accountability", "06", "兜底担责"),
            8: ("takeaways", "08", "带走清单"),
        },
        "ornament_after": [2, 4, 6],
    },
    {
        "slug": "good-writing",
        "zh_file": "用不用Agent好文章都该这么写-完整中文版.md",
        "zh_title": "用不用 Agent，好文章都该这么写",
        "en_title": "Good writing, with or without an agent",
        "author": "Addy Osmani",
        "issue_no": "22",
        "pub_date": "2026-12-08",
        "source_url": "https://x.com/addyosmani/status/2130198795678015606",
        "meta_desc": "Addy Osmani 写作长文双语精读：AI 可以帮你打磨句式，但好文章的底色永远是「有用、清楚、而且是你的」——从瞄准具体读者、立主张去水词、写具体讲人话、重写搭架子，到亲手落笔与用 Pangram 自检。",
        "lede_html": "模型再强，也替你定不了你是写给谁看的、你到底怎么想。好文章归根结底就三条：<strong>有用、清楚、而且是你的</strong>——偏偏最后这一条，永远得靠<strong>你亲手捏成形</strong>。",
        "normalize": lambda en, zh: None,
        "toc_anchors": {
            0: ("overview", "00", "引言"),
            1: ("useful", "01", "有用"),
            2: ("clear", "02", "清楚"),
            3: ("yours", "03", "是你的"),
            4: ("making-it", "04", "打磨成篇"),
            5: ("on-the-page", "05", "落到纸面"),
        },
        "ornament_after": [0, 3],
    },
    {
        "slug": "game-of-money",
        "zh_file": "如何玩转金钱这场游戏-完整中文版.md",
        "zh_title": "如何玩转金钱这场游戏",
        "en_title": "How to master the game of money",
        "author": "Noah",
        "issue_no": "24",
        "pub_date": "2026-12-08",
        "source_url": "https://x.com/antibearthesis/status/2130369758831034744",
        "meta_desc": "Noah 长文双语精读：不靠预测市场，从自由月数、归零风险、4% 财富集中法则、估值陷阱与波动心理学，落到一年一天的「财富日」与一页纸《操作手册》。",
        "lede_html": "你猜不到哪几个稀罕时刻会真正让你富有，唯一能做的，是确保当它们敲门时<strong>人还在场</strong>——每年抽出一整天「财富日」，写下属于你的一页纸<strong>操作手册</strong>，把一辈子交给复利。",
        "normalize": lambda en, zh: None,
        "toc_anchors": {
            1: ("no-forecast", "01", "无需预测"),
            3: ("get-rich-once", "03", "别归零"),
            4: ("four-percent", "04", "百分之四"),
            6: ("volatility", "06", "扛过波动"),
            8: ("wealth-day", "08", "财富日"),
            9: ("single-life", "◆", "此生一次"),
        },
        "ornament_after": [2, 5, 7, 8],
    },
    {
        "slug": "tesla-productivity-letter",
        "zh_file": "致Tesla全体员工七条效率建议-完整中文版.md",
        "zh_title": "致 Tesla 全体员工：七条效率建议",
        "en_title": "Productivity Recommendations to All Tesla Employees",
        "author": "Elon Musk",
        "issue_no": "25",
        "pub_date": "2018-04-17",
        "source_url": "",
        "source_colophon_label": "Tesla 内部全员信 · 2018-04-17",
        "meta_desc": "Elon Musk 2018 年 4 月 17 日致 Tesla 全体员工的内部效率信双语精读：砍掉大型与高频会议、无价值即离场、禁用缩写黑话、打破指挥链、跨部门直连、以常识取代荒谬规章。",
        "lede_html": "砍掉多余会议、禁用缩写黑话、打破层级指挥链、<strong>永远拿常识当指南</strong>——Elon Musk 写给 Tesla 全员的七条效率铁律，字字冲着<strong>大公司病</strong>开火。",
        "normalize": lambda en, zh: None,
        "toc_anchors": {
            0: ("header", "00", "函头"),
            1: ("recommendations", "01", "七条建议"),
            2: ("closing", "02", "落款寄语"),
            3: ("original", "03", "原信影印"),
        },
        "ornament_after": [1, 2],
    },
    {
        "slug": "new-engineering-problems",
        "zh_file": "留给工程师的新考题-完整中文版.md",
        "zh_title": "留给工程师的新考题",
        "en_title": "The new set of problems for engineers to solve",
        "author": "Katelyn Lesse",
        "issue_no": "26",
        "pub_date": "2026-10-26",
        "source_url": "https://x.com/katelyn_lesse/status/2114542280535318557",
        "meta_desc": "Katelyn Lesse 短文双语精读：当成千上万个常驻 Agent 协同攻关世界级难题，软件工程师面前的四大硬考题——新一代基础设施、身份认证与权限治理、核心软件加固与沙箱隔离、跨 Agent 追踪与紧急熔断。",
        "lede_html": "如果软件工程师不把底层的一批<strong>硬骨头</strong>啃下来，AI 根本兑现不了它本该做出的惊人成果——基础设施、身份授权、安全隔离与<strong>紧急熔断</strong>，这片新战场正敞开着等你上场。",
        "normalize": lambda en, zh: None,
        "toc_anchors": {
            0: ("overview", "00", "引言"),
            1: ("multiagent", "01", "多体浪潮"),
            2: ("problems", "02", "四大难题"),
            3: ("excited", "03", "正该兴奋"),
        },
        "ornament_after": [1, 2],
    },
    {
        "slug": "lost-in-twenties",
        "zh_file": "我三十岁了如果你在二十多岁感到迷茫请读完这篇-完整中文版.md",
        "zh_title": "我三十岁了：如果你在二十多岁感到迷茫，请读完这篇",
        "en_title": "I'm 30. If you feel lost in your 20s, read this",
        "author": "DAN KOE",
        "issue_no": "27",
        "pub_date": "2026-12-13",
        "source_url": "https://x.com/thedankoe/status/2132159151375876178",
        "meta_desc": "Dan Koe 写给二十多岁迷茫者的长文双语精读：拆解为什么“先学后造”从根上就反了、James Marcia 身份认同四象限、心流与创业掌控感、分化与整合四象限，以及一套 30 分钟找到起步方向的无限游戏练习。",
        "lede_html": "「对的那件事」从来不是坐那儿挑出来的，而是<strong>一次次选错、动手去造</strong>撞出来的——在人人不安的变局里，先造点属于自己的东西，才是跳出迷茫、进入<strong>无限游戏</strong>的唯一入口。",
        "normalize": lambda en, zh: None,
        "toc_anchors": {
            0: ("overview", "00", "引言"),
            1: ("build", "I", "先动手造"),
            2: ("flow", "II", "心流意义"),
            3: ("infinite-game", "III", "无限游戏"),
        },
        "ornament_after": [0, 1, 2],
    },
    {
        "slug": "claude-code-apps",
        "zh_file": "我如何用ClaudeCode打造应用-完整中文版.md",
        "zh_title": "我如何用 Claude Code 打造应用",
        "en_title": "How I use Claude Code to build apps",
        "author": "Addy Osmani",
        "issue_no": "28",
        "pub_date": "2026-12-15",
        "source_url": "https://x.com/addyosmani/status/2132737146096353512",
        "meta_desc": "Addy Osmani 实战长文双语精读：以 3D 圣诞滑雪游戏 Shred The Halls 为例，分享用 Claude Code 打造应用的 10 条核心工作法——放大野心、Project 调度、自我验证与 /goal、Artifact 拍板、子 Agent 互怼、TLA+ 扫状态机、云端离机、本地收件箱、上下文压缩与自建工作台。",
        "lede_html": "把野心放大，挑一个你觉得太大的活一口气全交出去，再给 Claude 铺一条<strong>自己验收活计的路子</strong>——每回卡壳，问清楚它缺了什么再补上，下次它就能<strong>不用你插手、自己走得更远</strong>。",
        "normalize": lambda en, zh: None,
        "toc_anchors": {
            1: ("ambition", "01", "放大野心"),
            3: ("verify", "03", "自我验证"),
            5: ("subagents", "05", "互怼排雷"),
            6: ("tla", "06", "状态检验"),
            7: ("cloud", "07", "云端本地"),
            9: ("setup", "09", "压缩定制"),
        },
        "ornament_after": [3, 6, 8, 10],
    },
    {
        "slug": "first-principles",
        "zh_file": "如何用第一性原理解决任何问题-完整中文版.md",
        "zh_title": "如何用第一性原理解决任何问题",
        "en_title": "How to Use First Principles Thinking to Solve Any Problem",
        "author": "图解指南",
        "issue_no": "29",
        "pub_date": "2026-12-15",
        "source_url": "https://drive.google.com/file/d/1eQ8IVMu4n1jgxzu9iurKWq9SM7IHT02Z/view",
        "source_bar_label": "PDF 原文",
        "source_colophon_label": "PDF 原文",
        "meta_desc": "17 节极简图解指南双语精读：从照搬与推理之别、事实与假设、五问法、拆零件、真目标与老黄历，到最低配置、从零重搭、费曼检验、小成本试错、两则实战案例与一页纸拆解清单。",
        "lede_html": "照搬别人的答案，顺手就把人家背后的<strong>错误假设</strong>也抄了过来。把问题剥到只剩几条<strong>铁板钉钉的硬事实</strong>，再从零往上搭出自己的解法——附 17 张原版极简图解与一页纸拆解工具。",
        "normalize": lambda en, zh: None,
        "toc_anchors": {
            1: ("copy-vs-reason", "01", "抄与推"),
            4: ("five-whys", "04", "问到底"),
            7: ("real-limits", "07", "老黄历"),
            9: ("rebuild", "09", "零重搭"),
            13: ("cases", "13", "两案例"),
            16: ("toolkit", "16", "工具箱"),
        },
        "ornament_after": [5, 10, 12, 14],
    },
    {
        "slug": "ai-gold-rush",
        "zh_file": "我们正处在AI淘金热的正中央这是从中发财的实操指南-完整中文版.md",
        "zh_title": "我们正处在 AI 淘金热的正中央，这是从中发财的实操指南",
        "en_title": "We're in the middle of the AI gold rush. Here's how to get rich from it.",
        "author": "Parker",
        "issue_no": "30",
        "pub_date": "2026-12-14",
        "source_url": "https://x.com/DotComParker/status/2132534797230829933",
        "meta_desc": "Parker 实战长文双语精读：从人类赚钱逻辑由卖工时转向攥杠杆、早进场复利、全民基本收入兜底之辨，到 7 条零粉丝卖铲子实操路径（附真人案例、起步步骤、Grok Bot 提示词与 30 天行动表）。",
        "lede_html": "赶上淘金热，你压根不必亲自下井找金子，<strong>去卖铁镐和铁铲</strong>就行——赚钱逻辑正从卖工时切向<strong>攥杠杆</strong>，趁大多数商家还没动手，挑一把铲子、做一个演示、去找头 50 位客户。",
        "normalize": lambda en, zh: None,
        "toc_anchors": {
            1: ("big-shift", "01", "赚钱巨变"),
            2: ("early-win", "02", "先发复利"),
            4: ("playbook", "04", "卖铲手册"),
            5: ("shovels-1", "05", "七条路子"),
            12: ("pick", "12", "怎么挑铲"),
            13: ("first-30-days", "13", "头三十天"),
        },
        "ornament_after": [3, 4, 11, 13],
    },
    {
        "slug": "custom-fillet-solver",
        "zh_file": "我让GPT-63Astra专为单个零件写了一套圆角求解器-完整中文版.md",
        "zh_title": "我让 GPT-6.3 Astra 专为单个零件写了一套圆角求解器",
        "en_title": "I had GPT-6.3 Astra write a custom fillet solver for one part",
        "author": "from the future",
        "issue_no": "31",
        "pub_date": "2026-12-14",
        "source_url": "https://x.com/nk/status/2132542324978966948",
        "meta_desc": "Plasticity 开发者（@nk）深度实验双语精读：对比 SDF 与 Parasolid B-rep 建模短板后，直接让 GPT-6.3 Astra 专为单个变速箱壳体从零写出 8,500 行 C++ 圆角求解器，并反思 Agent 时代的 CAD 架构与定制算法经济学。",
        "lede_html": "从前软件画不出你想要的形状，改设计比改软件便宜得多。如今只为一个变速箱零件，就能让模型从零写出 <strong>8,500 行 C++ 圆角求解器</strong>——我们即将设计出前所未见的新形态，因为我们现在<strong>自己就能改写工具</strong>。",
        "normalize": lambda en, zh: None,
        "toc_anchors": {
            1: ("sdf", "01", "距离场坑"),
            2: ("brep", "02", "边界上限"),
            3: ("solver", "03", "手写求解"),
            4: ("generalize", "04", "泛化实测"),
            6: ("agent-cad", "06", "智能体化"),
            7: ("algorithms", "07", "算法终局"),
        },
        "ornament_after": [2, 4, 6],
    },
    {
        "slug": "superintelligence-arriving",
        "zh_file": "超级智能正在到来-完整中文版.md",
        "zh_title": "超级智能正在到来",
        "en_title": "Superintelligence is Arriving",
        "author": "Alexandr Wang",
        "issue_no": "32",
        "pub_date": "2026-11-22",
        "source_url": "https://x.com/alexandr_wang/status/2124636606959345776",
        "meta_desc": "Alexandr Wang 短文双语精读：从黎曼猜想被证明回看 o3 攻破 AIME 的两年跃迁，指出纯智力早已不再是瓶颈、AI 研究即将全盘自动化，呼吁行业跳出默认路径，拒绝将人类社会移交给 AI。",
        "lede_html": "黎曼猜想被一颗我们尚未理解的异质心智攻克，意味着<strong>纯智力早已不再是瓶颈</strong>——我们绝不该心安理得地把社会<strong>交接给 AI</strong>，而是必须跳出默认路径，守住人类的能动性与主导权。",
        "normalize": lambda en, zh: None,
        "toc_anchors": {
            0: ("essay", "00", "正文"),
        },
        "ornament_after": [],
    },
    {
        "slug": "made-by-mechanical-means",
        "zh_file": "全凭机械之手-完整中文版.md",
        "zh_title": "全凭机械之手",
        "en_title": "Made by mechanical means",
        "author": "Felix Rieseberg",
        "issue_no": "33",
        "pub_date": "2026-09-27",
        "source_url": "https://felixrieseberg.com/made-by-mechanical-means/",
        "source_bar_label": "博客原文",
        "source_colophon_label": "博客原文",
        "meta_desc": "Felix Rieseberg 长文双语精读：不跑本地代码、不提 PR，用一个 Claude Project 调度约 60 个线程，在 Blender 里造出 90 年代记者的房间、复刻 Herzog 的企鹅并从零合成配乐，再谈不读代码如何守住质量，以及机械造物算不算创作。",
        "lede_html": "Blender 不会用，乐理一窍不通，代码也不读——<strong>只管说清想要什么</strong>，约 60 个 Claude 线程在云端把脑海里的房间造了出来。当年摄影也被骂作懒画家的避难所，可这<strong>全凭机械之手</strong>做成的主页，偏偏就是心里想的那个样子。",
        "normalize": lambda en, zh: None,
        "toc_anchors": {
            0: ("overview", "00", "引言"),
            1: ("brainstorm", "01", "找方向"),
            2: ("room", "02", "搭房间"),
            3: ("penguin", "03", "造企鹅"),
            5: ("not-reading", "05", "不读代码"),
            6: ("closing", "06", "心里话"),
        },
        "ornament_after": [2, 4, 5],
    },
    {
        "slug": "software-singularity",
        "zh_file": "我们正在进入软件奇点-完整中文版.md",
        "zh_title": "我们正在进入软件奇点",
        "en_title": "We are entering the software singularity",
        "author": "Boris Cherny",
        "issue_no": "34",
        "pub_date": "2026-12-21",
        "source_url": "https://borischerny.com/ai/2026/12/21/software-singularity.html",
        "source_bar_label": "博客原文",
        "source_colophon_label": "博客原文",
        "meta_desc": "Claude Code 创建者 Boris Cherny 长文双语精读：从机器码、高级语言到提示词，用「摩擦」一条线串起软件编程的三个时代，再谈 Anthropic 内部的提速实况、长期路线图为何作废，以及造软件比规划软件还快的「软件奇点」。",
        "lede_html": "从机器码到高级语言，再到提示词，造软件的<strong>摩擦</strong>一降再降。等到把软件造出来比把它规划出来还快，卡住我们的就不再是代码，而是<strong>想象力</strong>。",
        "normalize": lambda en, zh: None,
        "toc_anchors": {
            0: ("essay", "00", "正文"),
        },
        "ornament_after": [],
    },
    {
        "slug": "stop-selling-software",
        "zh_file": "别再卖软件了-完整中文版.md",
        "zh_title": "别再卖软件了",
        "en_title": "Stop Selling Software",
        "author": "Jacob Eiting",
        "issue_no": "35",
        "pub_date": "2026-12-21",
        "source_url": "https://x.com/jeiting/status/2135076783011815555",
        "meta_desc": "RevenueCat CEO Jacob Eiting 长文双语精读：写代码的成本跌了几个数量级，新 App 井喷，摊到每款 App 头上的消费却在变少。纯软件的定价权正在归零，生意该转向网络效应、掀桌子、品牌、锁定、独占资源与卓越运营这六种优势。",
        "lede_html": "代码不值钱了，App 多到泛滥，摊到每一款头上的钱却越来越少。软件曾是脚下的实地，如今<strong>低头一看，已经踩空</strong>。趁还没砸到谷底，想清楚一件事：假如对手全都拿到了你的源代码，<strong>你还剩什么可卖</strong>？",
        "normalize": lambda en, zh: None,
        "toc_anchors": {
            0: ("overview", "00", "引言"),
            1: ("powers", "01", "六种优势"),
            2: ("stop-selling", "02", "别卖软件"),
        },
        "ornament_after": [0, 1],
    },
]

if __name__ == "__main__":
    import sys
    only = set(sys.argv[1:])
    for c in CONFIGS:
        if not only or c["slug"] in only:
            build_article(c)
