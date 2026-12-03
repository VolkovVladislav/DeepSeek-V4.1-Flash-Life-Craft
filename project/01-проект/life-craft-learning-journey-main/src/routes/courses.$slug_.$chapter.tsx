import { createFileRoute, Link, notFound } from "@tanstack/react-router";
import { useEffect } from "react";
import { ArrowLeft, ArrowRight, Clock } from "lucide-react";
import { useAuth } from "@/components/auth/context";
import { track } from "@/lib/analytics";
import { loadChapter, loadCourseOutline, readingOrder } from "@/lib/content";
import { markChapterCompleted, markChapterLast, useCourseProgress } from "@/lib/progress";
import { Prose } from "@/components/course/Prose";
import { Breadcrumbs } from "@/components/site/breadcrumbs";
import { breadcrumbJsonLd, chapterJsonLd, excerpt, pageHead } from "@/lib/seo";

export const Route = createFileRoute("/courses/$slug_/$chapter")({
  loader: async ({ params }) => {
    const { courses } = await import("@/data/catalog");
    const course = courses.find((c) => c.slug === params.slug);
    const outline = await loadCourseOutline(params.slug);
    if (!course || !outline) throw notFound();
    const order = readingOrder(outline);
    const i = order.findIndex((c) => c.slug === params.chapter);
    if (i < 0) throw notFound();
    const meta = order[i]!;
    const chapter = await loadChapter(params.slug, meta.slug);
    if (!chapter) throw notFound();
    // Соседним главам для навигации нужны только адрес и название — без полного текста.
    const link = (c: (typeof order)[number] | undefined) =>
      c ? { slug: c.slug, title: c.title } : undefined;
    return {
      course: {
        slug: course.slug,
        title: course.title,
        subtitle: course.subtitle,
        category: course.category,
      },
      ch: { ...meta, ...chapter },
      i,
      total: order.length,
      prev: link(order[i - 1]),
      next: link(order[i + 1]),
    };
  },
  head: ({ loaderData }) => {
    if (!loaderData) {
      return {
        meta: [
          { title: "Глава не найдена — LIFE CRAFT" },
          { name: "robots", content: "noindex,nofollow" },
        ],
      };
    }
    const { course, ch, next } = loaderData;
    const path = `/courses/${course.slug}/${ch.slug}`;
    const description = excerpt(ch.body);
    return pageHead({
      extraLinks: next
        ? [
            {
              rel: "prefetch",
              href: `/content/courses/${course.slug}/chapters/${next.slug}.json`,
            },
          ]
        : [],
      title: `${ch.title} — ${course.title} — LIFE CRAFT`,
      description,
      path,
      type: "article",
      jsonLd: [
        chapterJsonLd({
          title: ch.title,
          description,
          courseTitle: course.title,
          coursePath: `/courses/${course.slug}`,
          path,
        }),
        breadcrumbJsonLd([
          { name: "Главная", path: "/" },
          { name: "Каталог", path: "/catalog" },
          { name: course.title, path: `/courses/${course.slug}` },
          { name: ch.title, path },
        ]),
      ],
    });
  },
  component: ChapterPage,
  notFoundComponent: () => (
    <main className="mx-auto max-w-3xl px-6 py-24 text-center">
      <h1 className="text-4xl font-semibold">Такой главы нет</h1>
      <Link to="/catalog" className="mt-6 inline-block font-semibold text-primary">
        В каталог →
      </Link>
    </main>
  ),
});

function ChapterPage() {
  const { course, ch, i, total, prev, next } = Route.useLoaderData();
  const { session } = useAuth();
  const progress = useCourseProgress(course.slug);
  const done = progress.completed.includes(ch.slug);

  useEffect(() => {
    markChapterLast(course.slug, ch.slug, session?.user.id);
  }, [course.slug, ch.slug, session?.user.id]);

  useEffect(() => {
    track("chapter_start", { course: course.slug, chapter: ch.slug, index: i + 1 });
  }, [course.slug, ch.slug, i]);

  const handleComplete = async () => {
    if (done) return;
    await markChapterCompleted(course.slug, ch.slug, session?.user.id);
    track("chapter_complete", { course: course.slug, chapter: ch.slug });
    if (progress.completed.length + 1 >= total) {
      track("course_complete", { course: course.slug });
    }
  };

  return (
    <main className="mx-auto max-w-3xl px-6 py-14">
      <Breadcrumbs
        items={[
          { label: "Главная", href: "/" },
          { label: "Каталог", href: "/catalog" },
          { label: course.title, href: `/courses/${course.slug}` },
          { label: ch.title },
        ]}
      />
      <div className="mt-6 h-1 overflow-hidden rounded-full bg-secondary">
        <div className="h-full bg-accent" style={{ width: `${((i + 1) / total) * 100}%` }} />
      </div>
      <p className="mt-8 text-xs font-semibold uppercase tracking-[0.25em] text-accent-text">
        {"week" in ch && ch.week ? ch.week : `Глава ${i + 1} из ${total}`}
      </p>
      <h1 className="mt-3 text-4xl font-semibold leading-tight md:text-6xl">{ch.title}</h1>
      <p className="mt-4 flex items-center gap-2 text-sm text-muted-foreground">
        <Clock className="h-4 w-4" />
        около {ch.minutes} мин чтения · глава {i + 1} из {total}
      </p>
      <article className="mt-10">
        <Prose md={ch.body} />
      </article>
      <div className="mt-12 flex flex-wrap items-center gap-4">
        <button
          type="button"
          onClick={() => void handleComplete()}
          disabled={done}
          className="rounded-full bg-primary px-6 py-3 text-sm font-semibold text-primary-foreground disabled:bg-secondary disabled:text-muted-foreground"
        >
          {done ? "Глава прочитана" : "Отметить главу прочитанной"}
        </button>
        <span className="text-sm text-muted-foreground">
          Прочитано {progress.completed.length} из {total} глав
        </span>
      </div>
      <nav className="mt-12 grid gap-4 border-t border-border pt-8 sm:grid-cols-2">
        {prev ? (
          <Link
            to="/courses/$slug/$chapter"
            params={{ slug: course.slug, chapter: prev.slug }}
            className="rounded-2xl border border-border p-5 hover:bg-secondary/60"
          >
            <span className="flex items-center gap-2 text-xs text-muted-foreground">
              <ArrowLeft className="h-3 w-3" />
              Назад
            </span>
            <span className="mt-1 block font-semibold">{prev.title}</span>
          </Link>
        ) : (
          <span />
        )}
        {next ? (
          <Link
            to="/courses/$slug/$chapter"
            params={{ slug: course.slug, chapter: next.slug }}
            className="rounded-2xl bg-primary p-5 text-right text-primary-foreground"
          >
            <span className="flex items-center justify-end gap-2 text-xs opacity-70">
              Дальше
              <ArrowRight className="h-3 w-3" />
            </span>
            <span className="mt-1 block font-semibold">{next.title}</span>
          </Link>
        ) : (
          <Link
            to="/courses/$slug"
            params={{ slug: course.slug }}
            className="rounded-2xl bg-primary p-5 text-right font-semibold text-primary-foreground"
          >
            К странице курса →
          </Link>
        )}
      </nav>
      {course.category === "psychology" && (
        <p className="mt-10 rounded-xl border border-border bg-secondary/40 p-4 text-xs text-muted-foreground">
          Материалы носят образовательный характер и не являются медицинской или
          психотерапевтической услугой.
        </p>
      )}
    </main>
  );
}
