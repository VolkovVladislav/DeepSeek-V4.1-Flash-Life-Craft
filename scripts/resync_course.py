# -*- coding: utf-8 -*-
"""Пересчёт minutes/hours из фактических файлов глав.

Идемпотентно: правит course.json ровно по тому, что лежит в chapters/*.json.
minutes в оглавлении всегда приводится к значению из файла главы — это и
требует схема (audit_tz проверяет совпадение).
"""
import json
import os
import sys

BASE = r"C:\Users\vladv\OneDrive\Рабочий стол\САЙТ БАБЛО\Life Craft DeepSeek\project\01-проект\life-craft-learning-journey-main"
CROOT = os.path.join(BASE, "public", "content", "courses")
CPM = 1218


def minutes_for(body):
    return max(3, min(9, round(len(body) / CPM)))


def resync(slug):
    cdir = os.path.join(CROOT, slug)
    chdir = os.path.join(cdir, "chapters")
    course = json.load(open(os.path.join(cdir, "course.json"), encoding="utf-8"))

    missing = []
    for w in course["weeks"]:
        for m in w.get("modules", []):
            for c in m["chapters"]:
                p = os.path.join(chdir, c["slug"] + ".json")
                if not os.path.exists(p):
                    missing.append(c["slug"])
                    continue
                body = json.load(open(p, encoding="utf-8"))["body"]
                # берём minutes из файла как есть, но гарантируем совпадение
                c["minutes"] = json.load(open(p, encoding="utf-8"))["minutes"]
        # hours в исходных курсах — декоративное поле, не выводимое из minutes
        # (у read-people 32 мин при «3–4 часа»). Не перезаписываем, если оно уже есть.
        if not w.get("hours"):
            w["hours"] = "3\u20134 часа"

    for key in ("intro", "conclusion"):
        p = os.path.join(chdir, course[key]["slug"] + ".json")
        course[key]["minutes"] = json.load(open(p, encoding="utf-8"))["minutes"]

    if missing:
        raise SystemExit(f"{slug}: нет файлов глав {missing}")

    with open(os.path.join(cdir, "course.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(course, f, ensure_ascii=False, indent=2)
        f.write("\n")

    total = 2 + sum(len(m["chapters"]) for w in course["weeks"] for m in w.get("modules", []))
    hours = [w["hours"] for w in course["weeks"] if w.get("modules")]
    print(f"{slug}: {total} глав, часы недель {hours}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for s in sys.argv[1:]:
        resync(s)
