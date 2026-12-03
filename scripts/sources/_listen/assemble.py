# -*- coding: utf-8 -*-
"""Сборка listen-deep: 18 глав в неделях + intro + final = 20."""
import importlib.util
import sys

sys.path.insert(0, "scripts")
sys.stdout.reconfigure(encoding="utf-8")

from build_course import build  # noqa: E402


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


a = load("scripts/sources/listen_deep.py", "a")
b = load("scripts/sources/_listen/ch06_10.py", "b")
c = load("scripts/sources/_listen/ch11_15.py", "c")
d = load("scripts/sources/_listen/ch16_19.py", "d")

T = {
    "tre-s-sloya": a.CH01,
    "urovni-slushaniya": a.CH02,
    "mif-aktivnogo": a.CH03,
    "pyat-oshibok": a.CH04,
    "sloy-slov": a.CH05,
    "pereskaz": b.CH06,
    "utochneniya": b.CH07,
    "klyuchevye-slova": b.CH08,
    "kogda-slov-malo": b.CH09,
    "kak-zvuchit": b.CH10,
    "rassoglasovanie": c.CH11,
    "otrazhenie-chuvstva": c.CH12,
    "pauza-derzhit": c.CH13,
    "o-chem-molchal": c.CH14,
    "myagkiy-vopros": c.CH15,
    "tri-potoka": d.CH16,
    "ne-analitik": d.CH17,
    "granitsa-dogadki": d.CH18,
    "chto-dalshe": d.CH19,
}

WEEKS = [
    ("Неделя 1. Три слоя слушания",
     "Разберём, что такое слушание на самом деле: не молчание, а три потока информации одновременно. "
     "Поговорим об уровнях, о мифе активного слушания и о пяти привычках, которые разрушают разговор.",
     [("Модуль 1. Уровни и ошибки", "Где обычно застревает внимание.",
       [("tre-s-sloya", "Два разговора с одним человеком"),
        ("urovni-slushaniya", "Уровни, на которых можно слушать"),
        ("mif-aktivnogo", "Миф об активном слушании")]),
      ("Модуль 2. Что мешает", "Привычки, о которых мы не задумываемся.",
       [("pyat-oshibok", "Цена пяти ошибок"),
        ("sloy-slov", "Уровень, о котором мы уверены, что знаем")])]),
    ("Неделя 2. Слой слов",
     "Самый очевидный и самый обманчивый слой. Научимся пересказывать так, чтобы это помогало, "
     "уточнять без допроса и слышать слова, которые несут вес.",
     [("Модуль 1. Пересказ и уточнение", "Инструменты проверки понимания.",
       [("pereskaz", "Что значит пересказать своими словами"),
        ("utochneniya", "Искусство уточнять, не допрашивая")]),
      ("Модуль 2. Ключевые слова", "Где в рассказе спрятано главное.",
       [("klyuchevye-slova", "Слова, которые несут вес"),
        ("kogda-slov-malo", "Когда слоя слов недостаточно")])]),
    ("Неделя 3. Слой эмоций",
     "То, что слышно в голосе, но не в словах. Разберём рассогласование между словами и телом, "
     "искусство отражать чувство и роль паузы.",
     [("Модуль 1. Рассогласование", "Когда тело говорит другое.",
       [("kak-zvuchit", "Как звучит то, что происходит"),
        ("rassoglasovanie", "Когда человек говорит одно, а телом показывает другое")]),
      ("Модуль 2. Отражение и пауза", "Как отвечать на состояние.",
       [("otrazhenie-chuvstva", "Отражение чувства без присвоения"),
        ("pauza-derzhit", "Пауза, которую держит говорящий")])]),
    ("Неделя 4. Слой умолчаний",
     "Самое сложное: то, чего в разговоре не было. Научимся замечать пропуски, не додумывать их "
     "и задавать мягкие вопросы.",
     [("Модуль 1. О чём не сказали", "Пропуски и обходы.",
       [("o-chem-molchal", "О чём человек не сказал"),
        ("myagkiy-vopros", "Мягкий вопрос вместо допроса")]),
      ("Модуль 2. Сборка", "Как всё соединяется в живом разговоре.",
       [("tri-potoka", "Когда слои идут одновременно"),
        ("ne-analitik", "Разговор, в котором вы не аналитик"),
        ("granitsa-dogadki", "Граница между пониманием и догадкой")])]),
]

weeks = []
for title, summary, mods in WEEKS:
    modules = []
    for mtitle, mtext, chs in mods:
        chapters = []
        for slug, ctitle in chs:
            if slug not in T:
                raise SystemExit("нет текста: " + slug)
            chapters.append((slug, ctitle, T[slug]))
        modules.append({"title": mtitle, "text": mtext, "chapters": chapters})
    weeks.append({"title": title, "summary": summary, "modules": modules})

total = sum(len(m["chapters"]) for w in weeks for m in w["modules"])
print("глав в неделях:", total, "| всего:", total + 2)

IF = load("scripts/sources/_listen/if_.py", "iff")
INTRO = IF.INTRO

FINAL = d.CH19.replace("## Что делать со всем этим знанием", "## Что делать со всем этим знанием")

tmp = "scripts/_work/_listen_build.py"
with open(tmp, "w", encoding="utf-8") as f:
    f.write("# -*- coding: utf-8 -*-\n")
    f.write("INTRO = " + repr(INTRO) + "\n")
    f.write("FINAL = " + repr(IF.FINAL) + "\n")
    f.write("COURSE = " + repr({
        "slug": "listen-deep",
        "description": (
            "Курс о том, как слушать человека, а не только его слова. Мы разберём три слоя "
            "разговора — содержание, эмоции и умолчания — и научимся переключаться между ними, "
            "не превращая беседу в анализ. Отдельное внимание уделим границам: где понимание "
            "заканчивается и начинается догадка за собеседника."
        ),
        "audience": [
            "Тем, кто замечает, что слушает, но не понимает собеседника",
            "Руководителям и коллегам, работающим с чужими проблемами",
            "Тем, кто устал от советов в духе «перефразируй и кивай»",
            "Читателям, которым важны близкие разговоры без недоразумений",
        ],
        "outcomes": [
            "Различать три слоя разговора и понимать, какой из них сейчас главный",
            "Проверять понимание пересказом и уточнять без превращения в допрос",
            "Замечать рассогласование между словами и состоянием",
            "Отличать понимание от догадки и не приписывать человеку чужие чувства",
            "Держать паузу и давать собеседнику договорить",
        ],
        "further": [
            "Джон Готтман, «Семь принципов счастливого брака» — о слушании в близких отношениях",
            "Маршалл Розенберг, «Язык жизни. Ненасильственное общение»",
            "Дебора Таннен, «Ты просто меня не понимаешь» — о разных стилях говорения",
            "Карл Роджерс, «Становление личности» — об эмпатическом слушании",
        ],
        "sources": [],
        "weeks": weeks,
    }) + "\n")

build(tmp)
