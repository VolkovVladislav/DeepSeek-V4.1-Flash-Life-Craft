# -*- coding: utf-8 -*-
"""Финальная структура boss-reading: 14 глав в неделях = 16 всего."""
import json
import os

BASE = r"C:\Users\vladv\OneDrive\Рабочий стол\САЙТ БАБЛО\Life Craft DeepSeek\project\01-проект\life-craft-learning-journey-main"
CDIR = os.path.join(BASE, "public", "content", "courses", "boss-reading")
CH = os.path.join(CDIR, "chapters")
CPM = 1218


def minutes_for(b):
    return max(4, min(14, round(len(b) / CPM)))


def merge(target, src, drop_first_h2=True):
    tp = os.path.join(CH, target + ".json")
    sp = os.path.join(CH, src + ".json")
    td = json.load(open(tp, encoding="utf-8"))
    sd = json.load(open(sp, encoding="utf-8"))
    body = sd["body"]
    if drop_first_h2:
        i = body.find("\n## ")
        body = body[i + 1:] if i != -1 else body
    td["body"] = td["body"].rstrip() + "\n\n" + body.strip()
    td["minutes"] = minutes_for(td["body"])
    with open(tp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(td, f, ensure_ascii=False, indent=2)
        f.write("\n")
    os.remove(sp)
    print(f"  {src} -> {target}: {len(td['body'])} символов")
    return td["title"], td["minutes"]


def main():
    course = json.load(open(os.path.join(CDIR, "course.json"), encoding="utf-8"))
    merge("long-game", "when-to-leave")
    merge("projection-trap", "one-observation-rule")

    struct = [
        (0, 0, ["role-not-personality", "attention-economy"]),
        (0, 1, ["bases-of-power", "what-leader-sees"]),
        (1, 0, ["observable-signals", "speech-patterns"]),
        (1, 1, ["projection-trap"]),
        (2, 0, ["how-to-report", "asking-for-raise"]),
        (2, 1, ["clarifying-priorities", "boundaries-at-work"]),
        (3, 0, ["conflict-with-boss", "toxic-or-incompetent"]),
        (3, 1, ["long-game"]),
    ]
    for w in course["weeks"]:
        for m in w["modules"]:
            m["chapters"] = []
    for wi, mi, slugs in struct:
        for s in slugs:
            d = json.load(open(os.path.join(CH, s + ".json"), encoding="utf-8"))
            course["weeks"][wi]["modules"][mi]["chapters"].append(
                {"slug": s, "title": d["title"], "minutes": d["minutes"]})

    for w in course["weeks"]:
        for m in w["modules"]:
            for ch in m["chapters"]:
                d = json.load(open(os.path.join(CH, ch["slug"] + ".json"), encoding="utf-8"))
                ch["minutes"] = d["minutes"]
        mins = sum(x["minutes"] for m in w["modules"] for x in m["chapters"])
        h = max(2, min(8, round(mins / 60)))
        w["hours"] = f"{h}–{h + 1} часа"

    with open(os.path.join(CDIR, "course.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(course, f, ensure_ascii=False, indent=2)
        f.write("\n")
    total = sum(len(m["chapters"]) for w in course["weeks"] for m in w["modules"])
    print(f"boss-reading: глав в неделях {total}, всего {total + 2}")


if __name__ == "__main__":
    main()
