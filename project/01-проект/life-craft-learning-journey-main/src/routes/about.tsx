import { createFileRoute, Link } from "@tanstack/react-router";
import { pageHead } from "@/lib/seo";

export const Route = createFileRoute("/about")({
  head: () =>
    pageHead({
      title: "О платформе — LIFE CRAFT",
      description: "Зачем мы создали LIFE CRAFT и как устроено обучение необычным знаниям.",
      path: "/about",
    }),
  component: About,
});

const faq = [
  [
    "Как проходит обучение?",
    "Курсы состоят из текстовых глав с историями, объяснениями и примерами из жизни. Читайте в своём темпе — без домашних заданий, тестов и экзаменов.",
  ],
  [
    "Можно попробовать бесплатно?",
    "Сейчас курсы с пометкой «Текст доступен» можно читать без регистрации и оплаты. У остальных пока доступна только программа.",
  ],
  [
    "Нужно проходить курс по расписанию?",
    "Нет. Недели в программе — ориентир для чтения, а не обязательный график. Вы можете делать паузы и возвращаться к главам.",
  ],
  [
    "Будет ли сертификат?",
    "Сейчас выдача сертификатов не реализована. Читать курсы можно без проверки знаний и обязательных заданий.",
  ],
];

function About() {
  return (
    <main className="mx-auto max-w-4xl px-6 py-16">
      <p className="mb-3 text-xs font-semibold uppercase tracking-[0.25em] text-accent-text">
        О платформе
      </p>
      <h1 className="text-5xl font-semibold md:text-6xl">Учим тому, чему не учат в школе</h1>
      <p className="mt-6 text-lg text-muted-foreground">
        LIFE CRAFT — пространство необычных знаний и практических навыков для жизни. Наши авторы —
        практики и исследователи, которые умеют рассказывать о сложном так, что хочется узнать
        больше.
      </p>
      <p className="mt-4 text-muted-foreground">
        Материалы готовят авторы-практики и редакторы платформы: каждый текст проходит редактуру, а
        источники указываются в конце курса. Мы не оказываем медицинских, психотерапевтических или
        юридических услуг — курсы носят образовательный характер.
      </p>
      <h2 className="mt-16 text-4xl font-semibold">Вопросы и ответы</h2>
      <div className="mt-6">
        {faq.map(([q, a]) => (
          <details key={q} className="border-b border-border py-5">
            <summary className="cursor-pointer text-xl font-semibold">{q}</summary>
            <p className="mt-3 text-muted-foreground">{a}</p>
          </details>
        ))}
      </div>
      <Link
        to="/catalog"
        className="mt-12 inline-block rounded-full bg-accent px-8 py-4 font-semibold text-accent-foreground"
      >
        Смотреть курсы
      </Link>
    </main>
  );
}
