import { createFileRoute, Link, notFound } from "@tanstack/react-router";
import { useEffect } from "react";
import { Clock, Star, Users, BookOpen, GraduationCap } from "lucide-react";
import { categories, teacherFor, chaptersLabel } from "@/data/catalog-meta";
import { CourseCard } from "@/components/site/chrome";
import { Breadcrumbs, type Crumb } from "@/components/site/breadcrumbs";
import { FullProgram } from "@/components/course/FullProgram";
import { track } from "@/lib/analytics";
import { loadCourseOutline, loadCourseProgram } from "@/lib/content";
import { useCourseProgress } from "@/lib/progress";
import { breadcrumbJsonLd, courseJsonLd, pageHead } from "@/lib/seo";

export const Route = createFileRoute("/courses/$slug")({
  loader: async ({ params }) => {
    // Список курсов и программы грузятся по требованию, а не входят в общий бандл.
    const { courses } = await import("@/data/catalog");
    const course = courses.find((c) => c.slug === params.slug);
    if (!course) throw notFound();
    const outline = await loadCourseOutline(course.slug);
    return {
      course,
      fc: outline,
      program: outline ? [] : await loadCourseProgram(course),
      more: courses
        .filter((x) => x.slug !== course.slug && x.category === course.category)
        .slice(0, 3),
    };
  },
  head: ({ loaderData }) => {
    if (!loaderData) {
      return {
        meta: [
          { title: "Курс не найден — LIFE CRAFT" },
          { name: "robots", content: "noindex,nofollow" },
        ],
      };
    }
    const { course, fc } = loaderData;
    const cat = categories.find((item) => item.slug === course.category);
    const path = `/courses/${course.slug}`;
    const crumbs = [
      { name: "Главная", path: "/" },
      { name: "Каталог", path: "/catalog" },
      ...(cat ? [{ name: cat.title, path: `/directions/${cat.slug}` }] : []),
      { name: course.title, path },
    ];
    return pageHead({
      title: `${course.title} — курс LIFE CRAFT`,
      description: course.subtitle,
      path,
      type: "article",
      indexable: Boolean(fc),
      jsonLd: fc
        ? [
            courseJsonLd({ title: course.title, subtitle: course.subtitle, path }),
            breadcrumbJsonLd(crumbs),
          ]
        : breadcrumbJsonLd(crumbs),
    });
  },
  component: CoursePage,
  notFoundComponent: () => <Missing />,
  errorComponent: () => <Missing />,
});

function Missing() {
  return (
    <main className="mx-auto max-w-3xl px-6 py-24 text-center">
      <h1 className="text-4xl font-semibold">Такого курса нет</h1>
      <Link to="/catalog" className="mt-6 inline-block font-semibold text-primary">
        В каталог →
      </Link>
    </main>
  );
}

