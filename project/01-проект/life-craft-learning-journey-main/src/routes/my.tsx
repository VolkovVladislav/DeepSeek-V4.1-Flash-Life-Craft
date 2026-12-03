import { createFileRoute, Link } from "@tanstack/react-router";
import { useState } from "react";

import { useAuth } from "@/components/auth/context";
import type { Course } from "@/data/catalog-meta";
import { track } from "@/lib/analytics";
import { exportUserData, useAllProgress } from "@/lib/progress";
import { pageHead } from "@/lib/seo";

type MyCourse = Pick<Course, "slug" | "title" | "category" | "lessons" | "duration">;

export const Route = createFileRoute("/my")({
  loader: async () => {
    const { courses } = await import("@/data/catalog");
    const { fullStats } = await import("@/data/full/stats");
    const available: MyCourse[] = courses
      .filter((course) => Object.hasOwn(fullStats, course.slug))
      .map(({ slug, title, category, lessons, duration }) => ({
        slug,
        title,
        category,
        lessons,
        duration,
      }));
    return { available };
  },
  head: () =>
    pageHead({
      title: "Мой прогресс — LIFE CRAFT",
      description: "Курсы, которые вы читаете, и прогресс по главам.",
      path: "/my",
      indexable: false,
    }),
  component: MyProgress,
});

function MyProgress() {
  const { available } = Route.useLoaderData();
  const { configured, session, signOut } = useAuth();
  const items = useAllProgress();
  const [exporting, setExporting] = useState(false);
  const bySlug = new Map(available.map((course) => [course.slug, course]));
  const rows = items
    .map((item) => ({ item, course: bySlug.get(item.slug) }))
    .filter((row): row is { item: (typeof items)[number]; course: MyCourse } => Boolean(row.course))
    .sort((a, b) => b.item.progress.updatedAt - a.item.progress.updatedAt);

  return (
    <main className="mx-auto max-w-4xl px-6 py-16">
      <p className="mb-3 text-xs font-semibold uppercase tracking-[0.25em] text-accent-text">
        Личный кабинет
      </p>
      <h1 className="text-5xl font-semibold">Мой прогресс</h1>

      {session ? (
        <div className="mt-6 flex flex-wrap items-center gap-4 text-sm text-muted-foreground">
          <span>{session.user.email}</span>
          <button type="button" onClick={() => void signOut()} className="text-primary underline">
            Выйти
          </button>
        </div>
      ) : (
        <div className="mt-6 rounded-2xl border border-border bg-card p-6">
          <p className="text-muted-foreground">
            {configured
              ? "Войдите, чтобы прогресс сохранялся на всех устройствах."
              : "Аккаунты ещё не подключены. Прогресс сохраняется в этом браузере."}
          </p>
          {configured && (
            <Link
              to="/login"
              className="mt-4 inline-block rounded-full bg-primary px-6 py-3 text-sm font-semibold text-primary-foreground"
            >
              Войти
            </Link>
          )}
        </div>
      )}

      <div className="mt-6">
        <button
          type="button"
          onClick={async () => {
            setExporting(true);
            track("data_export", { source: session ? "cloud" : "local" });
            const data = await exportUserData(session?.user.id);
            const blob = new Blob([JSON.stringify(data, null, 2)], {
              type: "application/json",
            });
            const url = URL.createObjectURL(blob);
            const anchor = document.createElement("a");
            anchor.href = url;
            anchor.download = `life-craft-progress-${new Date().toISOString().slice(0, 10)}.json`;
            anchor.click();
            URL.revokeObjectURL(url);
            setExporting(false);
          }}
          disabled={exporting}
          className="text-sm font-semibold text-primary underline disabled:opacity-50"
        >
          {exporting ? "Готовим файл…" : "Скачать мои данные (JSON)"}
        </button>
      </div>

      {rows.length === 0 ? (
        <div className="mt-10">
          <p className="font-display text-3xl">Пока пусто</p>
          <p className="mt-3 text-muted-foreground">
            Начните любой курс с полным текстом — прогресс появится здесь.
          </p>
          <Link
            to="/catalog"
            className="mt-6 inline-block rounded-full bg-accent px-8 py-4 font-semibold text-accent-foreground"
          >
            Открыть каталог
          </Link>
        </div>
      ) : (
        <ul className="mt-10 divide-y divide-border">
          {rows.map(({ item, course }) => {
            const done = item.progress.completed.length;
            const percent = Math.min(100, Math.round((done / course.lessons) * 100));
            const chapter = item.progress.last ?? "intro";
            return (
              <li key={course.slug} className="py-6">
                <div className="flex flex-wrap items-baseline justify-between gap-3">
                  <Link
                    to="/courses/$slug"
                    params={{ slug: course.slug }}
                    className="text-2xl font-semibold hover:text-primary"
                  >
                    {course.title}
                  </Link>
                  <span className="text-sm text-muted-foreground">
                    {done} из {course.lessons} глав
                  </span>
                </div>
                <div className="mt-3 h-1.5 overflow-hidden rounded-full bg-secondary">
                  <div className="h-full bg-accent-text" style={{ width: `${percent}%` }} />
                </div>
                <Link
                  to="/courses/$slug/$chapter"
                  params={{ slug: course.slug, chapter }}
                  className="mt-4 inline-block text-sm font-semibold text-primary"
                >
                  Продолжить чтение →
                </Link>
              </li>
            );
          })}
        </ul>
      )}
    </main>
  );
}
