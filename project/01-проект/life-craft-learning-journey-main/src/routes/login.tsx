import { createFileRoute, Link } from "@tanstack/react-router";
import { useState, type FormEvent } from "react";

import { useAuth } from "@/components/auth/context";
import { track } from "@/lib/analytics";
import { pageHead } from "@/lib/seo";

export const Route = createFileRoute("/login")({
  head: () =>
    pageHead({
      title: "Вход — LIFE CRAFT",
      description: "Вход в личный кабинет LIFE CRAFT.",
      path: "/login",
      indexable: false,
    }),
  component: Login,
});

function Login() {
  const { configured, loading, session, signIn, signOut } = useAuth();
  const [email, setEmail] = useState("");
  const [consent, setConsent] = useState(false);
  const [status, setStatus] = useState<string | null>(null);
  const [submitting, setSubmitting] = useState(false);

  const submit = async (event: FormEvent) => {
    event.preventDefault();
    if (!email.trim() || !consent) return;
    setSubmitting(true);
    setStatus(null);
    const error = await signIn(email.trim());
    setSubmitting(false);
    if (!error) track("auth_magic_link_sent", {});
    setStatus(
      error ??
        "Письмо со ссылкой для входа отправлено. Проверьте почту и откройте ссылку в этом браузере.",
    );
  };

  return (
    <main className="mx-auto max-w-md px-6 py-24">
      <p className="mb-3 text-xs font-semibold uppercase tracking-[0.25em] text-accent-text">
        Личный кабинет
      </p>
      <h1 className="text-5xl font-semibold">Вход</h1>

      {loading ? (
        <p className="mt-6 text-muted-foreground">Проверяем сессию…</p>
      ) : session ? (
        <div className="mt-8 rounded-2xl border border-border bg-card p-6">
          <p className="text-sm text-muted-foreground">Вы вошли как</p>
          <p className="mt-1 font-semibold">{session.user.email}</p>
          <div className="mt-6 flex flex-wrap gap-3">
            <Link
              to="/my"
              className="rounded-full bg-primary px-6 py-3 text-sm font-semibold text-primary-foreground"
            >
              Мой прогресс
            </Link>
            <button
              type="button"
              onClick={() => void signOut()}
              className="rounded-full border border-border px-6 py-3 text-sm font-semibold"
            >
              Выйти
            </button>
          </div>
        </div>
      ) : configured ? (
        <form onSubmit={submit} className="mt-8 space-y-5">
          <p className="text-muted-foreground">
            Введите почту — пришлём ссылку для входа. Пароль не нужен.
          </p>
          <div>
            <label htmlFor="login-email" className="text-sm font-medium">
              Электронная почта
            </label>
            <input
              id="login-email"
              type="email"
              autoComplete="email"
              required
              value={email}
              onChange={(event) => setEmail(event.target.value)}
              className="mt-2 w-full rounded-xl border border-input bg-card px-4 py-3"
              placeholder="you@example.com"
            />
          </div>
          <label className="flex items-start gap-3 text-sm text-muted-foreground">
            <input
              type="checkbox"
              checked={consent}
              onChange={(event) => setConsent(event.target.checked)}
              className="mt-1"
              required
            />
            <span>
              Согласен с{" "}
              <Link to="/legal/$doc" params={{ doc: "consent" }} className="text-primary underline">
                обработкой персональных данных
              </Link>{" "}
              и{" "}
              <Link to="/legal/$doc" params={{ doc: "privacy" }} className="text-primary underline">
                политикой конфиденциальности
              </Link>
              .
            </span>
          </label>
          <button
            type="submit"
            disabled={submitting || !email.trim() || !consent}
            className="w-full rounded-full bg-accent px-6 py-4 font-semibold text-accent-foreground disabled:opacity-50"
          >
            {submitting ? "Отправляем…" : "Получить ссылку для входа"}
          </button>
          {status && (
            <p role="status" className="text-sm text-muted-foreground">
              {status}
            </p>
          )}
        </form>
      ) : (
        <div className="mt-6">
          <p className="text-muted-foreground">
            Аккаунты ещё не подключены: вход и синхронизация прогресса появятся после включения
            Lovable Cloud. Пока прогресс сохраняется в этом браузере.
          </p>
          <div className="mt-8 flex flex-wrap gap-3">
            <Link
              to="/my"
              className="rounded-full bg-primary px-6 py-3 text-sm font-semibold text-primary-foreground"
            >
              Мой прогресс
            </Link>
            <Link
              to="/catalog"
              className="rounded-full border border-border px-6 py-3 text-sm font-semibold"
            >
              В каталог
            </Link>
          </div>
        </div>
      )}
    </main>
  );
}
