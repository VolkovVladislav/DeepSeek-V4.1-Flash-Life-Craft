import { useRouterState } from "@tanstack/react-router";
import { useAuth } from "@/components/auth/context";
import { useEffect, useState } from "react";

import {
  analyticsConfigured,
  getConsent,
  setConsent,
  track,
  type ConsentState,
} from "@/lib/analytics";

/** Отправляет page_view на смену маршрута (после согласия) и показывает баннер согласия. */
export function Analytics() {
  const pathname = useRouterState({ select: (state) => state.location.pathname });
  const { session } = useAuth();

  useEffect(() => {
    track("page_view", { path: pathname });
  }, [pathname]);

  useEffect(() => {
    if (!session) return;
    const key = "lifecraft.signup.tracked";
    if (window.localStorage.getItem(key)) return;
    window.localStorage.setItem(key, "1");
    track("signup", {});
  }, [session]);

  useEffect(() => {
    const onConsent = () => {
      if (getConsent() === "granted") track("page_view", { path: window.location.pathname });
    };
    window.addEventListener("lifecraft:consent", onConsent);
    return () => window.removeEventListener("lifecraft:consent", onConsent);
  }, []);

  return <ConsentBanner />;
}

function ConsentBanner() {
  const [consent, setConsentState] = useState<ConsentState>(null);

  useEffect(() => {
    setConsentState(getConsent());
    const update = () => setConsentState(getConsent());
    window.addEventListener("lifecraft:consent", update);
    return () => window.removeEventListener("lifecraft:consent", update);
  }, []);

  if (!analyticsConfigured || consent !== null) return null;

  return (
    <section
      aria-label="Настройки аналитики"
      className="fixed inset-x-4 bottom-4 z-50 mx-auto max-w-2xl rounded-2xl border border-border bg-card p-5 shadow-card"
    >
      <p className="font-semibold">Помогите улучшать платформу</p>
      <p className="mt-2 text-sm text-muted-foreground">
        Аналитика включается только с вашего согласия: смотрим, какие курсы и главы читают. Без
        рекламных cookie и без передачи персональных данных.{" "}
        <a href="/legal/privacy" className="text-primary underline">
          Подробнее
        </a>
      </p>
      <div className="mt-4 flex flex-wrap gap-3">
        <button
          type="button"
          onClick={() => setConsent("granted")}
          className="min-h-11 rounded-full bg-primary px-5 text-sm font-semibold text-primary-foreground"
        >
          Разрешить аналитику
        </button>
        <button
          type="button"
          onClick={() => setConsent("denied")}
          className="min-h-11 rounded-full border border-border px-5 text-sm font-semibold"
        >
          Только необходимое
        </button>
      </div>
    </section>
  );
}
