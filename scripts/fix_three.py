# -*- coding: utf-8 -*-
"""Доводка трёх курсов: расширяет короткие главы, делит слишком длинные.

online-reading: +разделы в resolution-and-emotion и async-expectation
boss-reading: разделяет observable-signals и toxic-or-incompetent на пары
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


def write_ch(chdir, slug, title, body):
    data = {"slug": slug, "title": title, "minutes": minutes_for(body), "body": body}
    with open(os.path.join(chdir, slug + ".json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    return data["minutes"]


def save_course(slug, course):
    with open(os.path.join(CROOT, slug, "course.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(course, f, ensure_ascii=False, indent=2)
        f.write("\n")


def sync(course, chdir):
    for week in course["weeks"]:
        for m in week["modules"]:
            for ch in m["chapters"]:
                d = json.load(open(os.path.join(chdir, ch["slug"] + ".json"), encoding="utf-8"))
                ch["minutes"] = d["minutes"]
        mins = sum(x["minutes"] for m in week["modules"] for x in m["chapters"])
        h = max(2, min(8, round(mins / 60)))
        week["hours"] = f"{h}–{h + 1} часа"
    for key in ("intro", "conclusion"):
        d = json.load(open(os.path.join(chdir, course[key]["slug"] + ".json"), encoding="utf-8"))
        course[key]["minutes"] = d["minutes"]


def expand_online(extra):
    cdir = os.path.join(CROOT, "online-reading")
    chdir = os.path.join(cdir, "chapters")
    course = json.load(open(os.path.join(cdir, "course.json"), encoding="utf-8"))
    for slug, add in extra.items():
        p = os.path.join(chdir, slug + ".json")
        d = json.load(open(p, encoding="utf-8"))
        # вставляем перед последним разделом
        idx = d["body"].rfind("\n## ")
        body = (d["body"][:idx].rstrip() + "\n" + add.strip() + "\n" + d["body"][idx:]) \
            if idx != -1 else d["body"].rstrip() + "\n" + add.strip()
        write_ch(chdir, slug, d["title"], body)
        print(f"  {slug}: {len(body)} символов")
    sync(course, chdir)
    save_course("online-reading", course)


def split_boss():
    """Делит слишком длинные главы boss-reading, возвращая структуру 16 глав."""
    cdir = os.path.join(CROOT, "boss-reading")
    chdir = os.path.join(cdir, "chapters")
    course = json.load(open(os.path.join(cdir, "course.json"), encoding="utf-8"))

    # observable-signals -> observable-signals + speech-patterns
    d = json.load(open(os.path.join(chdir, "observable-signals.json"), encoding="utf-8"))
    body = d["body"]
    cut = body.find("## Пауза как сигнал")
    if cut == -1:
        cut = body.find("## Речь и её изменения")
    first, second = body[:cut].rstrip(), "## Речь и её изменения\n\n" + body[cut:].lstrip()
    write_ch(chdir, "observable-signals", "Что действительно видно", first)
    write_ch(chdir, "speech-patterns", "Речь и её изменения", second)
    print(f"  observable-signals: {len(first)} / speech-patterns: {len(second)}")

    # toxic-or-incompetent -> toxic-or-incompetent + when-to-leave
    d = json.load(open(os.path.join(chdir, "toxic-or-incompetent.json"), encoding="utf-8"))
    body = d["body"]
    cut = body.find("## Почему решение откладывают")
    if cut == -1:
        cut = body.find("## Признаки, что пора")
    first, second = body[:cut].rstrip(), "## Когда стоит уходить\n\n" + body[cut:].lstrip()
    write_ch(chdir, "toxic-or-incompetent", "Токсичность и некомпетентность", first)
    write_ch(chdir, "when-to-leave", "Когда стоит уходить", second)
    print(f"  toxic-or-incompetent: {len(first)} / when-to-leave: {len(second)}")

    # восстанавливаем структуру: 16 глав
    struct = [
        (0, 0, ["role-not-personality", "attention-economy"]),
        (0, 1, ["bases-of-power", "what-leader-sees"]),
        (1, 0, ["observable-signals", "speech-patterns"]),
        (1, 1, ["projection-trap", "one-observation-rule"]),
        (2, 0, ["how-to-report", "asking-for-raise"]),
        (2, 1, ["clarifying-priorities", "boundaries-at-work"]),
        (3, 0, ["conflict-with-boss", "toxic-or-incompetent"]),
        (3, 1, ["long-game", "when-to-leave"]),
    ]
    titles = {}
    for wi, w in enumerate(course["weeks"]):
        for mi, m in enumerate(w["modules"]):
            for ch in m["chapters"]:
                titles[ch["slug"]] = ch["title"]
    for w in course["weeks"]:
        for m in w["modules"]:
            m["chapters"] = []
    for wi, mi, slugs in struct:
        for s in slugs:
            dd = json.load(open(os.path.join(chdir, s + ".json"), encoding="utf-8"))
            course["weeks"][wi]["modules"][mi]["chapters"].append(
                {"slug": s, "title": dd["title"], "minutes": dd["minutes"]})
    sync(course, chdir)
    save_course("boss-reading", course)
    total = sum(len(m["chapters"]) for w in course["weeks"] for m in w["modules"])
    print(f"  boss-reading: глав в неделях {total}, всего {total + 2}")


if __name__ == "__main__":
    if sys.argv[1] == "online":
        spec = importlib.util.spec_from_file_location("ex", sys.argv[2])
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        expand_online(m.ONLINE_EXTRA)
    elif sys.argv[1] == "boss":
        split_boss()
