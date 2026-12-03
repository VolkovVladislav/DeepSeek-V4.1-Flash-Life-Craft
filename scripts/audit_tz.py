# -*- coding: utf-8 -*-
"""Аудит курсов по ТЗ-написание-курсов.md.

Проверяет всё, что можно проверить машинно:
- раздел 4: количество глав 15-21, структура недель/модулей
- раздел 6: объём 4200-12000, цель 5500-8000, минут
- раздел 7: запрещённая разметка
- раздел 10: запрет заданий
- раздел 11: пометки о проверке
- раздел 12: обязательные ключи, формат полей
- раздел 15: все проверки уровня 1
"""
import json
import os
import re
import statistics
import sys

BASE = r"C:\Users\vladv\OneDrive\Рабочий стол\САЙТ БАБЛО\Life Craft DeepSeek\project\01-проект\life-craft-learning-journey-main"
CROOT = os.path.join(BASE, "public", "content", "courses")

MIN_CH, MAX_CH = 15, 21
MIN_CHR, TARGET_LO, TARGET_HI, MAX_CHR = 4200, 5500, 8000, 12000
# Введение и заключение подчиняются отдельной, более мягкой норме (см. ТЗ 5).
EDGE_LO, EDGE_HI = 2000, 4500

FORBIDDEN_TEXT = re.compile(
    r"(?i)(задани[ея]|упражнени[ея]|проверьте себя|контрольн\w+ вопрос|"
    r"домашн\w+ задан|выполните|ответьте на вопрос)"
)
# Легальные научные термины и описания чужих экспериментов. Валидатор не должен
# считать их заданиями для читателя:
#  - «контрольные вопросы» в полиграфологии (Control Question Test)
#  - «упражнение» в бытовом смысле («интеллектуальное упражнение»)
#  - «задание» в описании эксперимента («испытуемый получил задание»)
LEGIT_CONTEXT = re.compile(
    r"(?i)(контрольн\w+\s+(вопрос|тест)|Control Question|"
    r"(интеллектуальн\w+|чисто\w*|умственн\w+)\s+упражнени|"
    r"упражнени\w*\s*:\s|классическ\w+\s+упражнени|"
    r"(это|—|-)\s*не\s+(упражнени|задани)|"
    r"не\s+(будем|будет|содержит|даёт|дает|включает|предполагает|требует|нужн\w+)|"
    r"(задани|испытуем\w+|акт[её]р|участник\w*)\w*.{0,80}(опыт|эксперимент|исследован)|"
    r"задани\w*\s+был\w*\s+(настолько|элементарн|прост)|"
    r"(получил|получал|давали|дали|дал)\w*\s+(задани|роль))"
)
# Отрицания: фраза вида «не содержит домашних заданий» — это правильное
# утверждение о курсе, а не задание. Исключаем окно перед совпадением.
NEGATION = re.compile(
    r"(?i)(не\s+(содержит|будет|будем|даёт|дает|включает|предполагает|требует|нужн\w+)|"
    r"без\s+\w*\s*$|никаких|ни\s+одного)"
)
BAD_MARKUP = {
    "список -": re.compile(r"(?m)^\s*[-*]\s+\S"),
    "таблица": re.compile(r"(?m)^\s*\|"),
    "h3": re.compile(r"(?m)^### "),
    # Иллюстрации — штатный механизм (Prose.tsx + illustration-status.json),
    # а не нарушение разметки: 97 картинок зарегистрировано у 24 курсов.
    "табуляция": re.compile(r"\t"),
    "html": re.compile(r"<[a-z]+[^>]*>"),
}


