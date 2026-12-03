# LIFE CRAFT — памятка по проекту

**Дата:** 30 ноября 2026
**Где код:** `audit/life-craft-learning-journey-main` (рабочая копия распакованного экспорта Lovable)
**Публичный доступ:** закрыт, `VITE_PUBLIC_INDEXING=false` — сайт не индексируется до 100% готовности.

---

## 1. Коротко: где мы сейчас

| Показатель | Значение |
|---|---|
| Этапы | S0–S5 закрыты, S6 — локальный режим, S7 — без дашборда |
| Контент | 24 полных курса, 400 глав, 946 программ, 97 иллюстраций |
| Основной бандл | 107 КБ gzip |
| Серверный Worker | ~701 КБ gzip (было 2,93 МБ) |
| Тесты | 42/42 |
| Доступность | Lighthouse a11y 8/8 = 100 |
| Производительность | Lighthouse perf 4/4 ≥ 0.9 (ручной mobile: 90–92) |
| Дев-сервер | http://127.0.0.1:5173 |

---

## 2. Что уже сделано

### S0 — стабилизация
- Bun как единственный пакетный менеджер, `bun.lock`, `packageManager`/`engines`.
- CI: `typecheck`, `test`, `lint`, `format:check`, `build`; аудит зависимостей.
- Починены ошибки загрузки/404, добавлен `.env.example`, убраны лишние зависимости.

### S1 — доверие и юридический минимум
- Локализованные страницы 404/ошибок, футер с юридическими ссылками.
- Черновики оферты, политики конфиденциальности, согласия на обработку данных, контактов.
- **Осталось:** юридическая проверка текстов (S1-07) и реальные реквизиты (S1-08).

### S2 — SEO-гигиена
- `pageHead()` — единый canonical, robots, OG/Twitter, JSON-LD (`Organization`, `Course`, `Article`, `BreadcrumbList`).
- Динамический `robots.txt`, sitemap на сборке (445 URL при открытой индексации).
- Prelaunch-гейт: все страницы `noindex,nofollow`, `robots.txt` → `Disallow: /`.
- **Осталось:** домен, Search Console, редиректы (S2-11/S2-12).

### S3 — доступность AA
- Skip-link, `<main>`-лендмарки, `:focus-visible`, контраст accent-text 4,9:1, подписи полей, alt/подписи, reduced-motion.
- LHCI a11y 8/8 = 100.
- **Осталось:** ручная проверка VoiceOver (S3-12).

### S4 — производительность
- Иллюстрации: sharp → WebP/AVIF 960×640 и 640×427, `<picture srcset>`.
- Hero в WebP/AVIF с preload и `fetchPriority=high`.
- Самохостинг шрифтов (Cormorant Garamond, Manrope), без Google Fonts.
- `public/_headers` + preview-прокси со сжатием для честных замеров.
- **Осталось:** WebPageTest на реальном устройстве (S4-09).

### S5 — контент вне JS-бандла
- 24 курса / 400 глав / 946 программ перенесены в `public/content/**/*.json`.
- Загрузчики `loadCourseOutline` / `loadChapter` / `loadCourseProgram`; глава — один JSON + prefetch следующей.
- Worker 2,93 МБ → **530 КБ**; клиентские чанки 67 → 28.
- `fullStats` и sitemap генерируются скриптами; старые `src/data/full/*.ts` удалены.

### S6 — аккаунты и прогресс (локальный режим)
- Прогресс в `localStorage`: «Отметить главу прочитанной», «Продолжить чтение», страница `/my`.
- Экспорт данных JSON (`/my` и `export_my_data()`).
- Вход по email (magic link) готов, но включается только при `VITE_SUPABASE_*`.
- Миграция `db/migrations/0001_progress.sql`: PostgreSQL, RLS + force RLS, `with check`, `anon` без прав, RPC с `auth.uid()`, экспорт/удаление.
- 5 тестов схемы; облачный режим **не проверен** — Cloud не включён.

### S7 — аналитика
- Consent-first: баннер только при настроенном провайдере, по умолчанию аналитика выключена.
- Провайдеры: `none` / `console` / `yandex` / `custom`; без платных сервисов.
- События: `page_view`, `course_view`, `chapter_start`, `chapter_complete`, `course_complete`, `signup`, `auth_magic_link_sent`, `data_export`.
- UTM в рамках сессии, без cookie и ПД; политика конфиденциальности обновлена.
- **Отложено:** дашборд north-star (S7-03) — нужно хранилище событий (после Cloud).

---

## 3. Что ждёт вашего решения / действий

| Что | Кто делает | Условие |
|---|---|---|
| Включить Lovable Cloud | Вы | Cloud включён, миграция применена, `VITE_SUPABASE_URL/ANON_KEY` заданы |
| Проверить вход и RLS | Я | после Cloud: два аккаунта, слияние прогресса, экспорт |
| Дашборд S7-03 | Я | после Cloud: таблица `analytics_events` + SQL-вьюха |
| S8 оплата | Вы + я | выбрать провайдера (ЮKassa / CloudPayments / Stripe), модель и цены |
| S1-07/S1-08 | Юрист | тексты и реквизиты |
| Домен и Search Console | Вы | домен и доступы |
| VoiceOver / WebPageTest | Я + вы | устройство/стенд |

