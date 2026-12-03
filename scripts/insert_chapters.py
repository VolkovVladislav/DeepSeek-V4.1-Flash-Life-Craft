# -*- coding: utf-8 -*-
"""Вставка глав в конкретную позицию оглавления.

plan.json:
[
  {
    "slug": "smile-types",
    "texts": "scripts/sources/new_smile.py",
    "new": [
      {"slug": "gustatory-smile", "title": "...", "var": "GUSTATORY",
       "week": 0, "module": 1, "index": 2},
      ...
    ]
  }
]

week/module — индексы в course.json (week считается включая служебные недели,
поэтому лучше передавать week_index из реального списка).
index — позиция внутри модуля; None/len — в конец.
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
    return max(3, min(9, round(len(body) / CPM)))


def load_texts(path, var):
    spec = importlib.util.spec_from_file_location("ins_" + var, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return getattr(m, var)


def dump(path, data):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")


def run(job):
    slug = job["slug"]
    cdir = os.path.join(CROOT, slug)
    chdir = os.path.join(cdir, "chapters")
    course = json.load(open(os.path.join(cdir, "course.json"), encoding="utf-8"))

    existing = {c["slug"] for w in course["weeks"] for m in w.get("modules", [])
                for c in m["chapters"]}

    # сначала все файлы, потом вставки (чтобы индексы не съезжали)
    staged = []
    for item in job["new"]:
        assert item["slug"] not in existing, f"{slug}: глава {item['slug']} уже есть"
        body = load_texts(job["texts"], item["var"])
        n = len(body)
        if n < MIN_BODY:
            raise SystemExit(f"{slug}/{item['slug']}: {n} < {MIN_BODY}")
        mins = minutes_for(body)
        entry = {"slug": item["slug"], "title": item["title"], "minutes": mins}
        dump(os.path.join(chdir, item["slug"] + ".json"),
             {"slug": item["slug"], "title": item["title"], "minutes": mins, "body": body})
        staged.append((item["week"], item["module"], item.get("index"), entry))
        print(f"  + {item['slug']}: {n} симв, {mins} мин")

    # вставки в порядке возрастания индекса, чтобы не сбить позиции
    for week, module, index, entry in sorted(staged, key=lambda x: (x[0], x[1], x[2] if x[2] is not None else 99)):
        chs = course["weeks"][week]["modules"][module]["chapters"]
        if index is None:
            index = len(chs)
        chs.insert(min(index, len(chs)), entry)

    dump(os.path.join(cdir, "course.json"), course)
    total = 2 + sum(len(m["chapters"]) for w in course["weeks"] for m in w.get("modules", []))
    print(f"{slug}: теперь {total} глав")
    for wi, w in enumerate(course["weeks"]):
        if w.get("modules"):
            print(f"  W{wi}: " + " | ".join(f"m{mi}={len(m['chapters'])}"
                                            for mi, m in enumerate(w["modules"])))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for job in json.load(open(sys.argv[1], encoding="utf-8")):
        run(job)
