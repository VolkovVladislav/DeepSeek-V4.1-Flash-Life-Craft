# -*- coding: utf-8 -*-
"""Валидатор курса: структура, объём, запреты, качество.

Запуск: python validate_course.py <slug> [--strict-length]
"""
import json
import os
import re
import sys

BASE = r"C:\Users\vladv\OneDrive\Рабочий стол\САЙТ БАБЛО\Life Craft DeepSeek\project\01-проект\life-craft-learning-journey-main"
CROOT = os.path.join(BASE, "public", "content", "courses")

MIN_CHAPTERS = 15
MAX_CHAPTERS = 21
MIN_CHARS = 4200          # ниже — глава слишком короткая
TARGET_CHARS = 6100       # ориентир образца
MAX_CHARS = 12000

FORBIDDEN = re.compile(
    r"(?i)(задани[ея]|упражнени[ея]|проверьте себя|контрольн\w+ вопрос|"
    r"домашн\w+ задан|тест\w* для|выполните|ответьте на вопрос)"
)


def check(slug, strict_length=True):
    cdir = os.path.join(CROOT, slug)
    chdir = os.path.join(cdir, "chapters")
    errors, warnings = [], []

    cpath = os.path.join(cdir, "course.json")
    if not os.path.exists(cpath):
        return [f"нет course.json"], []
    try:
        course = json.load(open(cpath, encoding="utf-8"))
    except json.JSONDecodeError as e:
        return [f"course.json невалиден: {e}"], []

    # --- структура оглавления
    for key in ("slug", "description", "audience", "outcomes", "weeks",
                "intro", "conclusion", "further", "sources"):
        if key not in course:
            errors.append(f"course.json: нет ключа {key}")
    if course.get("slug") != slug:
        errors.append(f"slug в course.json = {course.get('slug')}, ожидался {slug}")

    listed = [course["intro"]["slug"]]
    in_weeks = 0
    for w in course.get("weeks", []):
        for m in w.get("modules", []):
            for ch in m.get("chapters", []):
                listed.append(ch["slug"])
                in_weeks += 1
    listed.append(course["conclusion"]["slug"])

    total = len(listed)
    if not (MIN_CHAPTERS <= total <= MAX_CHAPTERS):
        errors.append(f"глав {total}, нужно {MIN_CHAPTERS}–{MAX_CHAPTERS}")

    # --- файлы
    if not os.path.isdir(chdir):
        return errors + ["нет папки chapters"], warnings
    files = sorted(f[:-5] for f in os.listdir(chdir) if f.endswith(".json"))
    missing = [s for s in listed if s not in files]
    extra = [f for f in files if f not in listed]
    if missing:
        errors.append(f"нет файлов глав: {missing}")
    if extra:
        errors.append(f"лишние файлы: {extra}")

    # --- содержимое глав
    meta = {}
    for w in course.get("weeks", []):
        for m in w.get("modules", []):
            for ch in m.get("chapters", []):
                meta[ch["slug"]] = (ch["title"], ch["minutes"])
    meta[course["intro"]["slug"]] = (course["intro"]["title"], course["intro"]["minutes"])
    meta[course["conclusion"]["slug"]] = (course["conclusion"]["title"], course["conclusion"]["minutes"])

    lens = []
    for s in listed:
        p = os.path.join(chdir, s + ".json")
        if not os.path.exists(p):
            continue
        try:
            d = json.load(open(p, encoding="utf-8"))
        except json.JSONDecodeError as e:
            errors.append(f"{s}.json невалиден: {e}")
            continue
        for k in ("slug", "title", "minutes", "body"):
            if k not in d:
                errors.append(f"{s}: нет поля {k}")
        if d.get("slug") != s:
            errors.append(f"{s}: slug внутри = {d.get('slug')}")
        if s in meta:
            if d.get("title") != meta[s][0]:
                errors.append(f"{s}: title не совпадает с оглавлением")
            if d.get("minutes") != meta[s][1]:
                errors.append(f"{s}: minutes {d.get('minutes')} != {meta[s][1]}")
        body = d.get("body", "")
        n = len(body)
        lens.append(n)
        if strict_length and s not in (course["intro"]["slug"], course["conclusion"]["slug"]):
            if n < MIN_CHARS:
                warnings.append(f"{s}: {n} симв (< {MIN_CHARS})")
            if n > MAX_CHARS:
                warnings.append(f"{s}: {n} симв (> {MAX_CHARS})")
        hits = FORBIDDEN.findall(body)
        if hits:
            errors.append(f"{s}: запрещённые формулировки {hits}")
        if "\t" in body:
            warnings.append(f"{s}: табуляция в тексте")
        if re.search(r"[A-Za-z]{5,}", body) and "Facial Action" not in body:
            words = re.findall(r"[A-Za-z]{5,}", body)[:3]
            warnings.append(f"{s}: латиница {words} — проверьте, нужна ли расшифровка")

    # --- источники
    src = course.get("sources", [])
    if len(src) < 20:
        errors.append(f"источников {len(src)}, нужно ≥ 20")
    fur = course.get("further", [])
    if len(fur) < 3:
        warnings.append(f"further {len(fur)}, желательно ≥ 3")
    aud = course.get("audience", [])
    out = course.get("outcomes", [])
    if not (3 <= len(aud) <= 5):
        warnings.append(f"audience {len(aud)}")
    if not (4 <= len(out) <= 6):
        warnings.append(f"outcomes {len(out)}")

    if lens:
        med = sorted(lens)[len(lens) // 2]
        print(f"{slug}: глав {total} (в неделях {in_weeks}), символов {sum(lens)}, "
              f"медиана {med}, min {min(lens)}, max {max(lens)}")
    else:
        print(f"{slug}: глав {total}, текстов нет")
    for e in errors:
        print(f"  ОШИБКА: {e}")
    for w in warnings:
        print(f"  внимание: {w}")
    if not errors:
        print("  структура и запреты: OK")
    return errors, warnings


if __name__ == "__main__":
    slugs = [a for a in sys.argv[1:] if not a.startswith("--")]
    strict = "--no-strict-length" not in sys.argv
    failed = 0
    for s in slugs:
        e, _ = check(s, strict)
        if e:
            failed += 1
    sys.exit(1 if failed else 0)
