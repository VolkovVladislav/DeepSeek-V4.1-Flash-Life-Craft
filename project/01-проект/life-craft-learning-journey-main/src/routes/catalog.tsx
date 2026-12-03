import { createFileRoute, Link, notFound } from "@tanstack/react-router";
import { Search } from "lucide-react";
import { categories, type Course } from "@/data/catalog-meta";
import { CourseCard } from "@/components/site/chrome";
import { Breadcrumbs } from "@/components/site/breadcrumbs";
import { pageHead } from "@/lib/seo";

type S = { q?: string | undefined; dir?: string | undefined; page?: number | undefined };

const PAGE = 24;

export const Route = createFileRoute("/catalog")({
  validateSearch: (s: Record<string, unknown>): S => {
    const raw = s["page"];
    const page = typeof raw === "number" ? Math.floor(raw) : Number(raw);
    return {
      ...(typeof s["q"] === "string" && s["q"] ? { q: s["q"] } : {}),
      ...(typeof s["dir"] === "string" && s["dir"] ? { dir: s["dir"] } : {}),
      ...(Number.isFinite(page) && page > 1 ? { page } : {}),
    };
  },
  beforeLoad: ({ search }) => {
    if (search.dir && !categories.some((category) => category.slug === search.dir)) {
      throw notFound();
    }
  },
  loaderDeps: ({ search }) => ({
    q: search.q ?? "",
    dir: search.dir ?? "",
    page: search.page ?? 1,
  }),
  loader: async ({ deps }) => {
    // Каталог грузится по требованию: статический импорт утаскивал 946 карточек в общий бандл.
    const { courses } = await import("@/data/catalog");
    const needle = deps.q.trim().toLowerCase();
    const list = courses.filter(
      (course) =>
        (!deps.dir || course.category === deps.dir) &&
        (!needle || (course.title + " " + course.subtitle).toLowerCase().includes(needle)),
    );
    const totalPages = Math.max(1, Math.ceil(list.length / PAGE));
    const page = Math.min(Math.max(deps.page, 1), totalPages);
    return {
      items: list.slice((page - 1) * PAGE, page * PAGE),
      total: list.length,
      page,
      totalPages,
      q: deps.q,
      dir: deps.dir,
    };
  },
  head: ({ loaderData }) => {
    const page = loaderData?.page ?? 1;
    const hasFilter = Boolean(loaderData?.q || loaderData?.dir);
    const path = !hasFilter && page > 1 ? `/catalog?page=${page}` : "/catalog";
    const title =
      page > 1 ? `Каталог курсов — страница ${page} — LIFE CRAFT` : "Каталог курсов — LIFE CRAFT";
    return pageHead({
      title,
      description:
        "Все курсы LIFE CRAFT: психология, наука, деньги, выживание, искусство и необычные навыки.",
      path,
      indexable: !hasFilter,
    });
  },
  component: Catalog,
});

function Catalog() {
  const { items, total, page, totalPages, q, dir } = Route.useLoaderData();
  const navigate = Route.useNavigate();
  const chip = "rounded-full border px-4 py-2 text-sm font-medium transition";

  const updateQuery = (value: string) => {
    navigate({
      search: (prev: S) => {
        const next = { ...prev };
        delete next.page;
        return { ...next, q: value || undefined };
      },
      replace: true,
    });
  };

  const updateDir = (slug: string | undefined) => {
    navigate({
      search: (prev: S) => {
        const next = { ...prev };
        delete next.page;
        return { ...next, dir: slug };
      },
    });
  };

  return (
    <main className="mx-auto max-w-7xl px-6 py-16">
      <Breadcrumbs items={[{ label: "Главная", href: "/" }, { label: "Каталог" }]} />
      <p className="mb-3 mt-8 text-xs font-semibold uppercase tracking-[0.25em] text-accent-text">
        Каталог
      </p>
      <h1 className="text-5xl font-semibold md:text-6xl">Все курсы</h1>
      <div className="mt-10 flex max-w-xl items-center gap-3 rounded-full border border-input bg-card px-5 py-3">
        <Search aria-hidden="true" className="h-4 w-4 text-muted-foreground" />
        <label htmlFor="catalog-search" className="sr-only">
          Поиск курсов
        </label>
        <input
          id="catalog-search"
          value={q}
          onChange={(event) => updateQuery(event.target.value)}
          placeholder="Например, деньги или кошки"
          className="w-full bg-transparent outline-none"
        />
      </div>
      <div className="mt-6 flex flex-wrap gap-2">
        <button
          type="button"
          onClick={() => updateDir(undefined)}
          className={`${chip} ${!dir ? "border-primary bg-primary text-primary-foreground" : "border-border hover:border-primary"}`}
        >
          Все
        </button>
        {categories.map((category) => (
          <button
            key={category.slug}
            type="button"
            onClick={() => updateDir(category.slug)}
            className={`${chip} ${dir === category.slug ? "border-primary bg-primary text-primary-foreground" : "border-border hover:border-primary"}`}
          >
            {category.title}
          </button>
        ))}
      </div>
      <p role="status" aria-live="polite" className="mt-8 text-sm text-muted-foreground">
        Найдено курсов: {total}
        {totalPages > 1 && ` · страница ${page} из ${totalPages}`}
      </p>
      <h2 className="sr-only">Результаты поиска</h2>
      {items.length ? (
        <div className="mt-6 grid gap-6 md:grid-cols-2 lg:grid-cols-3">
          {items.map((course: Course) => (
            <CourseCard key={course.slug} c={course} />
          ))}
        </div>
      ) : (
        <p className="mt-10 font-display text-3xl">Ничего не нашлось — попробуйте другое слово.</p>
      )}
      {totalPages > 1 && <Pagination page={page} totalPages={totalPages} q={q} dir={dir} />}
    </main>
  );
}

function Pagination({
  page,
  totalPages,
  q,
  dir,
}: {
  page: number;
  totalPages: number;
  q: string;
  dir: string;
}) {
  const search = (target: number) => ({
    ...(q ? { q } : {}),
    ...(dir ? { dir } : {}),
    ...(target > 1 ? { page: target } : {}),
  });
  return (
    <nav aria-label="Страницы каталога" className="mt-12 flex items-center justify-center gap-6">
      {page > 1 ? (
        <Link
          to="/catalog"
          search={search(page - 1)}
          className="rounded-full border border-primary px-6 py-3 font-semibold text-primary transition hover:bg-primary hover:text-primary-foreground"
        >
          ← Назад
        </Link>
      ) : (
        <span className="px-6 py-3 text-sm text-muted-foreground">← Назад</span>
      )}
      <span className="text-sm text-muted-foreground">
        Страница {page} из {totalPages}
      </span>
      {page < totalPages ? (
        <Link
          to="/catalog"
          search={search(page + 1)}
          className="rounded-full border border-primary px-6 py-3 font-semibold text-primary transition hover:bg-primary hover:text-primary-foreground"
        >
          Вперёд →
        </Link>
      ) : (
        <span className="px-6 py-3 text-sm text-muted-foreground">Вперёд →</span>
      )}
    </nav>
  );
}
