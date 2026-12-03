# -*- coding: utf-8 -*-
"""Собирает памятку LIFE CRAFT по всем этапам S0–S12 из плана и реестра задач."""
import json
import os

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

BASE = r"C:\Users\vladv\OneDrive\Рабочий стол\САЙТ БАБЛО\Life Craft DeepSeek"
OUT_DIR = os.path.join(BASE, "project", "02-отчёты")
OUT = os.path.join(OUT_DIR, "LIFE-CRAFT-памятка-все-этапы.docx")

ACCENT = RGBColor(0x8A, 0x5A, 0x24)
GREY = RGBColor(0x55, 0x55, 0x55)

# ---------------------------------------------------------------- данные

STAGES = [
    ("S0", "Стабилизация репозитория и процессов", "M1", 5.0, 8),
    ("S1", "Доверие и юридический минимум", "M1", 6.5, 10),
    ("S2", "SEO-гигиена и управление индексацией", "M1", 9.5, 12),
    ("S3", "Доступность до WCAG 2.2 AA", "M1", 8.5, 12),
    ("S4", "Производительность: изображения, шрифты, загрузка", "M1", 6.5, 9),
    ("S5", "Контентная архитектура: вынести тексты из бандла", "M2", 12.5, 10),
    ("S6", "Обучение и аккаунты", "M2", 13.5, 8),
    ("S7", "Аналитика и измерение north-star", "M2", 4.0, 4),
    ("S8", "Монетизация: доступ и платежи", "M3", 15.0, 9),
    ("S9", "Админка и редакционный контур", "M4", 13.5, 8),
    ("S10", "Контент-производство", "Постоянно", None, 8),
    ("S11", "Качество, мониторинг, безопасность", "M4", 8.5, 8),
    ("S12", "Запуск и пост-запуск", "M5", 5.5, 8),
]

STAGE_GOAL = {
    "S0": "Проект предсказуемо собирается и проверяется; один пакетный менеджер, зелёный CI.",
    "S1": "Нет недостоверных утверждений; закрыт юридический минимум.",
    "S2": "Индексация под контролем, canonical, sitemap, корректные сниппеты.",
    "S3": "Сайт читаем и управляем: контраст AA, заголовки, skip-link, клавиатура.",
    "S4": "Лёгкие страницы: изображения, шрифты, без блокирующих запросов.",
    "S5": "Контент вне JS-бандла; Worker укладывается в лимит.",
    "S6": "Аккаунты, прогресс по главам, «продолжить чтение».",
    "S7": "События воронки и north-star метрика, consent-first.",
    "S8": "Оплата, entitlements, чеки, возвраты.",
    "S9": "Курсы и заказы ведутся из админки без правок кода.",
    "S10": "Довести покрытие контентом и обеспечить проверяемость текстов.",
    "S11": "E2E, визуальные тесты, мониторинг, бэкапы, безопасность.",
    "S12": "Домен, поддержка, SEO-прогон, первые две недели.",
}

# Статусы из реестра LIFE-CRAFT-tasks-2026-11-29.xlsx (лист «Задачи»)
STATUS = {
    "S0": {"Готово": 8},
    "S1": {"Готово": 8, "На проверке": 2},
    "S2": {"Готово": 10, "Отложено": 2},
    "S3": {"Готово": 11, "На проверке": 1},
    "S4": {"Готово": 8, "Отложено": 1},
    "S5": {"Готово": 10},
    "S6": {"На проверке": 6, "Не начато": 2},
    "S7": {"Готово": 3, "Отложено": 1},
    "S8": {"Не начато": 9},
    "S9": {"Не начато": 8},
    "S10": {"Не начато": 8},
    "S11": {"Не начато": 8},
    "S12": {"Не начато": 8},
}

# Открытые вопросы / что осталось — из примечаний реестра и MEMO
LEFT = {
    "S0": [["S0-06", "Первый прогон CI — после пуша в GitHub", "нужен доступ"]],
    "S1": [
        ["S1-07", "Черновики оферты и политики ПД готовы, нужен юрист", "юрист"],
        ["S1-08", "Реквизиты-заглушки, нужны реальные ИНН и адрес", "юрлицо"],
    ],
    "S2": [
        ["S2-11", "Search Console и Вебмастер — нужен домен", "домен"],
        ["S2-12", "Редиректы www/http — нужна настройка Cloudflare", "домен"],
    ],
    "S3": [["S3-12", "LHCI a11y 6/6 = 100; ручной VoiceOver не проведён", "устройство"]],
    "S4": [["S4-09", "WebPageTest на реальном мобильном", "стенд"]],
    "S5": [],
    "S6": [
        ["S6-01…04,07,08", "Cloud не включён — облачный режим не проверен", "Cloud"],
        ["S6-05", "Закладки — после запуска", "scope"],
        ["S6-06", "Рассылка — после запуска", "scope"],
    ],
    "S7": [["S7-03", "Дашборд north-star — нужна таблица событий после Cloud", "Cloud"]],
    "S8": [["S8-01…09", "Не начато: нет провайдера, модели цен и юрлица", "решение владельца"]],
    "S9": [["S9-01…08", "Не начато: ждёт S6 (Cloud) и S8", "зависимость"]],
    "S10": [["S10-01…08", "Не начато: нет редакторов и фактчек-процесса", "люди"]],
    "S11": [["S11-01…08", "Не начато: частично нужны аккаунты Sentry/uptime", "аккаунты"]],
    "S12": [["S12-01…08", "Не начато: после закрытия M4", "зависимость"]],
}

