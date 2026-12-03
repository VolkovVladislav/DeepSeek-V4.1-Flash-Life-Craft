import { Link } from "@tanstack/react-router";
import {
  Atom,
  Brain,
  Clock,
  Coins,
  Compass,
  Cpu,
  Globe2,
  HeartPulse,
  Hourglass,
  Lightbulb,
  MessagesSquare,
  Mountain,
  Palette,
  PawPrint,
  Sparkles,
  Star,
  Utensils,
  Wrench,
  type LucideIcon,
} from "lucide-react";
import { categories, type Course, chaptersLabel, hasFullText } from "@/data/catalog-meta";

export function Logo() {
  return (
    <Link to="/" className="flex min-h-11 items-center gap-2">
      <span className="grid h-9 w-9 place-items-center rounded-full bg-primary text-accent">
        <Compass className="h-5 w-5" />
      </span>
      <span className="font-display text-2xl font-semibold">LIFE CRAFT</span>
    </Link>
  );
}

// Явный список иконок направлений. Импорт всей библиотеки (import * as) добавлял
// в общий бандл все ~1600 иконок. Новое направление — добавить его иконку сюда.
const categoryIcons: Record<string, LucideIcon> = {
  Atom,
  Brain,
  Coins,
  Compass,
  Cpu,
  Globe2,
  HeartPulse,
  Hourglass,
  Lightbulb,
  MessagesSquare,
  Mountain,
  Palette,
  PawPrint,
  Sparkles,
  Utensils,
  Wrench,
};

export function CategoryIcon({ name, className }: { name: string; className?: string }) {
  const Icon = categoryIcons[name] ?? Sparkles;
  return <Icon className={className} />;
}

const nav = [
  { to: "/catalog", label: "Каталог" },
  { to: "/directions", label: "Направления" },
  { to: "/about", label: "О платформе" },
] as const;

export function Header() {
  return (
    <header className="sticky top-0 z-40 border-b border-border/60 bg-background/80 backdrop-blur">
      <div className="mx-auto flex h-16 max-w-7xl items-center justify-between gap-4 px-6">
        <Logo />
        <nav aria-label="Основная навигация" className="hidden gap-8 text-sm font-medium md:flex">
          {nav.map((n) => (
            <Link
              key={n.to}
              to={n.to}
              className="inline-flex min-h-11 items-center text-muted-foreground transition-colors hover:text-foreground"
              activeProps={{ className: "text-foreground", "aria-current": "page" }}
            >
              {n.label}
            </Link>
          ))}
        </nav>
        <Link
          to="/login"
          className="inline-flex min-h-11 items-center rounded-full bg-primary px-5 text-sm font-semibold text-primary-foreground transition hover:bg-primary/90"
        >
          Войти
        </Link>
      </div>
      <nav
        aria-label="Мобильная навигация"
        className="flex gap-6 overflow-x-auto px-6 pb-3 text-sm font-medium text-muted-foreground md:hidden"
      >
        {nav.map((n) => (
          <Link
            key={n.to}
            to={n.to}
            className="inline-flex min-h-11 items-center"
            activeProps={{ className: "text-foreground", "aria-current": "page" }}
          >
            {n.label}
          </Link>
        ))}
      </nav>
    </header>
  );
}

