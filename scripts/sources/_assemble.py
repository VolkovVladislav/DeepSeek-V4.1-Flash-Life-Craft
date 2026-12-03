# -*- coding: utf-8 -*-
"""Сборщик файла-источника из текстовых чанков.

Чанк: строки, начинающиеся с '@@@ slug | Заголовок', затем тело главы.
Запуск: python _assemble.py <spec_module.py> <out.py> chunk1.txt chunk2.txt ...
spec_module определяет SLUG, DESCRIPTION, AUDIENCE, OUTCOMES, FURTHER, SOURCES, WEEKS.
WEEKS: [(week_title, summary, [(module_title, module_text, [slug, ...]), ...]), ...]
"""
import importlib.util
import re
import sys


def load_chunks(paths):
    texts = {}
    order = []
    for p in paths:
        raw = open(p, encoding="utf-8").read()
        parts = re.split(r"(?m)^@@@ ", raw)
        for part in parts:
            if not part.strip():
                continue
            head, _, body = part.partition("\n")
            slug, _, title = head.partition("|")
            slug = slug.strip()
            title = title.strip()
            body = body.strip()
            if not slug:
                continue
            if slug in texts:
                raise SystemExit(f"дубль slug: {slug}")
            texts[slug] = (title, body)
            order.append(slug)
    return texts, order


def main():
    spec_path, out_path = sys.argv[1], sys.argv[2]
    chunks = sys.argv[3:]
    spec = importlib.util.spec_from_file_location("spec", spec_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    texts, order = load_chunks(chunks)

    used = set()
    weeks_src = []
    for wtitle, wsummary, modules in mod.WEEKS:
        mods_src = []
        for mtitle, mtext, slugs in modules:
            chs = []
            for s in slugs:
                if s not in texts:
                    raise SystemExit(f"нет текста для главы {s}")
                t, b = texts[s]
                chs.append((s, t, b))
                used.add(s)
            mods_src.append((mtitle, mtext, chs))
        weeks_src.append((wtitle, wsummary, mods_src))

    if "intro" not in texts or "final" not in texts:
        raise SystemExit("нужны intro и final")
    used.update({"intro", "final"})
    unused = [s for s in order if s not in used]
    if unused:
        raise SystemExit(f"лишние тексты: {unused}")

    out = ["# -*- coding: utf-8 -*-",
           '"""Курс «%s»."""' % mod.COURSE_TITLE,
           "",
           "INTRO = %r" % texts["intro"][1],
           "",
           "FINAL = %r" % texts["final"][1],
           "",
           "COURSE = {",
           '    "slug": %r,' % mod.SLUG,
           '    "description": %r,' % mod.DESCRIPTION,
           '    "audience": [']
    for a in mod.AUDIENCE:
        out.append("        %r," % a)
    out.append("    ],")
    out.append('    "outcomes": [')
    for o in mod.OUTCOMES:
        out.append("        %r," % o)
    out.append("    ],")
    out.append('    "further": [')
    for f in mod.FURTHER:
        out.append("        %r," % f)
    out.append("    ],")
    out.append('    "sources": [')
    for s in mod.SOURCES:
        out.append("        %r," % s)
    out.append("    ],")
    out.append('    "weeks": [')
    for wtitle, wsummary, mods in weeks_src:
        out.append("        {")
        out.append('            "title": %r,' % wtitle)
        out.append('            "summary": %r,' % wsummary)
        out.append('            "modules": [')
        for mtitle, mtext, chs in mods:
            out.append("                {")
            out.append('                    "title": %r,' % mtitle)
            out.append('                    "text": %r,' % mtext)
            out.append('                    "chapters": [')
            for s, t, b in chs:
                out.append("                        (%r, %r, %r)," % (s, t, b))
            out.append("                    ],")
            out.append("                },")
        out.append("            ],")
        out.append("        },")
    out.append("    ],")
    out.append("}")
    open(out_path, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    print(f"собрано: {out_path}, глав {len(used)}, символов {sum(len(texts[s][1]) for s in used)}")


if __name__ == "__main__":
    main()