**Важно:** сайт не публикуем, пока не закрыты S8–S12, юридическая проверка, Cloud и домен.

---

## 4. Что осталось по плану

| Этап | Цель | Оценка | Блокер |
|---|---|---:|---|
| **S8. Монетизация** | checkout, платёжный провайдер, entitlements, чеки, возвраты, письма | 15 дней | выбор провайдера, модель, юрлицо |
| **S9. Админка** | роли, CRUD контента, редактор, загрузка иллюстраций, бэкапы | 13,5 дня | S6 Cloud и S8 |
| **S10. Контент** | 26 текстов психологии, затем 2–3 направления; фактчек и иллюстрации | постоянно | редакторы/авторы |
| **S11. Качество** | E2E, visual regression, Sentry, uptime, CSP, бэкапы | 8,5 дня | частично нужны аккаунты (Sentry/uptime) |
| **S12. Запуск** | домен, DNS/HTTPS, лимиты, SEO-прогон, поддержка, первые 2 недели | 5,5 дня | S8–S11 |

**Ближайшая рекомендация:** S11 без внешних сервисов — E2E Playwright (уже установлен), visual regression, a11y-регрессия, CSP. Параллельно можно начинать S10 (контент) и готовить S8 после выбора провайдера.

---

## 5. Технические правила, которые нельзя забыть

- **Bun only.** `package-lock.json`/`pnpm-lock.yaml` не добавлять.
- Перед пушем: `bun run typecheck && bun run test && bun run lint && bun run format:check && bun run build`.
- **SEO только через `pageHead()`**, canonical/robots не писать вручную.
- **Индексация закрыта по умолчанию.** Открывать только перед публичным запуском.
- **Контент только в `public/content`.** Не импортировать JSON в JS; читать через `src/lib/content.ts`.
- **Серверные импорты** — только через `createIsomorphicFn` (иначе dev падает с import-protection).
- **`fullStats`** генерируется `bun run content:stats`, sitemap — `bun run sitemap`.
- **Иллюстрации** — только через `scripts/optimize-images.ts`, рядом обязательны `.avif` и `-640`.
- **Шрифты** — только локальные, без Google Fonts/CDN.
- **`public/_headers`** — единственный источник cache/security-заголовков.
- **Supabase грузить лениво**; не импортировать в корневой бандл.
- **Прогресс** — только через RPC, `user_id` из клиента не передавать; пользователь берётся из `auth.uid()`.
- **Схема БД** — `db/migrations/`, применять через Lovable Cloud; `supabase/migrations/` не трогать.
- **Аналитика** — только после согласия, без ПД и рекламных cookie.
- **Lovable:** не переписывать опубликованную историю (никаких force-push/rebase/amend).

---

## 6. Команды

```bash
bun install
bun run dev                 # http://127.0.0.1:5173
bun run build               # Cloudflare Worker
bun run build:node          # локальный Node-preview
bun run preview             # собрать и запустить Node
bun run typecheck
bun run test
bun run lint
bun run format
bun run test:smoke          # каталог → курс → глава → прогресс → экспорт
bun scripts/smoke-analytics.ts   # только для сборки с VITE_ANALYTICS_PROVIDER=console
bun run test:a11y           # LHCI a11y
bun run test:perf           # LHCI perf
bun run content:stats
bun run sitemap
```

---

## 7. Где лежат отчёты

- `LIFE-CRAFT-audit-2026-11-29.md` — исходный аудит.
- `LIFE-CRAFT-plan-2026-11-29.md` — полный план и календарь.
- `LIFE-CRAFT-tasks-2026-11-29.xlsx` — реестр 114 задач со статусами.
- `LIFE-CRAFT-S0-S1-report.md`
- `LIFE-CRAFT-S2-report.md`
- `LIFE-CRAFT-S3-report.md`
- `LIFE-CRAFT-S4-report.md`
- `LIFE-CRAFT-S5-report.md`
- `LIFE-CRAFT-S6-report.md`
- `LIFE-CRAFT-S7-report.md`

---

## 8. Главные риски

1. **Контент** — узкое место: 26 текстов психологии по 18 глав; без параллельных редакторов это годы.
2. **Платежи** — идемпотентность вебхуков и sandbox-тесты обязательны; без юрлица и провайдера S8 не начать.
3. **Cloud** — S6-облако, S7-дашборд, S9-админка и бэкапы ждут включения Lovable Cloud.
4. **Домен и юридические тексты** — без них нельзя открывать индексацию и продажи.
5. **Мониторинг** — Sentry/uptime требуют аккаунтов и ответственного; без них запуск рискован.

---

**Итог:** технический фундамент и контент-платформа готовы; сайт работает, быстрый и доступный, но
сознательно закрыт от индексации. Дальше — качество (S11) и контент (S10) параллельно, затем
монетизация (S8), админка (S9) и запуск (S12) после решения по Cloud, оплате, домену и юрлицу.