MILESTONES = [
    ("M1", "Безопасный публичный сайт", "S0–S4",
     "Можно показывать людям и открывать для индексации: нет вымысла, контраст AA, "
     "изображения и шрифты оптимизированы, SEO-гигиена, зелёный CI."),
    ("M2", "Измеримый продукт", "S5–S7",
     "Контент вне бандла, есть аккаунты, прогресс и аналитика north-star; "
     "сайт выдерживает рост контента."),
    ("M3", "Платная версия", "S8",
     "Можно купить доступ, получить его после оплаты, оформить чек и возврат."),
    ("M4", "Управляемый продукт", "S9, S11",
     "Контент и заказы ведутся из админки; есть E2E, мониторинг, бэкапы и проверка безопасности."),
    ("M5", "Запуск", "S12",
     "Домен, поддержка, финальный SEO и план итераций; продукт живёт без ручных правок кода."),
]

CALENDAR = [
    ("1–3", "S0, S1, S2", "Каркас: PM, CI, честные данные, индексация"),
    ("3–5", "S3, S4", "Доступность и вес страниц → M1"),
    ("4–7", "S5", "Контент вне бандла"),
    ("6–10", "S6, S7", "Аккаунты, прогресс, аналитика → M2"),
    ("10–14", "S8", "Платежи и доступ → M3"),
    ("12–16", "S9, S11", "Админка, тесты, мониторинг → M4"),
    ("14–16", "S12", "Домен, поддержка, запуск → M5"),
    ("1–16+", "S10", "Контент-производство параллельно"),
]

RULES = [
    "Только Bun: bun install и bun run; никаких package-lock.json и pnpm-lock.yaml.",
    "Индексация закрыта: VITE_PUBLIC_INDEXING=false, открывать только перед запуском.",
    "SEO только через pageHead() из src/lib/seo.ts; canonical и robots вручную не писать.",
    "Контент только в public/content/**/*.json, читать через src/lib/content.ts; JSON не импортировать.",
    "Названия и описания курсов — только в src/data/catalog.ts и catalog-meta.ts.",
    "Серверные импорты — только внутри createIsomorphicFn.",
    "fullStats — bun run content:stats; sitemap — bun run sitemap.",
    "Иллюстрации — только scripts/optimize-images.ts; рядом .avif и -640.",
    "Шрифты локальные; public/_headers — единственный источник cache/security-заголовков.",
    "Supabase грузить лениво; прогресс только через RPC; user_id из клиента не передавать.",
    "Схема БД — db/migrations/; supabase/migrations/ не трогать.",
    "Аналитика только после согласия, без ПД и рекламных cookie.",
    "Не переписывать опубликованную историю Lovable (никаких force-push/rebase/amend).",
]

COMMANDS = [
    ("bun install", "установка зависимостей (единственный пакетный менеджер)"),
    ("bun run dev", "дев-сервер на 127.0.0.1:5173"),
    ("bun run typecheck && bun run test && bun run lint && bun run format:check", "гейт качества"),
    ("bun run build", "сборка Cloudflare Worker"),
    ("bun run build:node && bun run preview", "локальный Node-preview"),
    ("bun run test:a11y", "Lighthouse a11y"),
    ("bun run test:perf", "Lighthouse perf"),
    ("bun run content:stats", "пересобрать fullStats из public/content"),
    ("bun run sitemap", "пересобрать sitemap"),
    ("bun run test:smoke", "каталог → курс → глава → прогресс → экспорт"),
]

# ---------------------------------------------------------------- форматирование


def shade(cell, hex_color):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    tc_pr.append(shd)


def set_repeat_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    tr_pr.append(el)


def set_col_widths(table, widths):
    """python-docx: ширину задаём и на колонку, и на каждую ячейку."""
    table.autofit = False
    tblPr = table._tbl.tblPr
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)
    if widths:
        for idx, w in enumerate(widths):
            if idx < len(table.columns):
                table.columns[idx].width = w
        for row in table.rows:
            for idx, cell in enumerate(row.cells):
                if idx < len(widths):
                    cell.width = widths[idx]