export function Footer() {
  return (
    <footer className="border-t border-border">
      <div className="mx-auto grid max-w-7xl gap-10 px-6 py-14 md:grid-cols-4">
        <div>
          <Logo />
          <p className="mt-4 text-sm text-muted-foreground">
            Образование для жизни и любопытных умов.
          </p>
        </div>
        <div>
          <h2 className="text-sm font-semibold">Платформа</h2>
          <ul className="mt-4 space-y-2 text-sm text-muted-foreground">
            <li>
              <Link
                to="/catalog"
                className="inline-flex min-h-6 items-center hover:text-foreground"
              >
                Каталог
              </Link>
            </li>
            <li>
              <Link
                to="/directions"
                className="inline-flex min-h-6 items-center hover:text-foreground"
              >
                Направления
              </Link>
            </li>
            <li>
              <Link to="/about" className="inline-flex min-h-6 items-center hover:text-foreground">
                О платформе
              </Link>
            </li>
          </ul>
        </div>
        <div>
          <h2 className="text-sm font-semibold">Ученикам</h2>
          <ul className="mt-4 space-y-2 text-sm text-muted-foreground">
            <li>
              <Link to="/login" className="inline-flex min-h-6 items-center hover:text-foreground">
                Личный кабинет
              </Link>
            </li>
            <li>
              <Link to="/my" className="inline-flex min-h-6 items-center hover:text-foreground">
                Мой прогресс
              </Link>
            </li>
            <li>
              <Link to="/about" className="inline-flex min-h-6 items-center hover:text-foreground">
                Вопросы и ответы
              </Link>
            </li>
            <li>
              <Link
                to="/legal/$doc"
                params={{ doc: "offer" }}
                className="inline-flex min-h-6 items-center hover:text-foreground"
              >
                Публичная оферта
              </Link>
            </li>
            <li>
              <Link
                to="/legal/$doc"
                params={{ doc: "privacy" }}
                className="inline-flex min-h-6 items-center hover:text-foreground"
              >
                Политика конфиденциальности
              </Link>
            </li>
            <li>
              <Link
                to="/legal/$doc"
                params={{ doc: "consent" }}
                className="inline-flex min-h-6 items-center hover:text-foreground"
              >
                Согласие на обработку данных
              </Link>
            </li>
            <li>
              <Link
                to="/legal/$doc"
                params={{ doc: "refund" }}
                className="inline-flex min-h-6 items-center hover:text-foreground"
              >
                Условия возврата
              </Link>
            </li>
          </ul>
        </div>
        <div>
          <h2 className="text-sm font-semibold">Контакты</h2>
          <ul className="mt-4 space-y-2 text-sm text-muted-foreground">
            <li>
              <a
                href="mailto:hello@lifecraft.school"
                className="inline-flex min-h-6 items-center hover:text-foreground"
              >
                hello@lifecraft.school
              </a>
            </li>
            <li>
              <Link
                to="/contacts"
                className="inline-flex min-h-6 items-center hover:text-foreground"
              >
                Контакты и поддержка
              </Link>
            </li>
          </ul>
        </div>
      </div>
      <p className="border-t border-border py-6 text-center text-xs text-muted-foreground">
        © 2026 LIFE CRAFT
      </p>
    </footer>
  );
}

export function SectionHead({ k, t, d }: { k: string; t: string; d?: string }) {
  return (
    <div className="mb-12 max-w-2xl">
      <p className="mb-3 text-xs font-semibold uppercase tracking-[0.25em] text-accent-text">{k}</p>
      <h2 className="text-4xl font-semibold md:text-5xl">{t}</h2>
      {d && <p className="mt-4 text-muted-foreground">{d}</p>}
    </div>
  );
}

export function CourseCard({ c }: { c: Course }) {
  const cat = categories.find((x) => x.slug === c.category);
  const available = hasFullText(c.slug);
  return (
    <Link
      to="/courses/$slug"
      params={{ slug: c.slug }}
      className="group flex flex-col rounded-2xl border border-border bg-card p-6 transition hover:-translate-y-1 hover:shadow-card"
    >
      <span className="text-xs font-semibold uppercase tracking-wider text-muted-foreground">
        {cat?.title}
      </span>
      <span
        className={`mt-3 w-fit rounded-full px-3 py-1 text-xs font-medium ${available ? "bg-accent/15 text-foreground" : "bg-secondary text-muted-foreground"}`}
      >
        {available ? "Текст доступен" : "Курс готовится"}
      </span>
      <h3 className="mt-3 text-2xl font-semibold leading-tight">{c.title}</h3>
      <p className="mt-2 flex-1 text-sm text-muted-foreground">{c.subtitle}</p>
      <div className="mt-6 flex items-center gap-4 text-xs text-muted-foreground">
        <span className="flex items-center gap-1">
          <Clock className="h-3.5 w-3.5" />
          {available ? c.duration : `Ориентир: ${c.duration}`}
        </span>
        <span className="flex items-center gap-1">
          <Star aria-hidden="true" className="h-3.5 w-3.5 fill-accent-text text-accent-text" />
          <span className="sr-only">Рейтинг </span>
          {c.rating}
          <span className="sr-only"> из 5</span>
        </span>
        <span>{available ? chaptersLabel(c.lessons) : "Программа"}</span>
      </div>
      <div className="mt-5 flex items-center justify-between border-t border-border pt-5">
        <span className="text-lg font-bold">{available ? "Бесплатно" : "Скоро"}</span>
        <span className="text-sm font-semibold text-primary transition group-hover:translate-x-1">
          {available ? "Читать →" : "Программа →"}
        </span>
      </div>
    </Link>
  );
}
