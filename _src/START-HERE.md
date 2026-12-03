# СТАРТ — передача проекта LIFE CRAFT другому ИИ

Если вы (ИИ) продолжили работу — прочитайте этот файл полностью, затем `README.md`,
`02-отчёты/LIFE-CRAFT-MEMO-2026-11-30.md` и `01-проект/life-craft-learning-journey-main/AGENTS.md`.

## Что это

LIFE CRAFT — образовательная платформа: TanStack Start, React 19, TypeScript, Tailwind 4,
Cloudflare Workers. Контент — статические JSON-файлы. 24 полных курса, 400 глав, 946 программ,
97 иллюстраций. Сайт **сознательно закрыт от индексации** до 100% готовности.

## Статус на момент передачи (30.11.2026)

- S0–S5 закрыты. S6 — только локальный прогресс; облако (Lovable Cloud/Supabase) не включено.
- S7 — аналитика consent-first готова, дашборд отложен.
- S8–S12 не начаты. Ближайший безопасный шаг — S11 (E2E/visual/a11y), затем S10 (контент).
- Оплата (S8) — только после решения владельца о провайдере и юрлице.

## Жёсткие правила (нарушать нельзя)

1. Только Bun: `bun install`, `bun run ...`; никаких `package-lock.json`/`pnpm-lock.yaml`.
2. Индексация закрыта: `VITE_PUBLIC_INDEXING=false`. Не открывать до 100% готовности.
3. SEO только через `pageHead()` из `src/lib/seo.ts`; canonical/robots вручную не писать.
4. Контент только в `public/content/**/*.json`; читать через `src/lib/content.ts`.
   JSON не импортировать в JS-модули.
5. Названия курсов, описания и категории — **только в `src/data/catalog.ts` и
   `src/data/catalog-meta.ts`**. Не дублировать их в JSON глав и не переименовывать курсы
   без явного указания владельца.
6. Серверные импорты — только внутри `createIsomorphicFn` (иначе dev падает import-protection).
7. `fullStats` — `bun run content:stats`; sitemap — `bun run sitemap`.
8. Иллюстрации — только `scripts/optimize-images.ts`; рядом обязательны `.avif` и `-640`.
9. Шрифты локальные, без Google Fonts/CDN. `public/_headers` — единственный источник
   cache/security-заголовков.
10. Supabase грузить лениво; прогресс — только через RPC из `db/migrations/0001_progress.sql`,
    `user_id` из клиента не передавать.
11. Схема БД — `db/migrations/`; `supabase/migrations/` не трогать (правило Lovable).
12. Аналитика — только после согласия, без ПД и рекламных cookie.
13. Не переписывать опубликованную историю Lovable (никаких force-push/rebase/amend).

## Обязательная проверка перед работой

```bash
cd 01-проект/life-craft-learning-journey-main
bun install
bun run typecheck && bun run test && bun run lint && bun run build
```

Ожидаемо: 0 ошибок типов, все тесты зелёные, main ~107 КБ gzip.

## Готовый промпт

> Ты продолжаешь проект LIFE CRAFT. Сначала прочитай `START-HERE.md`, `README.md`,
> `02-отчёты/LIFE-CRAFT-MEMO-2026-11-30.md` и `AGENTS.md` проекта. Не меняй правила: Bun,
> закрытая индексация, контент и названия в JSON/каталоге, RLS/RPC, consent-first аналитика.
> Проверь состояние сборки. **Не переименовывай курсы и не переписывай контент без явного
> запроса.** Сначала предложи план и покажи, какие файлы изменишь.
