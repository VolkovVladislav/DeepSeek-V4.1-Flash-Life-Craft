import { Link } from "@tanstack/react-router";
import type { CourseOutline } from "@/data/content-types";
import { Prose } from "./Prose";

export function FullProgram({ slug, fc }: { slug: string; fc: CourseOutline }) {
  let n = 0;
  return (
    <div className="space-y-14">
      <div>
        <h2 className="text-4xl font-semibold">О курсе</h2>
        <p className="mt-5 text-lg text-muted-foreground">{fc.description}</p>
        <div className="mt-8 grid gap-6 md:grid-cols-2">
          <div className="rounded-2xl bg-secondary/60 p-6">
            <h3 className="text-xl font-semibold">Для кого</h3>
            <ul className="mt-3 space-y-2 text-sm">
              {fc.audience.map((a) => (
                <li key={a} className="flex gap-2">
                  <span className="text-accent-text">—</span>
                  {a}
                </li>
              ))}
            </ul>
          </div>
          <div className="rounded-2xl bg-secondary/60 p-6">
            <h3 className="text-xl font-semibold">Что вы поймёте</h3>
            <ul className="mt-3 space-y-2 text-sm">
              {fc.outcomes.map((a) => (
                <li key={a} className="flex gap-2">
                  <span className="text-accent-text">—</span>
                  {a}
                </li>
              ))}
            </ul>
          </div>
        </div>
        <Link
          to="/courses/$slug/$chapter"
          params={{ slug, chapter: "intro" }}
          className="mt-8 inline-block rounded-full bg-primary px-6 py-3 font-semibold text-primary-foreground"
        >
          Начать читать →
        </Link>
      </div>
      <div>
        <h2 className="text-4xl font-semibold">Программа по неделям</h2>
        <div className="mt-8 space-y-10">
          {fc.weeks.map((w) => (
            <section key={w.title} className="border-t border-border pt-6">
              <p className="text-xs font-semibold uppercase tracking-[0.25em] text-accent-text">
                {w.hours}
              </p>
              <h3 className="mt-2 text-2xl font-semibold">{w.title}</h3>
              <p className="mt-2 text-muted-foreground">{w.summary}</p>
              {w.modules.map((m) => (
                <div key={m.title} className="mt-6">
                  <h4 className="font-semibold">{m.title}</h4>
                  <p className="mt-1 text-sm text-muted-foreground">{m.text}</p>
                  <ul className="mt-3 space-y-1">
                    {m.chapters.map((c) => (
                      <li key={c.slug}>
                        <Link
                          to="/courses/$slug/$chapter"
                          params={{ slug, chapter: c.slug }}
                          className="flex items-baseline gap-3 rounded-lg px-3 py-2 hover:bg-secondary/60"
                        >
                          <span className="font-display text-lg text-accent-text">
                            {String(++n).padStart(2, "0")}
                          </span>
                          <span className="flex-1">{c.title}</span>
                          <span className="text-xs text-muted-foreground">{c.minutes} мин</span>
                        </Link>
                      </li>
                    ))}
                  </ul>
                </div>
              ))}
            </section>
          ))}
        </div>
      </div>
      <div>
        <h2 className="text-3xl font-semibold">Что почитать и посмотреть дальше</h2>
        <div className="mt-5">
          <Prose md={fc.further.map((x) => `- ${x}`).join("\n")} />
        </div>
      </div>
      <div>
        <h2 className="text-3xl font-semibold">Источники</h2>
        <div className="mt-5 text-sm">
          <Prose md={fc.sources.map((x, i) => `${i + 1}. ${x}`).join("\n")} />
        </div>
      </div>
    </div>
  );
}