def style_table(table, widths=None):
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    for row in table.rows:
        for idx, cell in enumerate(row.cells):
            if widths and idx < len(widths):
                cell.width = widths[idx]
            for p in cell.paragraphs:
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.space_before = Pt(2)
                for run in p.runs:
                    run.font.size = Pt(9)
    set_col_widths(table, widths)


def header_row(table):
    row = table.rows[0]
    for cell in row.cells:
        shade(cell, "EFE7DC")
        for p in cell.paragraphs:
            for run in p.runs:
                run.bold = True
                run.font.size = Pt(9)
    set_repeat_header(row)


def para(doc, text, size=10, bold=False, italic=False, color=None,
         space_after=6, align=None):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color is not None:
        run.font.color.rgb = color
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(0)
    if align is not None:
        p.alignment = align
    return p


def bullet(doc, text, size=10):
    p = doc.add_paragraph(text, style="List Bullet")
    for run in p.runs:
        run.font.size = Pt(size)
    p.paragraph_format.space_after = Pt(3)
    return p


def table(doc, headers, rows, widths=None, mono_cols=()):
    t = doc.add_table(rows=1, cols=len(headers))
    for i, h in enumerate(headers):
        t.rows[0].cells[i].text = str(h)
    for r in rows:
        cells = t.add_row().cells
        for i, v in enumerate(r):
            cells[i].text = "" if v is None else str(v)
            if i in mono_cols:
                for p in cells[i].paragraphs:
                    for run in p.runs:
                        run.font.name = "Consolas"
                        run.font.size = Pt(8)
    style_table(t, widths)
    header_row(t)
    return t


def status_text(stage):
    s = STATUS.get(stage, {})
    if not s:
        return ""
    parts = []
    for key in ("Готово", "На проверке", "Не начато", "Отложено"):
        if key in s:
            parts.append(f"{key} {s[key]}")
    return " · ".join(parts)


def status_done(stage):
    """Готовность этапа по реестру: готово / всего, отдельно — на проверке."""
    s = STATUS.get(stage, {})
    total = sum(s.values())
    if not total:
        return ""
    done = s.get("Готово", 0)
    check = s.get("На проверке", 0)
    if done == total:
        return f"{done}/{total} ✓"
    if check:
        return f"{done}/{total} (+{check} на проверке)"
    if done == 0 and check == 0:
        return f"0/{total}"
    return f"{done}/{total}"


# ---------------------------------------------------------------- документ


