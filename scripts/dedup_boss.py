# -*- coding: utf-8 -*-
"""Удаляет дублирующиеся разделы в главах (последствие слияний)."""
import json
import os
import re

BASE = r"C:\Users\vladv\OneDrive\Рабочий стол\САЙТ БАБЛО\Life Craft DeepSeek\project\01-проект\life-craft-learning-journey-main"
CH = os.path.join(BASE, "public", "content", "courses", "boss-reading", "chapters")
CPM = 1218


def minutes_for(b):
    return max(4, min(14, round(len(b) / CPM)))


def dedup_sections(body):
    """Оставляет первое вхождение каждого раздела ##, отбрасывая повторы."""
    parts = re.split(r"(?m)^(## .+)$", body)
    head = parts[0]
    seen = set()
    out = [head.rstrip()] if head.strip() else []
    dropped = 0
    for i in range(1, len(parts), 2):
        title = parts[i].strip()
        content = parts[i + 1] if i + 1 < len(parts) else ""
        key = re.sub(r"\s+", " ", title.lower())
        if key in seen:
            dropped += 1
            continue
        seen.add(key)
        out.append(title)
        out.append(content.strip())
    return "\n\n".join(x for x in out if x), dropped


def main():
    total = 0
    for f in sorted(os.listdir(CH)):
        if not f.endswith(".json"):
            continue
        p = os.path.join(CH, f)
        d = json.load(open(p, encoding="utf-8"))
        before = len(d["body"])
        new_body, dropped = dedup_sections(d["body"])
        if dropped:
            d["body"] = new_body
            d["minutes"] = minutes_for(new_body)
            with open(p, "w", encoding="utf-8", newline="\n") as fh:
                json.dump(d, fh, ensure_ascii=False, indent=2)
                fh.write("\n")
            print(f"{f[:-5]}: {before} -> {len(new_body)} симв, убрано дублей: {dropped}")
            total += 1
    print(f"обработано глав: {total}")

    # пересинхронизируем minutes в оглавлении
    cpath = os.path.join(BASE, "public", "content", "courses", "boss-reading", "course.json")
    course = json.load(open(cpath, encoding="utf-8"))
    for w in course["weeks"]:
        for m in w["modules"]:
            for ch in m["chapters"]:
                dd = json.load(open(os.path.join(CH, ch["slug"] + ".json"), encoding="utf-8"))
                ch["minutes"] = dd["minutes"]
        mins = sum(x["minutes"] for m in w["modules"] for x in m["chapters"])
        h = max(2, min(8, round(mins / 60)))
        w["hours"] = f"{h}–{h + 1} часа"
    with open(cpath, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(course, fh, ensure_ascii=False, indent=2)
        fh.write("\n")


if __name__ == "__main__":
    main()
