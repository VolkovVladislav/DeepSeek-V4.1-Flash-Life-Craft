# LIFE CRAFT — платформа необычных знаний

Онлайн-платформа авторских курсов о практических навыках, которым не учат в школе: чтение людей,
мышление, деньги, выживание, наука, искусство и другие направления.

Проект вырос из Lovable-шаблона `tanstack_start_ts` и разворачивается как SSR-приложение на
TanStack Start.

## Стек

- **TanStack Start / Router** — SSR и файловый роутинг
- **React 19 + TypeScript** (строгий режим)
- **Tailwind CSS 4** — дизайн-токены в `src/styles.css`
- **Vite 8 + Nitro** — сборка, деплой на Cloudflare Workers
- **Bun** — единственный пакетный менеджер (`bun.lock`)
- **Vitest** — тесты данных и маршрутов

## Быстрый старт

```bash
bun install
bun run dev        # http://localhost:5173
```

Другие команды:

```bash
bun run typecheck      # tsc --noEmit
bun run test           # vitest run
bun run lint           # eslint .
bun run format         # prettier --write
bun run format:check   # prettier --check
bun run build          # production-сборка (Cloudflare Workers)
bun run preview        # node-сборка и локальный предпросмотр .output/server
bun run test:a11y      # Lighthouse CI: доступность 6 шаблонов
bun run test:perf      # Lighthouse CI: бюджеты производительности
bun run test:smoke     # клиентская навигация каталог → курс → глава (нужен preview на :3000)
```

Требования: Node.js ≥ 22 и Bun ≥ 1.2 (см. `engines` в `package.json`).

## Структура

```
src/
  routes/          # файловый роутинг: /, /catalog, /directions, /courses, /legal, /contacts
  components/
    site/          # шапка, подвал, карточки курсов
    course/        # программа курса и рендер Markdown
  data/
    catalog-meta      # лёгкие данные: категории, типы, склонения (для всех страниц)
    catalog           # полный список курсов (грузится в loader)
    directions/       # карточки направлений
    content-types.ts  # типы оглавления, главы и программы
    full/stats.ts     # число недель и глав (генерируется скриптом)
  lib/
    content.ts        # загрузка JSON-контента по URL
    sitemap.ts        # рендер sitemap.xml
  test/               # vitest-тесты
public/
  content/courses/<slug>/course.json     # оглавление курса без текстов
  content/courses/<slug>/chapters/*.json # по одному файлу на главу
  content/programs/<slug>.json           # программа из 5 модулей
  illustrations/                         # иллюстрации глав (WebP + AVIF)
```

Правила работы с данными и производительностью описаны в `AGENTS.md`.

## Контент

- 16 направлений и 946 карточек курсов.
- Полные тексты опубликованы у 24 курсов; остальные находятся в разработке и помечены «Курс
  готовится».
- Тексты **не входят в JS-бандл**: страница курса грузит только `course.json` (~15–20 КБ), страница
  главы — оглавление и один файл главы. Программы грузятся отдельным JSON на курс.
- `fullStats` генерируется из оглавлений перед сборкой: `bun run content:stats`.
- Sitemap собирается на сборке: `bun run sitemap` (файл создаётся только при
  `VITE_PUBLIC_INDEXING=true`).
- Контент кэшируется на 5 минут (`/content/*` в `public/_headers`); JSON перед отдачей сжимается
  edge-хостингом.

## Аккаунты и прогресс

Прогресс работает **локально сразу**: отметки глав и «продолжить чтение» хранятся в
`localStorage` (`lifecraft.progress.v1`), страница `/my` показывает прочитанные курсы. Это работает
без бэкенда и без регистрации.

Для синхронизации между устройствами нужен **Lovable Cloud** (Supabase):

1. Включить Cloud в Lovable.
2. Применить схему из `db/migrations/0001_progress.sql` в SQL-редакторе (не в `supabase/migrations`).
3. Убедиться, что включён вход по email (magic link) и задан redirect на `/login`.
4. Добавить `VITE_SUPABASE_URL` и `VITE_SUPABASE_ANON_KEY` в переменные окружения сборки.

