#!/usr/bin/env python3
"""把 <slug>/zh/parts/*.md 合并成 <slug>/zh/<文件名>（完整中文版）。

用法：python3 tools/merge_parts.py <slug> <完整中文版文件名>
按文件名排序合并：去掉 `<!-- part: ... -->` 注释，`../figures/` 改成 `figures/`，各份之间用 `---` 分隔。
"""

import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    slug, out_name = sys.argv[1:]
    parts_dir = os.path.join(ROOT, slug, "zh", "parts")
    chunks = []
    for p in sorted(f for f in os.listdir(parts_dir) if f.endswith(".md")):
        with open(os.path.join(parts_dir, p), encoding="utf-8") as f:
            lines = [ln for ln in f.readlines() if not ln.startswith("<!-- part:")]
        chunks.append("".join(lines).lstrip("\n").replace("../figures/", "figures/").rstrip("\n"))
    merged = "\n\n---\n\n".join(chunks) + "\n"
    if "规格" in merged:
        sys.exit("译文里出现了「规格」，改成 specification 再合并")
    out = os.path.join(ROOT, slug, "zh", out_name)
    with open(out, "w", encoding="utf-8") as f:
        f.write(merged)
    print(f"已合并 {len(chunks)} 份 → {os.path.relpath(out, ROOT)}（{merged.count(chr(10))} 行）")


if __name__ == "__main__":
    main()
