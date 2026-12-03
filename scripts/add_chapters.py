# -*- coding: utf-8 -*-
"""Вставка новых глав в уже готовые курсы (без пересборки из sources/*.py).

Использование:
    python scripts/add_chapters.py plan.json

plan.json — список объектов:
    {
      "slug": "micro-expressions",
      "insert_after": "anatomy-of-anger-and-disgust",   # slug главы, после которой вставить
      "new": [["chapter-slug", "Глава 5. Заголовок", 10200], ...],
      "texts": "scripts/sources/new_me.py",             # модуль с переменными
      "vars": ["DISGUST", "TRAINING"]
    }

Пересчитывает minutes, hours недели и итоговые метаданные курса.
"""
import importlib.util
import json
import os
import sys

BASE = r"C:\Users\vladv\OneDrive\Рабочий стол\САЙТ БАБЛО\Life Craft DeepSeek\project\01-проект\life-craft-learning-journey-main"
CROOT = os.path.join(BASE, "public", "content", "courses")
CPM = 1218
MIN_BODY = 4200


def minutes_for(body):
    return max(4, min(14, round(len(body) / CPM)))


def load_texts(path, var):
    spec = importlib.util.spec_from_file_location("addch_" + var, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return getattr(m, var)


def dump(path, data):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")


def add(job):
    slug = job["slug"]
    cdir = os.path.join(CROOT, slug)
    chdir = os.path.join(cdir, "chapters")
    course = json.load(open(os.path.join(cdir, "course.json"), encoding="utf-8"))

    # 1. найдём модуль, содержащий якорную главу
    anchor = job["insert_after"]
    target_mod = None
    for w in course["weeks"]:
        for m in w["modules"]:
            if any(c["slug"] == anchor for c in m["chapters"]):
                target_mod = m
    if target_mod is None:
        raise SystemExit(f"{slug}: якорь {anchor} не найден")

    # 2. запишем файлы и соберём записи оглавления
    new_entries = []
    for (ch_slug, title, expected), var in zip(job["new"], job["vars"]):
        body = load_texts(job["texts"], var)
        n = len(body)
        if n < MIN_BODY:
            raise SystemExit(f"{slug}/{ch_slug}: {n} симв < {MIN_BODY}")
        data = {"slug": ch_slug, "title": title, "minutes": minutes_for(body), "body": body}
        dump(os.path.join(chdir, ch_slug + ".json"), data)
        new_entries.append({"slug": ch_slug, "title": title, "minutes": data["minutes"]})
        print(f"  + {ch_slug}: {n} симв, {data['minutes']} мин (ожидалось ~{expected})")

    # 3. вставим после якоря
    idx = next(i for i, c in enumerate(target_mod["chapters"]) if c["slug"] == anchor)
    target_mod["chapters"][idx + 1:idx + 1] = new_entries

    # 4. пересчитаем hours
    for w in course["weeks"]:
        mins = sum(c["minutes"] for m in w["modules"] for c in m["chapters"])
        h = max(2, min(9, round(mins / 60)))
        w["hours"] = f"{h}\u2013{h + 1} часа"

    dump(os.path.join(cdir, "course.json"), course)
    total = 1 + sum(len(m["chapters"]) for w in course["weeks"] for m in w["modules"]) + 1
    print(f"{slug}: теперь {total} глав (в неделях "
          f"{sum(len(m['chapters']) for w in course['weeks'] for m in w['modules'])})")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    plan = json.load(open(sys.argv[1], encoding="utf-8"))
    for job in plan:
        add(job)
