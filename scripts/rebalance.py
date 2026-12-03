# -*- coding: utf-8 -*-
"""Перераспределение глав по модулям: держим модули 2-3 главы.

Задача: при заданном итоговом числе глав разложить их так, чтобы ни один
модуль не выходил за 2-3 (норма ТЗ 4.4) и недели были примерно равны.

Стратегия: главы делятся строго по порядку, но мы переносим главы из
перегруженных модулей в недогруженные в пределах той же недели, а если
в неделе некуда — в соседнюю с сохранением сквозного порядка следования.
Менять сквозной порядок было бы искажением композиции, поэтому переносим
только внутри недели, а если неделя перегружена — равномерно распределяем
по всем её модулям (в неделе 4 главы и 2 модуля = по 2, спорно, но допустимо).
"""
import json
import os
import sys

BASE = r"C:\Users\vladv\OneDrive\Рабочий стол\САЙТ БАБЛО\Life Craft DeepSeek\project\01-проект\life-craft-learning-journey-main"
CROOT = os.path.join(BASE, "public", "content", "courses")


def rebalance(slug):
    p = os.path.join(CROOT, slug, "course.json")
    course = json.load(open(p, encoding="utf-8"))

    for week in course["weeks"]:
        mods = week.get("modules") or []
        if not mods:
            continue
        total = sum(len(m["chapters"]) for m in mods)
        per = len(mods)
        # целевая раскладка: base в каждом модуле + остаток по первым
        base, extra = divmod(total, per)
        target = [base + (1 if i < extra else 0) for i in range(per)]

        # забираем все главы недели в один список, сохраняя порядок
        flat = [c for m in mods for c in m["chapters"]]
        pos = 0
        for i, m in enumerate(mods):
            n = target[i]
            m["chapters"] = flat[pos:pos + n]
            pos += n
        # защита: ничего не потеряли
        assert pos == len(flat), f"{slug}: потеря глав при перебалансе"

    with open(p, "w", encoding="utf-8", newline="\n") as f:
        json.dump(course, f, ensure_ascii=False, indent=2)
        f.write("\n")

    total = 2 + sum(len(m["chapters"]) for w in course["weeks"] for m in w.get("modules", []))
    layout = [len(m["chapters"]) for w in course["weeks"] for m in w.get("modules", [])]
    print(f"{slug:20s} {total:3d}  {layout}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for s in sys.argv[1:]:
        rebalance(s)