def build():
    doc = Document()

    # базовый шрифт и язык
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(10)
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    rfonts.set(qn("w:eastAsia"), "Calibri")

    sec = doc.sections[0]
    sec.orientation = WD_ORIENT.PORTRAIT
    sec.top_margin = Cm(1.8)
    sec.bottom_margin = Cm(1.8)
    sec.left_margin = Cm(1.9)
    sec.right_margin = Cm(1.9)

    # титул
    para(doc, "LIFE CRAFT", size=11, bold=True, color=ACCENT, space_after=2)
    para(doc, "Памятка по всем этапам", size=22, bold=True, space_after=4)
    para(doc, "План S0–S12, статусы задач и последовательность работ",
         size=11, color=GREY, space_after=10)
    para(doc, "Дата: 2 декабря 2026 · Основа: LIFE-CRAFT-plan-2026-11-29.md и "
              "реестр LIFE-CRAFT-tasks-2026-11-29.xlsx (114 задач)",
         size=9, color=GREY, italic=True, space_after=14)

    # 1. Сводка
    doc.add_heading("1. Где мы сейчас", level=1)
    para(doc, "Коротко: технический фундамент готов. Этапы S0–S5 закрыты полностью, "
              "S6 и S7 работают в локальном режиме, S8–S12 не начаты. "
              "Сайт сознательно закрыт от индексации до 100% готовности.",
         size=10)

    table(doc,
          ["Показатель", "Значение"],
          [["Этапы", "S0–S5 закрыты · S6–S7 локально · S8–S12 не начаты"],
           ["Контент", "24 полных курса, 400 глав, 946 программ, 97 иллюстраций"],
           ["Тесты", "42/42 зелёные"],
           ["Основной бандл", "108,8 КБ gzip"],
           ["Серверный Worker", "475 КБ raw / 87 КБ gzip"],
           ["Доступность", "Lighthouse a11y 8/8 = 100"],
           ["Производительность", "Lighthouse perf 4/4 ≥ 0,9"],
           ["Гейт CI", "typecheck · test · lint · format:check · build — зелёный"],
           ["Индексация", "закрыта (VITE_PUBLIC_INDEXING=false)"]],
          widths=[Cm(4.6), Cm(12.0)])

    para(doc, "", space_after=4)
    para(doc, "Реестр задач: 58 готово · 9 на проверке · 43 не начато · 4 отложено "
              "(всего 114).", size=10, bold=True)

    # 2. Таблица этапов
    doc.add_page_break()
    doc.add_heading("2. Все этапы: сводная таблица", level=1)
    para(doc, "Этапы идут по зависимостям. Вехи M1–M5 — это ворота: следующий блок "
              "не начинается, пока веха не закрыта. Общая оценка — 108,5 человеко-дня "
              "без контент-производства.", size=10)

    rows = []
    for code, name, milestone, days, cnt in STAGES:
        rows.append([code, name, milestone,
                     "—" if days is None else f"{days:g}", cnt,
                     status_done(code)])
    rows.append(["ИТОГО", "", "", "108,5", 114, "58 готово"])
    table(doc, ["Этап", "Название", "Веха", "Дни", "Задач", "Статус"],
          rows, widths=[Cm(1.3), Cm(6.4), Cm(2.0), Cm(1.2), Cm(1.3), Cm(3.8)])

    # 3. Вехи
    doc.add_heading("3. Вехи и критерии приёмки", level=1)
    table(doc, ["Веха", "Название", "Этапы", "Критерий приёмки"],
          [[m[0], m[1], m[2], m[3]] for m in MILESTONES],
          widths=[Cm(1.3), Cm(3.6), Cm(1.9), Cm(9.8)])

    # 4. Календарь
    doc.add_heading("4. Календарь", level=1)
    table(doc, ["Недели", "Этапы", "Что происходит"],
          [[c[0], c[1], c[2]] for c in CALENDAR],
          widths=[Cm(1.8), Cm(2.8), Cm(12.0)])
    para(doc, "Итого ~16 недель до запуска при двух разработчиках (или ~28 недель при одном) "
              "плюс параллельное производство контента.", size=9, italic=True,
         color=GREY, space_after=6)

    # 5. Подробно по этапам
    doc.add_page_break()
    doc.add_heading("5. Этапы подробно", level=1)
    para(doc, "По каждому этапу: цель, статус в реестре, что уже сделано и что осталось "
              "и кто блокирует.", size=10)

    for code, name, milestone, days, cnt in STAGES:
        h = doc.add_heading(f"{code}. {name}", level=2)
        for run in h.runs:
            run.font.size = Pt(13)
            run.font.color.rgb = ACCENT

        meta = f"Веха: {milestone} · Оценка: " + \
               ("постоянно" if days is None else f"{days:g} чел.-дн.") + \
               f" · Задач: {cnt} · {status_text(code)}"
        para(doc, meta, size=9, color=GREY, space_after=4)
        para(doc, STAGE_GOAL.get(code, ""), size=10, space_after=4)

        left = LEFT.get(code, [])
        if left:
            lh = doc.add_paragraph()
            r = lh.add_run("Что осталось:")
            r.bold = True
            r.font.size = Pt(9.5)
            lh.paragraph_format.space_after = Pt(2)
            for item in left:
                task_id, what, blocker = item
                txt = f"{task_id} — {what}"
                if blocker:
                    txt += f"  [{blocker}]"
                bullet(doc, txt, size=9.5)
        doc.add_paragraph().paragraph_format.space_after = Pt(2)

    # 6. Правила
    doc.add_page_break()
    doc.add_heading("6. Жёсткие правила (нарушать нельзя)", level=1)
    for i, rule in enumerate(RULES, 1):
        bullet(doc, rule, size=10)

    # 7. Команды
    doc.add_heading("7. Команды", level=1)
    table(doc, ["Команда", "Что делает"],
          [[c[0], c[1]] for c in COMMANDS],
          widths=[Cm(8.6), Cm(8.0)], mono_cols=(0,))

    # 8. Ближайшие шаги
    doc.add_heading("8. Что делать дальше", level=1)
    steps = [
        "S11 без внешних сервисов — ближайший безопасный шаг: E2E Playwright "
        "(уже установлен), visual regression, a11y-регрессия, CSP.",
        "Параллельно можно начинать S10 (контент): нужны редакторы и фактчек-процесс.",
        "S8 (оплата) — только после решения владельца о провайдере, модели цен и юрлице.",
        "Включить Lovable Cloud — откроет S6-облако, S7-дашборд, S9-админку и бэкапы.",
        "Юрист: тексты оферты и политики ПД (S1-07), реальные реквизиты (S1-08).",
        "Домен и Search Console — откроют S2-11, S2-12 и S12-01.",
    ]
    for s in steps:
        bullet(doc, s, size=10)

    para(doc, "", space_after=8)
    para(doc, "Сайт не публикуем, пока не закрыты S8–S12, юридическая проверка, "
              "Cloud и домен.", size=10, bold=True, color=ACCENT)

    doc.save(OUT)
    return OUT


if __name__ == "__main__":
    path = build()
    print("SAVED:", path)
    print("BYTES:", os.path.getsize(path))
