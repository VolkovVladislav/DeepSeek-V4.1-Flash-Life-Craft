# -*- coding: utf-8 -*-
"""Сборщик курсов «Люди насквозь».

Формат входных данных (source/*.py) — модуль, определяющий COURSE:

COURSE = {
  "slug": "...",
  "description": "...",
  "audience": [...],
  "outcomes": [...],
  "weeks": [
     {"title": "...", "summary": "...", "hours": "2–3 часа",
      "modules": [{"title": "...", "text": "...",
                   "chapters": [("slug", "Заголовок", minutes, "текст главы"), ...]}]}
  ],
  "further": [...],
  "sources": [...],
}

Скрипт пишет course.json и chapters/*.json, соблюдая схему существующих курсов:
intro и conclusion объявлены в course.json отдельно, но их файлы лежат в chapters/.
"""
import importlib.util
import json
import os
import re
import sys

BASE = r"C:\Users\vladv\OneDrive\Рабочий стол\САЙТ БАБЛО\Life Craft DeepSeek\project\01-проект\life-craft-learning-journey-main"
CROOT = os.path.join(BASE, "public", "content", "courses")
TARGET_CPM = 1218  # символов в минуту, как в эталоне «Читать людей»


def load_module(path):
    spec = importlib.util.spec_from_file_location("coursedata", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    c = dict(mod.COURSE)
    # intro/final можно объявлять как COURSE["intro"] или как модульные INTRO/FINAL
    if not c.get("intro"):
        c["intro"] = getattr(mod, "INTRO", None)
    if not c.get("final"):
        c["final"] = getattr(mod, "FINAL", None) or c.get("conclusion_text")
    return c


def minutes_for(body, lo=3, hi=10):
    return max(lo, min(hi, round(len(body) / TARGET_CPM)))


def build(path):
    c = load_module(path)
    slug = c["slug"]
    out_dir = os.path.join(CROOT, slug)
    ch_dir = os.path.join(out_dir, "chapters")
    os.makedirs(ch_dir, exist_ok=True)

    outline_weeks = []
    chapters_written = 0
    total_chars = 0

    for week in c["weeks"]:
        modules = []
        for m in week["modules"]:
            chs = []
            for item in m["chapters"]:
                ch_slug, title, body = item[0], item[1], item[2]
                mins = minutes_for(body)
                data = {"slug": ch_slug, "title": title, "minutes": mins, "body": body}
                with open(os.path.join(ch_dir, ch_slug + ".json"), "w", encoding="utf-8", newline="\n") as f:
                    json.dump(data, f, ensure_ascii=False, indent=2)
                    f.write("\n")
                chs.append({"slug": ch_slug, "title": title, "minutes": mins})
                chapters_written += 1
                total_chars += len(body)
            modules.append({"title": m["title"], "text": m["text"], "chapters": chs})
        # часы недели из фактических минут
        mins_sum = sum(ch["minutes"] for m in modules for ch in m["chapters"])
        hours = max(2, min(6, round(mins_sum / 60)))
        outline_weeks.append({
            "title": week["title"],
            "summary": week["summary"],
            "hours": f"{hours}–{hours + 1} часа",
            "modules": modules,
        })

    course = {
        "slug": slug,
        "description": c["description"],
        "audience": c["audience"],
        "outcomes": c["outcomes"],
        "weeks": outline_weeks,
        "intro": {"slug": "intro", "title": "Введение", "minutes": minutes_for(c["intro"])},
        "conclusion": {"slug": "final", "title": "Итоговое заключение", "minutes": minutes_for(c["final"])},
        "further": c["further"],
        "sources": c["sources"],
    }
    with open(os.path.join(out_dir, "course.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(course, f, ensure_ascii=False, indent=2)
        f.write("\n")

    # intro / final
    for key, body in (("intro", c["intro"]), ("conclusion", c["final"])):
        ch_slug = course[key]["slug"]
        data = {"slug": ch_slug, "title": course[key]["title"],
                "minutes": course[key]["minutes"], "body": body}
        with open(os.path.join(ch_dir, ch_slug + ".json"), "w", encoding="utf-8", newline="\n") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write("\n")
        chapters_written += 1
        total_chars += len(body)

    total = chapters_written
    print(f"{slug}: {total} глав, {total_chars} символов, ~{round(total_chars/TARGET_CPM)} мин")
    return total


if __name__ == "__main__":
    for p in sys.argv[1:]:
        build(p)
