import { createFileRoute, Link } from "@tanstack/react-router";
import { pageHead } from "@/lib/seo";

const items = [
  ["offer", "Публичная оферта", "Условия оказания услуг и порядок оплаты."],
  ["privacy", "Политика конфиденциальности", "Какие данные мы собираем и как их используем."],
  ["consent", "Согласие на обработку данных", "Текст согласия при регистрации."],
  ["refund", "Условия возврата", "Когда и как можно вернуть деньги за курс."],
] as const;

export const Route = createFileRoute("/legal/")({
  head: () =>
    pageHead({
      title: "Документы — LIFE CRAFT",
      description:
        "Оферта, политика конфиденциальности, согласие на обработку данных и условия возврата LIFE CRAFT.",
      path: "/legal",
      indexable: false,
    }),
  component: LegalIndex,
});

function LegalIndex() {
  return (
    <main className="mx-auto max-w-3xl px-6 py-16">
      <p className="mb-3 text-xs font-semibold uppercase tracking-[0.25em] text-accent-text">
        Документы
      </p>
      <h1 className="text-4xl font-semibold md:text-5xl">Правовая информация</h1>
      <p className="mt-4 text-muted-foreground">
        Документы находятся в статусе черновика и будут дополнены реквизитами до начала приёма
        оплат.
      </p>
      <ul className="mt-10 divide-y divide-border">
        {items.map(([slug, title, description]) => (
          <li key={slug} className="py-5">
            <Link
              to="/legal/$doc"
              params={{ doc: slug }}
              className="text-xl font-semibold hover:text-primary"
            >
              {title}
            </Link>
            <p className="mt-1 text-sm text-muted-foreground">{description}</p>
          </li>
        ))}
      </ul>
    </main>
  );
}
