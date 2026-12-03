import { createFileRoute, Link } from "@tanstack/react-router";
import { categories } from "@/data/catalog-meta";
import { CategoryIcon } from "@/components/site/chrome";
import { pageHead } from "@/lib/seo";

export const Route = createFileRoute("/directions/")({
  loader: async () => {
    const { courses } = await import("@/data/catalog");
    const counts: Record<string, number> = {};
    for (const c of courses) counts[c.category] = (counts[c.category] ?? 0) + 1;
    return { counts };
  },
  head: () =>
    pageHead({
      title: "Направления — LIFE CRAFT",
      description: `${categories.length} направлений необычных знаний: от чтения людей до тайн Вселенной.`,
      path: "/directions",
    }),
  component: Directions,
});

function Directions() {
  const { counts } = Route.useLoaderData();
  return (
    <main className="mx-auto max-w-7xl px-6 py-16">
      <p className="mb-3 text-xs font-semibold uppercase tracking-[0.25em] text-accent-text">
        {categories.length} направлений
      </p>
      <h1 className="text-5xl font-semibold md:text-6xl">Куда отправимся сегодня?</h1>
      <div className="mt-12 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        {categories.map((c) => (
          <Link
            key={c.slug}
            to="/directions/$slug"
            params={{ slug: c.slug }}
            className="rounded-2xl border border-border bg-card p-6 transition hover:-translate-y-1 hover:shadow-card"
          >
            <CategoryIcon name={c.icon} className="h-7 w-7 text-accent-text" />
            <h2 className="mt-5 text-xl font-semibold leading-tight">{c.title}</h2>
            <p className="mt-2 text-sm text-muted-foreground">{c.hook}</p>
            <p className="mt-4 text-xs font-semibold text-primary">Курсов: {counts[c.slug] ?? 0}</p>
          </Link>
        ))}
      </div>
    </main>
  );
}
