# -*- coding: utf-8 -*-
"""Сборка charisma-anatomy: 19 глав (17 в неделях + intro + final)."""
import importlib.util
import json
import sys

sys.path.insert(0, "scripts")
sys.stdout.reconfigure(encoding="utf-8")

from build_course import build  # noqa: E402


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


base = load("scripts/sources/charisma_anatomy.py", "base")
a = load("scripts/sources/_charisma/ch1_5.py", "a")
b = load("scripts/sources/_charisma/ch6_10.py", "b")
c = load("scripts/sources/_charisma/ch11_16.py", "c")
d = load("scripts/sources/_charisma/ch17_20.py", "d")
e = load("scripts/sources/_charisma/ch21.py", "e")

TEXT = {
    "pochemu-tyanet": a.CH1,
    "model-of-three": a.CH2,
    "effect-of-halo": a.CH3,
    "myth-of-twenty-one": a.CH4,
    "moya-vnimanie": a.CH5,
    "prisotstvie": b.CH6,
    "vzglyad-i-pauza": b.CH7,
    "telefon": b.CH8,
    "povestka": b.CH9,
    "signal-of-power": c.CH11,
    "trap-of-dominance": c.CH12,
    "signal-of-warmth": c.CH13,
    "trap-of-softness": c.CH14,
    "kak-sochetat": c.CH15,
    "soderzhanie": c.CH16,
    "culture-harizma": d.CH17,
    "cena-vnimaniya": d.CH18,
    "razvitie": d.CH19,
    "granitsy": d.CH20,
    "neudacha": e.CH21,
}

# Раскладка: 19 глав = 17 в неделях + intro + final.
# Неделя 1: 5, неделя 2: 4, неделя 3: 5, неделя 4: 3
PLAN = [
    ("Неделя 1. Почему одних людей слушают",
     "Разберём, что называют харизмой: не мистическое обаяние, а наблюдаемые вещи — внимание, "
     "устойчивость и сигналы тепла. Поймём, откуда взялась модель трёх компонентов и как она проверялась.",
     [("Модуль 1. Что мы на самом деле оцениваем", "Харизма как эффект восприятия, а не свойство личности.",
       [("pochemu-tyanet", "Почему нас тянет к одному и не тянет к другому"),
        ("model-of-three", "Три компонента: формула, которую проверяют")]),
      ("Модуль 2. Ореол и обещания", "Что ослепляет наблюдателя и что продают вокруг темы.",
       [("effect-of-halo", "Ореол: как одно качество перекрашивает всё"),
        ("myth-of-twenty-one", "Миф двадцати одного дня")])]),
    ("Неделя 2. Присутствие",
     "Присутствие — самая недооценённая часть харизмы и самая заметная: человек либо здесь, либо нет. "
     "Разберём, как это считывается и почему телефон в руке перечёркивает всё остальное.",
     [("Модуль 1. Быть здесь", "Внимание как наблюдаемая величина.",
       [("prisotstvie", "Присутствие: как оно читается"),
        ("vzglyad-i-pauza", "Взгляд и пауза как знаки внимания")]),
      ("Модуль 2. Что разрушает присутствие", "Технологии и своя повестка.",
       [("telefon", "Телефон, который все замечают"),
        ("moya-vnimanie", "Где харизма — просто хорошее внимание")])]),
    ("Неделя 3. Сила и теплота",
     "Два компонента, которые часто путают с уверенностью и добротой. Сила — не агрессия, теплота — "
     "не мягкость. Посмотрим на зоны, где оба дают сбои.",
     [("Модуль 1. Сигналы силы и теплоты", "Устойчивость, а не давление.",
       [("signal-of-power", "Сигналы силы: что читается как опора"),
        ("trap-of-dominance", "Ловушка доминирования"),
        ("signal-of-warmth", "Сигналы теплоты")]),
      ("Модуль 2. Баланс и содержание", "Как компоненты соединяются.",
       [("trap-of-softness", "Ловушка чрезмерной мягкости"),
        ("kak-sochetat", "Как сила и теплота уживаются"),
        ("soderzhanie", "Сильный и тёплый, но не обаятельный")])]),
    ("Неделя 4. Харизма в реальных обстоятельствах",
     "Харизма зависит от аудитории, культуры и ситуации. Поговорим о контексте, цене внимания, "
     "развитии без имитации и о том, где она перестаёт быть даром.",
     [("Модуль 1. Контекст и цена", "Разные комнаты — разные сигналы.",
       [("culture-harizma", "Культурные различия в харизме"),
        ("cena-vnimaniya", "Цена постоянного присутствия")]),
      ("Модуль 2. Развитие и границы", "Как это делать честно.",
       [("razvitie", "Как развивать свою харизму"),
        ("granitsy", "Границы: когда харизма становится давлением")])]),
]

weeks = []
for title, summary, mods in PLAN:
    modules = []
    for mtitle, mtext, chs in mods:
        chapters = []
        for slug, ctitle in chs:
            if slug not in TEXT:
                raise SystemExit(f"нет текста: {slug}")
            chapters.append((slug, ctitle, TEXT[slug]))
        modules.append({"title": mtitle, "text": mtext, "chapters": chapters})
    weeks.append({"title": title, "summary": summary, "modules": modules})

total = sum(len(m["chapters"]) for w in weeks for m in w["modules"])
print("глав в неделях:", total, "| всего:", total + 2)

tmp = "scripts/_work/charisma_build.py"
with open(tmp, "w", encoding="utf-8") as f:
    f.write("# -*- coding: utf-8 -*-\n")
    f.write("INTRO = " + repr(base.INTRO) + "\n")
    f.write("FINAL = " + repr(base.FINAL) + "\n")
    f.write("COURSE = " + repr({
        "slug": base.COURSE["slug"],
        "description": base.COURSE["description"],
        "audience": base.COURSE["audience"],
        "outcomes": base.COURSE["outcomes"],
        "further": base.COURSE["further"],
        "sources": [],
        "weeks": weeks,
    }) + "\n")

build(tmp)