После этого на `/login` появляется форма входа по почте, а прогресс синхронизируется в таблицы
`enrollments` и `chapter_progress` через RPC `touch_course` / `complete_chapter` (по одному запросу
на действие). RLS и `force row level security` не дают читать чужие строки; `anon` не имеет доступа
к таблицам. Экспорт данных — кнопка «Скачать мои данные (JSON)» на `/my` и функция
`export_my_data()`.

Схема — обычный PostgreSQL + Supabase auth, без Lovable-специфичных расширений. Данные можно
перенести: контент лежит в JSON, пользовательские данные выгружаются JSON-ом, миграция применяется к
любому Supabase/Postgres-проекту.

## Изображения и шрифты

**Иллюстрации.** Исходники лежат в `illustrations-src/` (в git не попадают). Скрипт создаёт для
каждой картинки четыре файла в `public/illustrations/`: 960×640 WebP и AVIF плюс 640×427 варианты.
Страницы глав отдают их через `<picture>` с `srcset`/`sizes`.

```bash
bun scripts/optimize-images.ts   # после добавления новых исходников
```

**Hero.** Варианты `hero-448/896` в WebP и AVIF лежат в `src/assets/`; оригинал — в
`illustrations-src/hero.jpg`.

**Шрифты.** Cormorant Garamond и Manrope самохостятся в `src/assets/fonts/` (только кириллица и
латиница, `font-display: swap`). Google Fonts не используется; два ключевых файла прелоадятся.

**Кэш и заголовки.** `public/_headers` задаёт `immutable`-кэш для `/assets/*`, `/illustrations/*` и
`/og/*`, а также базовые security-заголовки.

## Аналитика

Аналитика выключена по умолчанию и включается только после согласия пользователя. Провайдер
выбирается переменными окружения:

| Переменная                | Значения                                 | Смысл                                  |
| ------------------------- | ---------------------------------------- | -------------------------------------- |
| `VITE_ANALYTICS_PROVIDER` | `none` / `console` / `yandex` / `custom` | Провайдер; по умолчанию `none`         |
| `VITE_METRIKA_ID`         | число                                    | Номер счётчика Яндекс Метрики          |
| `VITE_ANALYTICS_ENDPOINT` | URL                                      | Свой first-party collector (POST JSON) |

События: `page_view`, `course_view`, `chapter_start`, `chapter_complete`, `course_complete`,
`auth_magic_link_sent`, `data_export`. UTM-метки и случайный id сессии передаются в событии, без
cookies и персональных данных. В dev-режиме и при `provider=console` события пишутся в
`localStorage` (`lifecraft.analytics.debug.v1`) для отладки.

Баннер согласия показывается только если провайдер настроен. Отказ (`Только необходимое`)
сохраняется в `localStorage` и блокирует все события.

## SEO и индексация

Переменные окружения (см. `.env.example`):

| Переменная             | Значение по умолчанию      | Смысл                                                                                                 |
| ---------------------- | -------------------------- | ----------------------------------------------------------------------------------------------------- |
| `VITE_SITE_URL`        | `https://lifecraft.school` | Канонический домен для canonical, Open Graph и sitemap                                                |
| `VITE_PUBLIC_INDEXING` | `false`                    | Пока `false`, весь сайт отдаёт `noindex,nofollow`, `robots.txt` закрывает обход, `/sitemap.xml` — 404 |

Пока платформа не готова, индексация закрыта целиком — превью и промежуточные сборки не попадут в
поиск. Перед публичным запуском:

1. Выставить `VITE_PUBLIC_INDEXING=true` и пересобрать проект.
2. Проверить `robots.txt` (появится `Sitemap:`) и `/sitemap.xml` (только курсы с текстом, главы и
   разделы; заглушки и юридические черновики не попадают).
3. Отправить sitemap в Search Console и Яндекс.Вебмастер.

Все страницы строят метаданные через `pageHead()` в `src/lib/seo.ts`: canonical, robots, Open Graph,
Twitter и JSON-LD (`Organization`, `Course`, `Article`, `BreadcrumbList`).

## Деплой

Сборка рассчитана на Cloudflare Workers (`nitro`), статика — `public/`. Для локальной проверки
прод-сборки используйте `bun run preview`. Git-история синхронизируется с Lovable — не переписывайте
опубликованные коммиты.
