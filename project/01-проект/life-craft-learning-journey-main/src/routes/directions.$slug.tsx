import { createFileRoute, Link, notFound } from "@tanstack/react-router";
import { categories } from "@/data/catalog-meta";
import { CategoryIcon, CourseCard } from "@/components/site/chrome";
import { Breadcrumbs } from "@/components/site/breadcrumbs";
import { breadcrumbJsonLd, pageHead } from "@/lib/seo";

export const Route = createFileRoute("/directions/$slug")({
  loader: async ({ params }) => {
    const cat = categories.find((c) => c.slug === params.slug);
    if (!cat) throw notFound();
    const { courses } = await import("@/data/catalog");
    return { cat, list: courses.filter((c) => c.category === cat.slug) };
  },
  head: ({ loaderData }) =>
    loaderData
      ? pageHead({
          title: `${loaderData.cat.title} — LIFE CRAFT`,
          description: loaderData.cat.hook,
          path: `/directions/${loaderData.cat.slug}`,
          jsonLd: breadcrumbJsonLd([
            { name: "Главная", path: "/" },
            { name: "Направления", path: "/directions" },
            { name: loaderData.cat.title, path: `/directions/${loaderData.cat.slug}` },
          ]),
        })
      : {
          meta: [
            { title: "Направление не найдено — LIFE CRAFT" },
            { name: "robots", content: "noindex,nofollow" },
          ],
        },
  component: Direction,
  notFoundComponent: () => <Missing />,
  errorComponent: () => <Missing />,
});

function Missing() {
  return (
    <main className="mx-auto max-w-3xl px-6 py-24 text-center">
      <h1 className="text-4xl font-semibold">Такого направления нет</h1>
      <Link to="/directions" className="mt-6 inline-block font-semibold text-primary">
        Все направления →
      </Link>
    </main>
  );
}

function Direction() {
  const { cat, list } = Route.useLoaderData();
  return (
    <main>
      <section className="glow-bg">
        <div className="mx-auto max-w-7xl px-6 py-20">
          <Breadcrumbs
            items={[
              { label: "Главная", href: "/" },
              { label: "Направления", href: "/directions" },
              { label: cat.title },
            ]}
          />
          <CategoryIcon name={cat.icon} className="mt-8 h-10 w-10 text-accent-text" />
          <h1 className="mt-4 text-5xl font-semibold md:text-7xl">{cat.title}</h1>
          <p className="mt-4 max-w-xl font-display text-2xl italic text-muted-foreground">
            {cat.hook}
          </p>
        </div>
      </section>
      <section className="mx-auto max-w-7xl px-6 py-16">
        <h2 className="sr-only">Курсы направления</h2>
        {list.length ? (
          <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
            {list.map((c) => (
              <CourseCard key={c.slug} c={c} />
            ))}
          </div>
        ) : (
          <p className="font-display text-3xl">Курсы готовятся — скоро здесь будет интересно.</p>
        )}
      </section>
    </main>
  );
}
