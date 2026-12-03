import { createFileRoute, Link } from "@tanstack/react-router";
import { ArrowRight } from "lucide-react";
import { CategoryIcon, CourseCard, SectionHead } from "@/components/site/chrome";
import heroSmWebp from "@/assets/hero-448.webp";
import heroLgWebp from "@/assets/hero-896.webp";
import heroSmAvif from "@/assets/hero-448.avif";
import heroLgAvif from "@/assets/hero-896.avif";
import { categories, coursesLabel } from "@/data/catalog-meta";
import { fullStats } from "@/data/full/stats";
import { organizationJsonLd, pageHead } from "@/lib/seo";

export const Route = createFileRoute("/")({
  // Главной нужны только четыре карточки — полный список курсов грузится отдельно и не входит в общий бандл.
  loader: async () => {
    const { courses } = await import("@/data/catalog");
    return { featured: courses.slice(0, 4) };
  },
  head: () =>
    pageHead({
      title: "LIFE CRAFT — образование, которое расширяет границы привычного",
      description:
        "Авторские онлайн-курсы о психологии, науке, мышлении, деньгах и необычных навыках для жизни.",
      path: "/",
      jsonLd: organizationJsonLd,
      extraLinks: [
        {
          rel: "preload",
          as: "image",
          type: "image/avif",
          href: heroSmAvif,
          media: "(max-width: 767px)",
        },
        {
          rel: "preload",
          as: "image",
          type: "image/avif",
          href: heroLgAvif,
          media: "(min-width: 768px)",
        },
      ],
    }),
  component: Index,
});

function Index() {
  return (
    <main>
      <Hero />
      <Directions />
      <Featured />
      <Learn />
      <Benefits />
      <CTA />
    </main>
  );
}

function Hero() {
  return (
    <section id="top" className="relative overflow-hidden glow-bg">
      <div className="mx-auto grid max-w-7xl items-center gap-12 px-6 py-16 md:grid-cols-[1.2fr_1fr] md:py-24">
        <div className="animate-rise">
          <p className="mb-5 inline-flex items-center gap-2.5 rounded-full bg-accent/12 px-4 py-2 text-xs font-semibold uppercase tracking-[0.25em] text-accent-text">
            <span className="h-1.5 w-1.5 rounded-full bg-accent" />
            Пространство необычных знаний
          </p>
          <h1 className="text-5xl font-semibold leading-[0.95] md:text-7xl lg:text-8xl">
            Образование, которое <em className="text-accent-text">расширяет</em> границы привычного
          </h1>
          <p className="mt-6 max-w-xl text-lg text-muted-foreground">
            Курсы о том, чему не учат в школе: как читать людей, обманывать собственный мозг,
            управлять деньгами и понимать Вселенную.
          </p>
          <div className="mt-10 flex flex-wrap items-center gap-4">
            <Link
              to="/catalog"
              className="group inline-flex items-center gap-2 rounded-full bg-accent px-7 py-4 font-semibold text-accent-foreground shadow-card transition hover:-translate-y-0.5"
            >
              Открыть новые знания{" "}
              <ArrowRight className="h-4 w-4 transition group-hover:translate-x-1" />
            </Link>
            <div className="text-sm text-muted-foreground">
              <b className="text-foreground">{coursesLabel(Object.keys(fullStats).length)}</b> уже
              можно читать · <b className="text-foreground">{categories.length}</b> направлений
            </div>
          </div>
        </div>
        <div className="relative mx-auto w-full max-w-md">
          <picture>
            <source
              type="image/avif"
              srcSet={`${heroSmAvif} 448w, ${heroLgAvif} 896w`}
              sizes="(min-width: 768px) 448px, 100vw"
            />
            <img
              src={heroLgWebp}
              srcSet={`${heroSmWebp} 448w, ${heroLgWebp} 896w`}
              sizes="(min-width: 768px) 448px, 100vw"
              alt="Армиллярная сфера над открытой книгой среди созвездий"
              className="animate-drift w-full rounded-[2rem] shadow-card"
              width={896}
              height={1344}
              fetchPriority="high"
              decoding="async"
            />
          </picture>
        </div>
      </div>
    </section>
  );
}

