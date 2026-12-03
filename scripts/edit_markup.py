# -*- coding: utf-8 -*-
"""Переписывание фрагментов с запрещённой разметкой в чистый текст.

Каждая правка задаётся точной парой (что заменить -> чем заменить).
Скрипт проверяет, что старая строка найдена ровно один раз, и падает иначе.
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")

C = (r"C:\Users\vladv\OneDrive\Рабочий стол\САЙТ БАБЛО\Life Craft DeepSeek"
     r"\project\01-проект\life-craft-learning-journey-main\public\content\courses")


def apply_edits(slug, chapter, edits):
    p = os.path.join(C, slug, "chapters", chapter + ".json")
    d = json.load(open(p, encoding="utf-8"))
    body = d["body"]
    for old, new in edits:
        n = body.count(old)
        if n != 1:
            raise SystemExit(f"{slug}/{chapter}: найдено {n} вхождений:\n{old[:200]}")
        body = body.replace(old, new)
    d["body"] = body
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"  {slug}/{chapter}: {len(d['body'])} симв")
