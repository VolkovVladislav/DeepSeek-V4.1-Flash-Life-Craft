# -*- coding: utf-8 -*-
"""Печать блоков с запрещённой разметкой вместе с окружающим текстом."""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

C = (r"C:\Users\vladv\OneDrive\Рабочий стол\САЙТ БАБЛО\Life Craft DeepSeek"
     r"\project\01-проект\life-craft-learning-journey-main\public\content\courses")

MARK = re.compile(r"^(?:\s*[-*]\s+\S|### )")


def dump(slug, chapter):
    p = os.path.join(C, slug, "chapters", chapter + ".json")
    d = json.load(open(p, encoding="utf-8"))
    lines = d["body"].split("\n")
    print(f"\n{'#'*80}")
    print(f"### {slug}/{chapter} — {d['title']} ({len(d['body'])} симв)")
    print(f"{'#'*80}")
    i = 0
    while i < len(lines):
        if MARK.match(lines[i]):
            start = i
            while i < len(lines) and MARK.match(lines[i]):
                i += 1
            lo = max(0, start - 2)
            hi = min(len(lines), i + 2)
            print(f"\n----- блок (строки {start+1}-{i}) -----")
            for k in range(lo, hi):
                tag = "***" if start <= k < i else "   "
                print(f"{tag} {k+1:4d}| {lines[k]}")
        else:
            i += 1


if __name__ == "__main__":
    for spec in sys.argv[1:]:
        slug, ch = spec.split("/")
        dump(slug, ch)