function CoursePage() {
  const { course: c, fc, program, more } = Route.useLoaderData();
  const cat = categories.find((x) => x.slug === c.category);
  const t = teacherFor(c);
  const duration = c.duration;
  const lessons = c.lessons;
  const progress = useCourseProgress(c.slug);
  const chapterToStart = progress.last ?? "intro";

  useEffect(() => {
    track("course_view", {
      slug: c.slug,
      category: c.category,
      has_text: Boolean(fc),
    });
  }, [c.slug, c.category, fc]);
  const crumbs: Crumb[] = [
    { label: "Главная", href: "/" },
    { label: "Каталог", href: "/catalog" },
    ...(cat ? [{ label: cat.title, href: `/directions/${cat.slug}` }] : []),
    { label: c.title },
  ];
  return (
    <main>
      <div className="mx-auto max-w-7xl px-6 pt-8">
        <Breadcrumbs items={crumbs} />
      </div>
      <section className="glow-bg">
        <div className="mx-auto grid max-w-7xl gap-10 px-6 py-16 md:grid-cols-[1.6fr_1fr] md:py-20">
          <div>
            {cat && (
              <Link
                to="/directions/$slug"
                params={{ slug: cat.slug }}
                className="text-xs font-semibold uppercase tracking-[0.25em] text-accent-text"
              >
                {cat.title}
              </Link>
            )}
            <p className="mt-4 w-fit rounded-full bg-secondary px-3 py-1 text-xs font-medium">
              {fc ? "Текст доступен" : "Курс готовится"}
            </p>
            <h1 className="mt-4 text-5xl font-semibold leading-[0.95] md:text-7xl">{c.title}</h1>
            <p className="mt-5 max-w-xl text-lg text-muted-foreground">{c.subtitle}</p>
            <div className="mt-8 flex flex-wrap gap-6 text-sm text-muted-foreground">
              <span className="flex items-center gap-2">
                <Clock className="h-4 w-4" />
                {fc ? duration : `План: ${duration}`}
              </span>
              <span className="flex items-center gap-2">
                <BookOpen className="h-4 w-4" />
                {fc ? chaptersLabel(lessons) : "Полный текст готовится"}
              </span>
              <span className="flex items-center gap-2">
                <Star aria-hidden="true" className="h-4 w-4 fill-accent-text text-accent-text" />
                <span className="sr-only">Рейтинг </span>
                {c.rating}
                <span className="sr-only"> из 5</span>
              </span>
              <span className="flex items-center gap-2">
                <Users className="h-4 w-4" />
                {c.students.toLocaleString("ru-RU")} учеников
              </span>
              <span className="flex items-center gap-2">
                <GraduationCap className="h-4 w-4" />
                {c.level}
              </span>
            </div>
            {c.category === "psychology" && (
              <p className="mt-8 max-w-xl rounded-xl border border-border bg-secondary/40 p-4 text-xs text-muted-foreground">
                Материалы носят образовательный характер и не являются медицинской или
                психотерапевтической услугой.
              </p>
            )}
          </div>
          <aside className="h-fit rounded-2xl border border-border bg-card p-8 shadow-card">
            <p className="text-sm text-muted-foreground">Доступ</p>
            <p className="mt-1 text-4xl font-bold">{fc ? "Бесплатно" : "Скоро"}</p>
            {fc ? (
              <Link
                to="/courses/$slug/$chapter"
                params={{ slug: c.slug, chapter: chapterToStart }}
                className="mt-6 block rounded-full bg-accent px-6 py-4 text-center font-semibold text-accent-foreground transition hover:-translate-y-0.5"
              >
                {progress.last ? "Продолжить чтение" : "Начать читать"}
              </Link>
            ) : (
              <a
                href="#program"
                className="mt-6 block rounded-full bg-accent px-6 py-4 text-center font-semibold text-accent-foreground transition hover:-translate-y-0.5"
              >
                Посмотреть программу
              </a>
            )}
            {fc && progress.completed.length > 0 && (
              <div className="mt-5">
                <div className="h-1.5 overflow-hidden rounded-full bg-secondary">
                  <div
                    className="h-full bg-accent-text"
                    style={{
                      width: `${Math.min(100, (progress.completed.length / lessons) * 100)}%`,
                    }}
                  />
                </div>
                <p className="mt-2 text-center text-xs text-muted-foreground">
                  Прочитано {progress.completed.length} из {lessons} глав
                </p>
              </div>
            )}
            <p className="mt-4 text-center text-xs text-muted-foreground">
              {fc
                ? "Сейчас полный текст открыт без регистрации и оплаты. Покупка курсов пока недоступна."
                : "Пока доступна только программа. Полный текст готовится; запись и оплата ещё не открыты."}
            </p>
          </aside>
        </div>
      </section>
      <section
        id="program"
        className="mx-auto grid max-w-7xl scroll-mt-24 gap-12 px-6 py-16 md:grid-cols-[1.6fr_1fr]"
      >
        {fc ? (
          <FullProgram slug={c.slug} fc={fc} />
        ) : (
          <div>
            <h2 className="text-4xl font-semibold">План программы</h2>
            <p className="mt-4 text-muted-foreground">
              Это предварительная программа, а не готовые главы. Содержание и продолжительность
              могут уточняться при подготовке текста.
            </p>
            <ol className="mt-8">
              {program.map((m, i) => (
                <li key={m.title} className="flex gap-6 border-b border-border py-6">
                  <span className="font-display text-2xl text-accent-text">
                    {String(i + 1).padStart(2, "0")}
                  </span>
                  <div>
                    <h3 className="text-xl font-semibold">{m.title}</h3>
                    <p className="mt-1 text-muted-foreground">{m.text}</p>
                    {m.lessons && (
                      <ul className="mt-3 space-y-1.5 text-sm">
                        {m.lessons.map((l) => (
                          <li key={l} className="flex gap-2">
                            <span className="text-accent-text">—</span>
                            {l}
                          </li>
                        ))}
                      </ul>
                    )}
                  </div>
                </li>
              ))}
            </ol>
          </div>
        )}
        <div>
          <h2 className="text-4xl font-semibold">Автор</h2>
          <div className="mt-8 rounded-2xl bg-secondary/60 p-7">
            <div className="grid h-14 w-14 place-items-center rounded-full bg-primary font-display text-2xl text-accent">
              {t.name[0]}
            </div>
            <p className="mt-4 text-xl font-semibold">{t.name}</p>
            <p className="mt-1 text-sm text-muted-foreground">{t.role}</p>
          </div>
        </div>
      </section>
      <section className="bg-secondary/60 py-16">
        <div className="mx-auto max-w-7xl px-6">
          <h2 className="mb-8 text-4xl font-semibold">Вам может понравиться</h2>
          <div className="grid gap-6 md:grid-cols-3">
            {more.map((x) => (
              <CourseCard key={x.slug} c={x} />
            ))}
          </div>
        </div>
      </section>
    </main>
  );
}
