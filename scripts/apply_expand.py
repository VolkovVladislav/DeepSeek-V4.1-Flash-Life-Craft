# -*- coding: utf-8 -*-
"""Применяет расширения к уже собранному курсу.

expand/<course>.py определяет EXPAND = {slug: [(heading_text, paragraphs_text), ...]}
Каждый элемент — готовый блок markdown, который вставляется перед последним
разделом главы (или в конец, если разделов нет).
"""
import importlib.util
import json
import os
import sys

BASE = r"C:\Users\vladv\OneDrive\Рабочий стол\САЙТ БАБЛО\Life Craft DeepSeek\project\01-проект\life-craft-learning-journey-main"
CROOT = os.path.join(BASE, "public", "content", "courses")
TARGET_CPM = 1218


def load_expand(path):
    spec = importlib.util.spec_from_file_location("expdata", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.EXPAND


def minutes_for(body, lo=4, hi=14):
    return max(lo, min(hi, round(len(body) / TARGET_CPM)))


def apply(course_slug, expand):
    cdir = os.path.join(CROOT, course_slug)
    chdir = os.path.join(cdir, "chapters")
    course = json.load(open(os.path.join(cdir, "course.json"), encoding="utf-8"))

    # обновляем тела глав
    for slug, blocks in expand.items():
        p = os.path.join(chdir, slug + ".json")
        if not os.path.exists(p):
            print(f"  ПРОПУСК (нет файла): {slug}")
            continue
        d = json.load(open(p, encoding="utf-8"))
        body = d["body"]
        # блок может быть ("## Заголовок", "текст") или просто "текст"
        parts = []
        for item in blocks:
            if isinstance(item, (tuple, list)):
                parts.append(str(item[-1]).strip())
            else:
                parts.append(str(item).strip())
        extra = "\n\n".join(parts)
        idx = body.rfind("\n## ")
        new_body = (body[:idx].rstrip() + "\n\n" + extra + "\n" + body[idx:]) if idx != -1 \
            else body.rstrip() + "\n\n" + extra
        d["body"] = new_body
        d["minutes"] = minutes_for(new_body)
        with open(p, "w", encoding="utf-8", newline="\n") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
            f.write("\n")

    # синхронизируем minutes в оглавлении
    for week in course["weeks"]:
        for m in week["modules"]:
            for ch in m["chapters"]:
                p = os.path.join(chdir, ch["slug"] + ".json")
                d = json.load(open(p, encoding="utf-8"))
                ch["minutes"] = d["minutes"]
        mins = sum(x["minutes"] for m in week["modules"] for x in m["chapters"])
        hours = max(2, min(7, round(mins / 60)))
        week["hours"] = f"{hours}–{hours + 1} часа"

    for key in ("intro", "conclusion"):
        p = os.path.join(chdir, course[key]["slug"] + ".json")
        d = json.load(open(p, encoding="utf-8"))
        course[key]["minutes"] = d["minutes"]

    with open(os.path.join(cdir, "course.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(course, f, ensure_ascii=False, indent=2)
        f.write("\n")

    total = sum(len(json.load(open(os.path.join(chdir, f), encoding="utf-8"))["body"])
                for f in os.listdir(chdir))
    n = len(os.listdir(chdir))
    print(f"{course_slug}: {n} глав, {total} символов, медиана ~{total//n}")


if __name__ == "__main__":
    slug = sys.argv[1]
    path = sys.argv[2]
    apply(slug, load_expand(path))
