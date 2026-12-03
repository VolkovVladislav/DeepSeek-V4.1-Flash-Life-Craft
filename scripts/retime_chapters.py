# -*- coding: utf-8 -*-
"""Приводит поле minutes в соответствие с фактическим объёмом текста.

Эталон «Читать людей»: ок. 1218 символов в минуту (медиана), диапазон 995–1331.
Корректируем minutes так, чтобы глава укладывалась в этот же темп чтения.
"""
import json
import os
import re

BASE = r"C:\Users\vladv\OneDrive\Рабочий стол\САЙТ БАБЛО\Life Craft DeepSeek\project\01-проект\life-craft-learning-journey-main"
CROOT = os.path.join(BASE, "public", "content", "courses", "online-reading")
CHDIR = os.path.join(CROOT, "chapters")
CENTER = 1218.0


def main():
    course_path = os.path.join(CROOT, "course.json")
    course = json.load(open(course_path, encoding="utf-8"))
    log = []

    def calc_minutes(body, minimum=3, maximum=10):
        m = round(len(body) / CENTER)
        return max(minimum, min(maximum, m))

    # главы недель
    for week in course["weeks"]:
        for module in week["modules"]:
            for ch in module["chapters"]:
                p = os.path.join(CHDIR, ch["slug"] + ".json")
                d = json.load(open(p, encoding="utf-8"))
                old = ch["minutes"]
                new = calc_minutes(d["body"])
                if new != old:
                    d["minutes"] = new
                    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
                    open(p, "a", encoding="utf-8").write("\n")
                    ch["minutes"] = new
                    log.append(f"{ch['slug']}: {old} -> {new} мин ({len(d['body'])} симв)")

    # intro / conclusion
    for key in ("intro", "conclusion"):
        item = course[key]
        p = os.path.join(CHDIR, item["slug"] + ".json")
        d = json.load(open(p, encoding="utf-8"))
        old = item["minutes"]
        new = calc_minutes(d["body"])
        if new != old:
            d["minutes"] = new
            json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
            open(p, "a", encoding="utf-8").write("\n")
            item["minutes"] = new
            log.append(f"{item['slug']}: {old} -> {new} мин ({len(d['body'])} симв)")

    # пересчитываем hours у недель как сумму минут модулей + дочитывание
    for week in course["weeks"]:
        total = sum(c["minutes"] for m in week["modules"] for c in m["chapters"])
        hours = round(total / 60.0)
        hours = max(2, min(6, hours))
        week["hours"] = f"{hours}–{hours + 1} часа" if hours < 5 else f"{hours} часов"

    json.dump(course, open(course_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    open(course_path, "a", encoding="utf-8").write("\n")

    print("\n".join(log) if log else "изменений не требуется")
    print("\nчасы недель:", [w["hours"] for w in course["weeks"]])


if __name__ == "__main__":
    main()
