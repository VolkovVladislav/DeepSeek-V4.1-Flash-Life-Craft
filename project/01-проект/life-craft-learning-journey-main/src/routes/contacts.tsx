import { createFileRoute, Link } from "@tanstack/react-router";
import { pageHead } from "@/lib/seo";

export const Route = createFileRoute("/contacts")({
  head: () =>
    pageHead({
      title: "Контакты и поддержка — LIFE CRAFT",
      description:
        "Как связаться с командой LIFE CRAFT: почта поддержки, сроки ответа и реквизиты платформы.",
      path: "/contacts",
    }),
  component: Contacts,
});

function Contacts() {
  return (
    <main className="mx-auto max-w-3xl px-6 py-16">
      <p className="mb-3 text-xs font-semibold uppercase tracking-[0.25em] text-accent-text">
        Поддержка
      </p>
      <h1 className="text-5xl font-semibold md:text-6xl">Контакты</h1>
      <p className="mt-6 text-lg text-muted-foreground">
        Отвечаем на вопросы по курсам, доступу и работе платформы. Если что-то не открывается или вы
        нашли ошибку в тексте — напишите, пожалуйста, на почту.
      </p>

      <section className="mt-12 rounded-2xl border border-border bg-card p-8">
        <h2 className="text-2xl font-semibold">Почта</h2>
        <p className="mt-3">
          <a href="mailto:hello@lifecraft.school" className="font-semibold text-primary underline">
            hello@lifecraft.school
          </a>
        </p>
        <p className="mt-2 text-sm text-muted-foreground">
          Обычный срок ответа — до двух рабочих дней. Письма о проблемах с доступом обрабатываем в
          первую очередь.
        </p>
      </section>

      <section className="mt-8 rounded-2xl border border-border bg-card p-8">
        <h2 className="text-2xl font-semibold">Реквизиты</h2>
        <p className="mt-3 text-sm text-muted-foreground">
          Юридические реквизиты (наименование, ИНН, адрес) будут опубликованы здесь до начала приёма
          оплат. Сейчас платформа работает в режиме раннего доступа, и оплата курсов недоступна.
        </p>
        <p className="mt-3 text-sm text-muted-foreground">
          По вопросам обработки персональных данных —{" "}
          <Link to="/legal/$doc" params={{ doc: "privacy" }} className="text-primary underline">
            политика конфиденциальности
          </Link>
          .
        </p>
      </section>

      <p className="mt-10 text-sm text-muted-foreground">
        Не нашли ответ? Загляните в{" "}
        <Link to="/about" className="text-primary underline">
          вопросы и ответы
        </Link>
        .
      </p>
    </main>
  );
}
