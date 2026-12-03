// Аналитика без vendor-lock: по умолчанию выключена, включается только после согласия.
// Провайдеры: console (отладка), yandex (Метрика), custom (свой endpoint).
// Никаких cookies и передачи ПД: только событие, путь, UTM и случайный id сессии.

export type AnalyticsProvider = "none" | "console" | "yandex" | "custom";
export type ConsentState = "granted" | "denied" | null;

const CONSENT_KEY = "lifecraft.consent.v1";
const SESSION_KEY = "lifecraft.analytics.session.v1";
const UTM_KEY = "lifecraft.analytics.utm.v1";
const DEBUG_KEY = "lifecraft.analytics.debug.v1";
const UTM_FIELDS = ["utm_source", "utm_medium", "utm_campaign", "utm_content", "utm_term"] as const;

const provider = (import.meta.env["VITE_ANALYTICS_PROVIDER"] ?? "none") as AnalyticsProvider;
const metrikaId = import.meta.env["VITE_METRIKA_ID"];
const endpoint = import.meta.env["VITE_ANALYTICS_ENDPOINT"];

export const analyticsConfigured =
  provider === "console" || provider === "custom" || (provider === "yandex" && Boolean(metrikaId));

export type EventProps = Record<string, string | number | boolean>;

export function getConsent(): ConsentState {
  if (typeof window === "undefined") return null;
  const value = window.localStorage.getItem(CONSENT_KEY);
  return value === "granted" || value === "denied" ? value : null;
}

export function setConsent(value: Exclude<ConsentState, null>) {
  if (typeof window === "undefined") return;
  window.localStorage.setItem(CONSENT_KEY, value);
  if (value === "granted") ensureProvider();
  window.dispatchEvent(new CustomEvent("lifecraft:consent", { detail: value }));
}

export function parseUtm(search: string): Record<string, string> {
  const params = new URLSearchParams(search);
  const result: Record<string, string> = {};
  for (const field of UTM_FIELDS) {
    const value = params.get(field);
    if (value) result[field] = value.slice(0, 120);
  }
  return result;
}

export function sanitizeProps(props: EventProps): EventProps {
  const result: EventProps = {};
  for (const [key, value] of Object.entries(props)) {
    if (Object.keys(result).length >= 20) break;
    if (!/^[a-z0-9_]{1,40}$/i.test(key)) continue;
    if (typeof value === "string") result[key] = value.slice(0, 200);
    else if (typeof value === "number" && Number.isFinite(value)) result[key] = value;
    else if (typeof value === "boolean") result[key] = value;
  }
  return result;
}

function getSessionId(): string {
  if (typeof window === "undefined") return "";
  const existing = window.sessionStorage.getItem(SESSION_KEY);
  if (existing) return existing;
  const created =
    typeof crypto !== "undefined" && "randomUUID" in crypto
      ? crypto.randomUUID()
      : Math.random().toString(36).slice(2);
  window.sessionStorage.setItem(SESSION_KEY, created);
  return created;
}

function getUtm(): Record<string, string> {
  if (typeof window === "undefined") return {};
  const stored = window.sessionStorage.getItem(UTM_KEY);
  if (stored) {
    try {
      return JSON.parse(stored) as Record<string, string>;
    } catch {
      return {};
    }
  }
  const utm = parseUtm(window.location.search);
  window.sessionStorage.setItem(UTM_KEY, JSON.stringify(utm));
  return utm;
}

declare global {
  interface Window {
    ym?: (...args: unknown[]) => void;
  }
}

let providerReady = false;

function ensureProvider() {
  if (providerReady || typeof window === "undefined") return;
  providerReady = true;
  if (provider === "yandex" && metrikaId) {
    if (!document.getElementById("lc-metrika")) {
      const script = document.createElement("script");
      script.id = "lc-metrika";
      script.async = true;
      script.src = "https://mc.yandex.ru/metrika/tag.js";
      document.head.appendChild(script);
    }
    window.ym?.(Number(metrikaId), "init", {
      clickmap: false,
      trackLinks: false,
      accurateTrackBounce: true,
      webvisor: false,
    });
  }
}

function recordDebug(payload: Record<string, unknown>) {
  if (provider !== "console" && !import.meta.env.DEV) return;
  try {
    const raw = window.localStorage.getItem(DEBUG_KEY);
    const events = raw ? (JSON.parse(raw) as unknown[]) : [];
    events.push(payload);
    window.localStorage.setItem(DEBUG_KEY, JSON.stringify(events.slice(-100)));
  } catch {
    // отладочный лог не должен ломать страницу
  }
  if (provider === "console") console.info("[analytics]", payload);
}

/** Отправляет событие, если аналитика настроена и пользователь дал согласие. */
export function track(event: string, props: EventProps = {}) {
  if (typeof window === "undefined" || !analyticsConfigured) return;
  if (getConsent() !== "granted") return;
  ensureProvider();

  const payload = {
    event: event.slice(0, 60),
    path: window.location.pathname,
    ts: new Date().toISOString(),
    session: getSessionId(),
    utm: getUtm(),
    ...sanitizeProps(props),
  };
  recordDebug(payload);

  if (provider === "yandex" && metrikaId) {
    window.ym?.(Number(metrikaId), "reachGoal", payload.event, sanitizeProps(props));
  } else if (provider === "custom" && endpoint) {
    void fetch(endpoint, {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify(payload),
      keepalive: true,
    }).catch(() => {});
  }
}
