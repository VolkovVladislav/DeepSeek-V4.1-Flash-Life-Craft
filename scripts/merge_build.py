# -*- coding: utf-8 -*-
"""Сборка курса с объединением глав (merge) для приведения к эталонным 16+2.

Использование:
  python merge_build.py sources/poker_face.py merges/poker_face.json

Файл merges/*.json: {"target_slug": ["slug1", "slug2"], ...}
Тела указанных глав дописываются в целевую главу (перед её финальным разделом),
сами главы удаляются из оглавления.
"""
import importlib.util
import json
import os
import sys

BASE = r"C:\Users\vladv\OneDrive\Рабочий стол\САЙТ БАБЛО\Life Craft DeepSeek\project\01-проект\life-craft-learning-journey-main"
CROOT = os.path.join(BASE, "public", "content", "courses")
TARGET_CPM = 1218


def load_source(path):
    spec = importlib.util.spec_from_file_location("coursedata", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    c = dict(mod.COURSE)
    if not c.get("intro"):
        c["intro"] = getattr(mod, "INTRO", None)
    if not c.get("final"):
        c["final"] = getattr(mod, "FINAL", None)
    return c


def strip_leading_h2(body):
    """Убирает первый раздел ## из вставляемого фрагмента, чтобы не было дубля."""
    idx = body.find("\n## ")
    return body[idx + 1:] if idx != -1 else body


def apply_merges(course, merges):
    """merges: {target_slug: [slugs]} — тела дописываются в target."""
    bodies = {}
    order = []
    for week in course["weeks"]:
        for module in week["modules"]:
            for ch in module["chapters"]:
                bodies[ch[0]] = ch[2]
                order.append(ch[0])

    for target, sources in merges.items():
        if target not in bodies:
            raise KeyError(f"цель не найдена: {target}")
        for s in sources:
            if s not in bodies:
                raise KeyError(f"источник не найден: {s}")
            bodies[target] = bodies[target].rstrip() + "\n\n" + strip_leading_h2(bodies[s]).strip()

    new_weeks = []
    for week in course["weeks"]:
        modules = []
        for module in week["modules"]:
            chs = [ch for ch in module["chapters"] if ch[0] not in merges or True]
            kept = []
            for ch in module["chapters"]:
                slug = ch[0]
                # глава-источник удаляется, если она не является целью другой главы
                is_source = any(slug in v for v in merges.values())
                is_target = slug in merges
                if is_source and not is_target:
                    continue
                kept.append((slug, ch[1], bodies[slug]))
            if kept:
                modules.append({"title": module["title"], "text": module["text"], "chapters": kept})
        if modules:
            new_weeks.append({"title": week["title"], "summary": week["summary"], "modules": modules})
    course["weeks"] = new_weeks
    return course


def minutes_for(body, lo=4, hi=12):
    return max(lo, min(hi, round(len(body) / TARGET_CPM)))


def write_course(c):
    slug = c["slug"]
    out_dir = os.path.join(CROOT, slug)
    ch_dir = os.path.join(out_dir, "chapters")
    os.makedirs(ch_dir, exist_ok=True)
    for old in os.listdir(ch_dir):
        os.remove(os.path.join(ch_dir, old))

    weeks_out, total_chars, count = [], 0, 0
    for week in c["weeks"]:
        modules_out = []
        for m in week["modules"]:
            chs = []
            for ch_slug, title, body in m["chapters"]:
                mins = minutes_for(body)
                data = {"slug": ch_slug, "title": title, "minutes": mins, "body": body}
                with open(os.path.join(ch_dir, ch_slug + ".json"), "w", encoding="utf-8", newline="\n") as f:
                    json.dump(data, f, ensure_ascii=False, indent=2)
                    f.write("\n")
                chs.append({"slug": ch_slug, "title": title, "minutes": mins})
                count += 1
                total_chars += len(body)
            modules_out.append({"title": m["title"], "text": m["text"], "chapters": chs})
        mins_sum = sum(x["minutes"] for m in modules_out for x in m["chapters"])
        hours = max(2, min(6, round(mins_sum / 60)))
        weeks_out.append({"title": week["title"], "summary": week["summary"],
                          "hours": f"{hours}–{hours + 1} часа", "modules": modules_out})

    course_out = {
        "slug": slug,
        "description": c["description"],
        "audience": c["audience"],
        "outcomes": c["outcomes"],
        "weeks": weeks_out,
        "intro": {"slug": "intro", "title": "Введение", "minutes": minutes_for(c["intro"])},
        "conclusion": {"slug": "final", "title": "Итоговое заключение", "minutes": minutes_for(c["final"])},
        "further": c["further"],
        "sources": c["sources"],
    }
    with open(os.path.join(out_dir, "course.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(course_out, f, ensure_ascii=False, indent=2)
        f.write("\n")

    for key, body in (("intro", c["intro"]), ("conclusion", c["final"])):
        meta = course_out[key]
        data = {"slug": meta["slug"], "title": meta["title"], "minutes": meta["minutes"], "body": body}
        with open(os.path.join(ch_dir, meta["slug"] + ".json"), "w", encoding="utf-8", newline="\n") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write("\n")
        count += 1
        total_chars += len(body)

    print(f"{slug}: {count} глав, {total_chars} символов, ~{round(total_chars/TARGET_CPM)} мин чтения")
    return count


if __name__ == "__main__":
    src = sys.argv[1]
    merge_path = sys.argv[2] if len(sys.argv) > 2 else None
    course = load_source(src)
    if merge_path and os.path.exists(merge_path):
        merges = json.load(open(merge_path, encoding="utf-8"))
        course = apply_merges(course, merges)
    write_course(course)
