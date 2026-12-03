# -*- coding: utf-8 -*-
"""Реструктуризация курсов: online-reading 18->20, boss-reading 18->16.

online-reading: добавляет 2 новые главы в нужные модули.
boss-reading: объединяет 2 пары глав (содержание сохраняется).
"""
import importlib.util
import json
import os
import sys

BASE = r"C:\Users\vladv\OneDrive\Рабочий стол\САЙТ БАБЛО\Life Craft DeepSeek\project\01-проект\life-craft-learning-journey-main"
CROOT = os.path.join(BASE, "public", "content", "courses")
CPM = 1218


def minutes_for(body, lo=4, hi=14):
    return max(lo, min(hi, round(len(body) / CPM)))


def load_new(path):
    spec = importlib.util.spec_from_file_location("newch", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.NEW


def save_course(slug, course, chdir):
    with open(os.path.join(CROOT, slug, "course.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(course, f, ensure_ascii=False, indent=2)
        f.write("\n")


def sync_minutes(course, chdir):
    for week in course["weeks"]:
        for m in week["modules"]:
            for ch in m["chapters"]:
                p = os.path.join(chdir, ch["slug"] + ".json")
                d = json.load(open(p, encoding="utf-8"))
                ch["minutes"] = d["minutes"]
        mins = sum(x["minutes"] for m in week["modules"] for x in m["chapters"])
        h = max(2, min(8, round(mins / 60)))
        week["hours"] = f"{h}–{h + 1} часа"
    for key in ("intro", "conclusion"):
        p = os.path.join(chdir, course[key]["slug"] + ".json")
        d = json.load(open(p, encoding="utf-8"))
        course[key]["minutes"] = d["minutes"]


def add_chapters(slug, new_chapters):
    """new_chapters: {slug: (body,)} — добавляет главы, вставляя по одной
    в первый и последний модули, и пересчитывает структуру недель."""
    cdir = os.path.join(CROOT, slug)
    chdir = os.path.join(cdir, "chapters")
    course = json.load(open(os.path.join(cdir, "course.json"), encoding="utf-8"))

    # записываем файлы новых глав
    for ch_slug, item in new_chapters.items():
        body = item[0] if isinstance(item, (tuple, list)) else item
        data = {"slug": ch_slug, "title": NEW_TITLES[ch_slug],
                "minutes": minutes_for(body), "body": body}
        with open(os.path.join(chdir, ch_slug + ".json"), "w", encoding="utf-8", newline="\n") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write("\n")

    # вставляем в структуру: первая новая — в неделю 2 модуль 1, вторая — в неделю 4 модуль 2
    slugs = list(new_chapters.keys())
    w2m1 = course["weeks"][1]["modules"][0]
    w2m1["chapters"].append({"slug": slugs[0], "title": NEW_TITLES[slugs[0]], "minutes": 0})
    w4m2 = course["weeks"][3]["modules"][1]
    w4m2["chapters"].append({"slug": slugs[1], "title": NEW_TITLES[slugs[1]], "minutes": 0})

    sync_minutes(course, chdir)
    save_course(slug, course, chdir)
    total = sum(len(m["chapters"]) for w in course["weeks"] for m in w["modules"])
    print(f"{slug}: глав в неделях {total}, всего {total + 2}")


def merge_chapters(slug, merges):
    """merges: {target: [src]} — тело src дописывается в target, src удаляется."""
    cdir = os.path.join(CROOT, slug)
    chdir = os.path.join(cdir, "chapters")
    course = json.load(open(os.path.join(cdir, "course.json"), encoding="utf-8"))

    for target, sources in merges.items():
        tp = os.path.join(chdir, target + ".json")
        td = json.load(open(tp, encoding="utf-8"))
        for s in sources:
            sp = os.path.join(chdir, s + ".json")
            sd = json.load(open(sp, encoding="utf-8"))
            # берём только содержательные разделы, отбрасывая первый (он дублирует тему)
            body = sd["body"]
            idx = body.find("\n## ")
            fragment = body[idx + 1:] if idx != -1 else body
            td["body"] = td["body"].rstrip() + "\n\n" + fragment.strip()
            os.remove(sp)
        td["minutes"] = minutes_for(td["body"])
        with open(tp, "w", encoding="utf-8", newline="\n") as f:
            json.dump(td, f, ensure_ascii=False, indent=2)
            f.write("\n")

    # чистим структуру
    for week in course["weeks"]:
        for m in week["modules"]:
            m["chapters"] = [c for c in m["chapters"]
                             if not any(c["slug"] in v for v in merges.values())]

    sync_minutes(course, chdir)
    save_course(slug, course, chdir)
    total = sum(len(m["chapters"]) for w in course["weeks"] for m in w["modules"])
    print(f"{slug}: глав в неделях {total}, всего {total + 2}")


NEW_TITLES = {
    "resolution-and-emotion": "Сколько пикселей нужно эмоции",
    "async-expectation": "Разговор, растянутый во времени",
}

if __name__ == "__main__":
    what = sys.argv[1]
    if what == "online":
        add_chapters("online-reading", load_new(sys.argv[2]))
    elif what == "boss":
        merge_chapters("boss-reading", {
            "observable-signals": ["speech-patterns"],
            "toxic-or-incompetent": ["when-to-leave"],
        })