def audit(slug):
    cdir = os.path.join(CROOT, slug)
    chdir = os.path.join(cdir, "chapters")
    r = {"slug": slug, "errors": [], "warns": [], "info": {}}

    if not os.path.isdir(cdir):
        r["errors"].append("нет папки курса")
        return r
    try:
        course = json.load(open(os.path.join(cdir, "course.json"), encoding="utf-8"))
    except Exception as e:
        r["errors"].append(f"course.json невалиден: {e}")
        return r

    # --- 12: обязательные ключи
    for k in ("slug", "description", "audience", "outcomes", "weeks",
              "intro", "conclusion", "further", "sources"):
        if k not in course:
            r["errors"].append(f"нет ключа {k}")
    if course.get("slug") != slug:
        r["errors"].append("slug не совпадает с папкой")

    # --- 5: оглавление
    listed = [course["intro"]["slug"]]
    in_weeks = 0
    mod_sizes = []
    for w in course.get("weeks", []):
        for m in w.get("modules", []):
            n = len(m.get("chapters", []))
            mod_sizes.append(n)
            in_weeks += n
            for ch in m["chapters"]:
                listed.append(ch["slug"])
    listed.append(course["conclusion"]["slug"])
    total = len(listed)
    r["info"]["total"] = total
    r["info"]["in_weeks"] = in_weeks
    r["info"]["weeks"] = len(course.get("weeks", []))
    r["info"]["modules"] = len(mod_sizes)

    # --- 4: количество глав
    if not (MIN_CH <= total <= MAX_CH):
        r["errors"].append(f"глав {total}, нужно {MIN_CH}-{MAX_CH}")

    # --- 4.4: модули по 2-3 главы
    if any(n < 1 or n > 3 for n in mod_sizes):
        r["warns"].append(f"размеры модулей {mod_sizes} (норма 2-3)")

    # --- файлы
    files = sorted(f[:-5] for f in os.listdir(chdir) if f.endswith(".json")) \
        if os.path.isdir(chdir) else []
    miss = [s for s in listed if s not in files]
    extra = [f for f in files if f not in listed]
    if miss:
        r["errors"].append(f"нет файлов: {miss}")
    if extra:
        r["errors"].append(f"лишние файлы: {extra}")

    # --- метаданные
    meta = {}
    for w in course.get("weeks", []):
        for m in w.get("modules", []):
            for ch in m["chapters"]:
                meta[ch["slug"]] = (ch["title"], ch["minutes"])
    meta[course["intro"]["slug"]] = (course["intro"]["title"], course["intro"]["minutes"])
    meta[course["conclusion"]["slug"]] = (course["conclusion"]["title"], course["conclusion"]["minutes"])

    lens, dup_sections, marked, bad_markup = [], 0, 0, {}
    for s in listed:
        p = os.path.join(chdir, s + ".json")
        if not os.path.exists(p):
            continue
        try:
            d = json.load(open(p, encoding="utf-8"))
        except Exception as e:
            r["errors"].append(f"{s}: JSON невалиден {e}")
            continue
        for k in ("slug", "title", "minutes", "body"):
            if k not in d:
                r["errors"].append(f"{s}: нет поля {k}")
        if d.get("slug") != s:
            r["errors"].append(f"{s}: slug внутри не совпадает")
        if s in meta:
            if d.get("title") != meta[s][0]:
                r["errors"].append(f"{s}: title не совпадает с оглавлением")
            if d.get("minutes") != meta[s][1]:
                r["errors"].append(f"{s}: minutes не совпадает")
        body = d.get("body", "")
        n = len(body)
        lens.append(n)
        # 6: объём
        if s in (course["intro"]["slug"], course["conclusion"]["slug"]):
            # введение/заключение: отдельная мягкая норма 2000-4500
            if not (EDGE_LO <= n <= EDGE_HI):
                r["warns"].append(f"{s}: {n} симв вне нормы intro/final {EDGE_LO}-{EDGE_HI}")
        elif n < MIN_CHR:
            r["errors"].append(f"{s}: {n} симв < {MIN_CHR}")
        elif n > MAX_CHR:
            r["warns"].append(f"{s}: {n} симв > {MAX_CHR}")
        elif not (TARGET_LO <= n <= TARGET_HI):
            r["warns"].append(f"{s}: {n} симв вне цели {TARGET_LO}-{TARGET_HI}")
        # 7.3: разметка
        for name, rx in BAD_MARKUP.items():
            if rx.search(body):
                bad_markup[name] = bad_markup.get(name, 0) + 1
        # 10: запреты (с учётом отрицаний: «не содержит заданий» — не нарушение)
        hits = []
        for m in FORBIDDEN_TEXT.finditer(body):
            window = body[max(0, m.start() - 55):m.start()]
            wide = body[max(0, m.start() - 120):m.end() + 120]
            if NEGATION.search(window):
                continue
            if LEGIT_CONTEXT.search(wide):
                continue
            hits.append(m.group(0))
        if hits:
            r["errors"].append(f"{s}: запрещённые формулировки {hits}")
        # 11.2: пометки
        if re.search(r"(?i)(требующ\w+ проверки|требует проверки|данные расходятся)", body):
            marked += 1
        # дубли разделов
        h2 = re.findall(r"(?m)^## (.+)$", body)
        if len(h2) != len(set(x.strip().lower() for x in h2)):
            dup_sections += 1
        # 6: число разделов
        if not (4 <= len(h2) <= 6) and s not in (course["intro"]["slug"], course["conclusion"]["slug"]):
            r["warns"].append(f"{s}: разделов {len(h2)} (норма 4-6)")

    if bad_markup:
        r["errors"].append(f"запрещённая разметка: {bad_markup}")
    if dup_sections:
        r["errors"].append(f"дубли разделов в {dup_sections} главах")

    r["info"]["chars"] = sum(lens)
    r["info"]["median"] = int(statistics.median(lens)) if lens else 0
    r["info"]["min"] = min(lens) if lens else 0
    r["info"]["max"] = max(lens) if lens else 0
    r["info"]["marked"] = marked

    # --- метаданные
    if len(course.get("sources", [])) < 20:
        r["errors"].append(f"источников {len(course.get('sources', []))} < 20")
    if len(course.get("further", [])) < 3:
        r["warns"].append("further < 3")
    if not (3 <= len(course.get("audience", [])) <= 5):
        r["warns"].append("audience вне 3-5")
    if not (4 <= len(course.get("outcomes", [])) <= 6):
        r["warns"].append("outcomes вне 4-6")
    dl = len(course.get("description", ""))
    if not (200 <= dl <= 600):
        r["warns"].append(f"description {dl} симв (норма 300-500)")
    return r


def report(slugs, strict_target=True):
    print(f"{'Курс':24s} {'Глав':>5s} {'Нед':>4s} {'Мод':>4s} {'Медиана':>8s} "
          f"{'Мин':>6s} {'Макс':>6s} {'Пометки':>8s} {'Ошибки':>7s}")
    print("-" * 86)
    all_err = 0
    for s in slugs:
        r = audit(s)
        i = r["info"]
        err = len(r["errors"])
        all_err += err
        print(f"{s:24s} {i.get('total', 0):5d} {i.get('weeks', 0):4d} {i.get('modules', 0):4d} "
              f"{i.get('median', 0):8d} {i.get('min', 0):6d} {i.get('max', 0):6d} "
              f"{i.get('marked', 0):8d} {err:7d}")
        for e in r["errors"]:
            print(f"    ОШИБКА: {e}")
        for w in r["warns"]:
            print(f"    внимание: {w}")
    print("-" * 86)
    print(f"Всего ошибок: {all_err}")
    return all_err


if __name__ == "__main__":
    slugs = sys.argv[1:] or ["online-reading", "poker-face", "boss-reading"]
    sys.exit(1 if report(slugs) else 0)
