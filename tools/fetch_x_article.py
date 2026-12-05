#!/usr/bin/env python3
"""抓取一篇 X（Twitter）长文：正文转成带块号的纯文本，配图/动图下载到 <slug>/zh/figures/。

用法：python3 tools/fetch_x_article.py <x.com 链接> <slug> [--parsed <输出文本路径>]

- 走 fxtwitter 公开 API（免登录）：https://api.fxtwitter.com/<user>/status/<id>
- 图按正文出现顺序命名 fig-01、fig-02 …；封面叫 cover；动图同时存缩略图 .jpg 和 .mp4（同号）。
- 解析后的文本默认写到系统临时目录，路径打印在最后；它是中间产物，不进仓库。
- 普通推文（不是长文）没有 article 字段，脚本只打印正文后退出。
"""

import json
import os
import re
import sys
import tempfile
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {"User-Agent": "zen-fetch/1.0"}


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def ext_of(url, default):
    m = re.search(r"\.(jpg|jpeg|png|gif|webp|mp4)(?:\?|$)", url)
    return m.group(1) if m else default


def main():
    args = sys.argv[1:]
    parsed_path = None
    if "--parsed" in args:
        i = args.index("--parsed")
        parsed_path = args[i + 1]
        del args[i : i + 2]
    if len(args) != 2:
        sys.exit(__doc__)
    url, slug = args

    m = re.search(r"(?:x|twitter)\.com/([^/]+)/(?:status|article)/(\d+)", url)
    if not m:
        sys.exit(f"认不出推文链接：{url}")
    user, sid = m.groups()
    data = json.loads(get(f"https://api.fxtwitter.com/{user}/status/{sid}"))
    tweet = data["tweet"]
    art = tweet.get("article")
    if not art:
        print("不是长文，只有推文正文：\n")
        print(tweet.get("text", ""))
        return

    media_map = {}
    for me in art.get("media_entities", []):
        mi = me["media_info"]
        t = mi.get("__typename")
        if t == "ApiImage":
            media_map[me["media_id"]] = ("image", mi["original_img_url"], None)
        elif t == "ApiGif":
            thumb = mi.get("preview_image", {}).get("original_img_url")
            mp4 = (mi.get("variants") or [{}])[0].get("url")
            media_map[me["media_id"]] = ("gif", thumb, mp4)
        else:
            media_map[me["media_id"]] = (t, None, None)

    emap = art["content"].get("entityMap", {})
    if isinstance(emap, list):
        emap = {str(e["key"]): e["value"] for e in emap}

    cover = (art.get("cover_media") or {}).get("media_info", {}).get("original_img_url")
    out = [
        f"TITLE: {art['title']}",
        f"AUTHOR: {tweet['author']['name']} @{tweet['author']['screen_name']}",
        f"CREATED: {art.get('created_at')}",
        f"SOURCE: https://x.com/{tweet['author']['screen_name']}/status/{sid}",
        f"COVER: {cover}",
        "---",
    ]
    media = []
    for i, b in enumerate(art["content"]["blocks"]):
        t, txt, er = b["type"], b["text"], b.get("entityRanges", [])
        if t == "atomic":
            for r in er:
                ent = emap.get(str(r["key"]), {})
                if ent.get("type") == "MEDIA":
                    for item in ent.get("data", {}).get("mediaItems", []):
                        info = media_map.get(item["mediaId"], ("unknown", None, None))
                        media.append(info)
                        out.append(f"[{i}] MEDIA fig-{len(media):02d} {info[0]}")
                else:
                    out.append(f"[{i}] ATOMIC {ent.get('type')} {ent.get('data')}")
            continue
        out.append(f"[{i}] ({t}) {txt}")
        links = [
            (txt[r["offset"] : r["offset"] + r["length"]], emap.get(str(r["key"]), {}).get("data", {}).get("url"))
            for r in er
            if emap.get(str(r["key"]), {}).get("type") == "LINK"
        ]
        if links:
            out.append(f"    LINKS: {links}")
        styles = [(s["style"], txt[s["offset"] : s["offset"] + s["length"]]) for s in b.get("inlineStyleRanges", [])]
        if styles:
            out.append(f"    STYLES: {styles}")

    fig_dir = os.path.join(ROOT, slug, "zh", "figures")
    os.makedirs(fig_dir, exist_ok=True)
    saved = []

    def save(src, name):
        with open(os.path.join(fig_dir, name), "wb") as f:
            f.write(get(src))
        saved.append(name)

    if cover:
        save(cover, f"cover.{ext_of(cover, 'jpg')}")
    for n, (kind, src, mp4) in enumerate(media, 1):
        if src:
            save(src, f"fig-{n:02d}.{ext_of(src, 'jpg')}")
        if mp4:
            save(mp4, f"fig-{n:02d}.mp4")

    if not parsed_path:
        parsed_path = os.path.join(tempfile.mkdtemp(prefix=f"zen-{slug}-"), "parsed.txt")
    with open(parsed_path, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")

    print(f"标题：{art['title']}")
    print(f"块数：{len(art['content']['blocks'])}，媒体：{len(media)}（另有封面）" if cover else f"媒体：{len(media)}")
    print(f"已下载到 {os.path.relpath(fig_dir, ROOT)}/：{', '.join(saved)}")
    print(f"解析文本：{parsed_path}")


if __name__ == "__main__":
    main()