function Directions() {
  return (
    <section id="directions" className="mx-auto max-w-7xl px-6 py-24">
      <SectionHead k={`${categories.length} направлений`} t="Куда отправимся сегодня?" />
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        {categories.map((c) => {
          return (
            <Link
              key={c.slug}
              to="/directions/$slug"
              params={{ slug: c.slug }}
              className="group rounded-2xl border border-border bg-card p-6 transition hover:-translate-y-1 hover:shadow-card"
            >
              <CategoryIcon name={c.icon} className="h-7 w-7 text-accent-text" />
              <h3 className="mt-5 text-xl font-semibold leading-tight">{c.title}</h3>
              <p className="mt-2 text-sm text-muted-foreground">{c.hook}</p>
            </Link>
          );
        })}
      </div>
    </section>
  );
}

function Featured() {
  const { featured } = Route.useLoaderData();
  return (
    <section id="courses" className="bg-secondary/60 py-24">
      <div className="mx-auto max-w-7xl px-6">
        <SectionHead
          k="С чего начать"
          t="Курсы, которые можно читать уже сейчас"
          d="Необычные знания, которые хочется открывать главу за главой."
        />
        <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-4">
          {featured.map((c) => (
            <CourseCard key={c.slug} c={c} />
          ))}
        </div>
      </div>
    </section>
  );
}

function Learn() {
  const items = [
    "Распознавать манипуляции и ложь",
    "Вести бюджет и копить без стресса",
    "Спорить аргументированно",
    "Ориентироваться без навигатора",
    "Использовать ИИ в повседневных задачах",
    "Понимать современное искусство",
  ];
  return (
    <section className="mx-auto max-w-7xl px-6 py-24">
      <SectionHead k="Результат" t="Чему вы можете научиться" />
      <ul className="grid gap-x-12 md:grid-cols-2">
        {items.map((t, i) => (
          <li key={t} className="flex items-baseline gap-6 border-b border-border py-6">
            <span className="font-display text-xl text-accent-text">
              {String(i + 1).padStart(2, "0")}
            </span>
            <span className="text-xl font-medium">{t}</span>
          </li>
        ))}
      </ul>
    </section>
  );
}

function Benefits() {
  const b = [
    ["Авторские программы", "Курсы от практиков и исследователей, а не пересказ учебников."],
    [
      "Читайте в своём темпе",
      "Содержательные главы, к которым можно возвращаться в удобное время.",
    ],
    [
      "Без заданий и тестов",
      "Читайте из любопытства — без домашних заданий, экзаменов и обязательных упражнений.",
    ],
    ["Из любопытства", "Истории и примеры, которые помогают увидеть знакомое по-новому."],
  ];
  return (
    <section id="benefits" className="bg-secondary/60 py-24">
      <div className="mx-auto grid max-w-7xl gap-6 px-6 md:grid-cols-4">
        {b.map(([t, d]) => (
          <div key={t} className="rounded-2xl bg-card p-7">
            <div className="mb-5 h-1 w-10 rounded bg-accent" />
            <h3 className="text-2xl font-semibold">{t}</h3>
            <p className="mt-3 text-sm text-muted-foreground">{d}</p>
          </div>
        ))}
      </div>
    </section>
  );
}

function CTA() {
  return (
    <section className="px-6 pb-24">
      <div className="mx-auto max-w-7xl rounded-[2rem] bg-primary px-8 py-20 text-center text-primary-foreground glow-bg">
        <h2 className="mx-auto max-w-3xl text-4xl font-semibold md:text-6xl">
          Любопытство — лучший учитель
        </h2>
        <p className="mx-auto mt-5 max-w-xl text-primary-foreground/70">
          Выберите курс с пометкой «Текст доступен» и начните с введения.
        </p>
        <Link
          to="/catalog"
          className="mt-10 inline-flex items-center gap-2 rounded-full bg-accent px-8 py-4 font-semibold text-accent-foreground transition hover:-translate-y-0.5"
        >
          Начать обучение <ArrowRight className="h-4 w-4" />
        </Link>
      </div>
    </section>
  );
}
