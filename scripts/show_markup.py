# -*- coding: utf-8 -*-
"""Показ запрещённой разметки: файл, строка, контекст."""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

C = (r"C:\Users\vladv\OneDrive\Рабочий стол\САЙТ БАБЛО\Life Craft DeepSeek"
     r"\project\01-проект\life-craft-learning-journey-main\public\content\courses")

LIST = re.compile(r"(?m)^(\s*[-*]\s+\S.*)$")
H3 = re.compile(r"(?m)^(### .+)$")


def show(slug, chapter, pattern, limit=6, ctx_lines=0):
    p = os.path.join(C, slug, "chapters", chapter + ".json")
    d = json.load(open(p, encoding="utf-8"))
    body = d["body"]
    lines = body.split("\n")
    hits = [(i + 1, ln) for i, ln in enumerate(lines) if re.match(pattern.replace("(?m)", ""), ln)]
    print(f"\n{'='*78}")
    print(f"{slug}/{chapter}.json  —  {d['title']}")
    print(f"строк всего {len(lines)}, нарушений {len(hits)}")
    print(f"{'='*78}")
    for ln_no, ln in hits[:limit]:
        lo = max(0, ln_no - 1 - ctx_lines)
        hi = min(len(lines), ln_no + ctx_lines)
        if ctx_lines:
            for k in range(lo, hi):
                mark = ">>" if k == ln_no - 1 else "  "
                print(f"{mark} {k+1:4d}| {lines[k][:150]}")
            print("   " + "-" * 70)
        else:
            print(f"  стр.{ln_no:4d}: {ln[:150]}")
    if len(hits) > limit:
        print(f"  ... и ещё {len(hits)-limit}")


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "list":
        show("manipulation-radar", "power-of-authority-and-replications", LIST.pattern, 8, 2)
        show("hands-tell", "mikrozhesty-diskomforta", LIST.pattern, 8, 2)
        show("cultural-gestures", "the-smiling-paradox", LIST.pattern, 6, 2)
    elif mode == "h3":
        show("hidden-motives", "illyuziya-prozrachnosti", H3.pattern, 6, 1)
        show("couple-code", "holistic-analysis", H3.pattern, 6, 1)
        show("lie-detector", "the-polygraph-problem", H3.pattern, 6, 1)
    elif mode == "top":
        counts = []
        for slug in sorted(os.listdir(C)):
            d = os.path.join(C, slug, "chapters")
            if not os.path.isdir(d):
                continue
            L = H = 0
            for f in os.listdir(d):
                b = json.load(open(os.path.join(d, f), encoding="utf-8"))["body"]
                L += len(LIST.findall(b))
                H += len(H3.findall(b))
            if L or H:
                counts.append((slug, L, H))
        counts.sort(key=lambda x: (-(x[1] + x[2])))
        print(f"{'курс':24s} {'списки':>7s} {'###':>5s}")
        print("-" * 40)
        for s, L, H in counts:
            print(f"{s:24s} {L:7d} {H:5d}")
        print("-" * 40)
        print(f"{'ИТОГО':24s} {sum(x[1] for x in counts):7d} {sum(x[2] for x in counts):5d}")
