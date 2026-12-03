<!-- LOVABLE:BEGIN -->

> [!IMPORTANT]
> This project is connected to [Lovable](https://lovable.dev). Avoid rewriting
> published git history — force pushing, or rebasing/amending/squashing commits
> that are already pushed — as it rewrites history on Lovable's side and the
> user will likely lose their project history.
>
> Commits you push to the connected branch sync back to Lovable and show up in
> the editor, so keep the branch in a working state.

## What Lovable manages

Rules outside this block are the project's own. Change the pieces below in
Lovable, not by hand. With the [Lovable MCP](https://mcp.lovable.dev)
connected, `send_message` asks Lovable to do it; otherwise ask the user to
use the editor.

- **Database.** Do not add or edit `supabase/migrations/` or `drizzle/`.
  Ask Lovable to change the schema.
- **Generated files.** Do not edit a file whose header says it is automatically
  generated.
- **AI gateway.** Keep model calls on Lovable's gateway, and keep
  `LOVABLE_API_KEY` out of browser code.
- **Connectors.** Lovable provides native connectors. `list_connectors` shows
  which are enabled; `add_connector` only returns the dashboard link. When a
  connector is enabled, calls go through the connector gateway and need
  `LOVABLE_API_KEY`. When Lovable does not provide one, users can bring their
  own key and store it in Secrets.
- **Secrets.** Lovable manages them. Do not put secret values in the repo.

<!-- LOVABLE:END -->

- Пакетный менеджер — Bun (`bun.lock` единственный lock-файл). Не добавляйте `package-lock.json` или `pnpm-lock.yaml`; команды запускайте через `bun run`. Why: разные менеджеры дают разные деревья зависимостей и ломают сборку.
- `bun run typecheck`, `bun run test`, `bun run lint`, `bun run format:check` и `bun run build` должны проходить до пуша — это гейт CI.
- SEO: каждая страница строит head через `pageHead()` из `src/lib/seo.ts`. Не добавляйте `meta robots` и `canonical` вручную — они выводятся из `indexable` и пути. Why: единый формат JSON-LD и canonical без расхождений.
- Индексация по умолчанию закрыта (`VITE_PUBLIC_INDEXING=false`): `robots.txt` отдаёт `Disallow: /`, `/sitemap.xml` — 404. Открывать только перед публичным запуском. Why: превью и промежуточные сборки не должны попасть в поиск.
- Иллюстрации оптимизируются только скриптом `scripts/optimize-images.ts` из `illustrations-src/`. Ручная правка файлов в `public/illustrations/` недопустима: рядом с `.webp` должны лежать `.avif` и `-640`-варианты, иначе `<picture>` в `Prose.tsx` отдаст битые ссылки.
- Шрифты самохостятся в `src/assets/fonts/` и подключаются через `@font-face` в `styles.css`. Не добавляйте Google Fonts и внешние CDN: они ломают preload и приватность. Why: локальные шрифты снимают блокирующую цепочку запросов.
- `public/_headers` — единственный источник cache-control и security-заголовков для edge-хостинга. Локальный `scripts/preview-server.ts` повторяет их для честных замеров Lighthouse.
- Бэкенд — Lovable Cloud (Supabase). Схему БД заводите через Lovable; SQL для применения лежит в `db/migrations/0001_progress.sql`, но не в `supabase/migrations/`. Why: AGENTS Lovable запрещает ручные миграции.
- Auth и прогресс: `src/lib/supabase.ts` загружает клиент лениво, `src/lib/progress.ts` хранит прогресс локально и синхронизирует его через RPC `touch_course`/`complete_chapter`/`get_my_progress`/`merge_chapters`. Не добавляйте второй источник правды и не импортируйте Supabase статически в корневой бандл. Why: без Cloud сайт должен работать локально, а библиотека не должна утяжелять main.
- Все операции с прогрессом идут через функции миграции `db/migrations/0001_progress.sql`, которые берут пользователя из `auth.uid()`; не передавайте `user_id` из клиента и не пишите в таблицы напрямую. Why: это исключает подмену пользователя и сокращает число запросов.
- Экспорт данных обязателен: `export_my_data()` и кнопка на `/my`; при изменении схемы не ломайте экспорт и миграции.
- Ключи `VITE_SUPABASE_URL`/`VITE_SUPABASE_ANON_KEY` берутся из окружения, в репозиторий не попадают.
- Контент живёт в `public/content`: `courses/<slug>/course.json` (оглавление без текстов), `courses/<slug>/chapters/<slug>.json` (одна глава) и `programs/<slug>.json` (5 модулей). Читайте его только через `loadCourseOutline` / `loadChapter` / `loadCourseProgram` из `src/lib/content.ts`. Не импортируйте JSON в JS-модули и не возвращайте тексты глав в loader-данных соседних страниц. Why: контент вне бандла — иначе Worker упирается в лимит и каждая глава тянет весь курс.
- `src/data/full/stats.ts` генерируется `bun run content:stats` из `public/content`; не редактируйте его вручную. Сборка запускает генератор до `vite build`. Why: карточки курсов должны совпадать с оглавлениями без загрузки текстов.
- Catalog data is split: light helpers and categories in src/data/catalog-meta.ts (safe for header/footer/cards on every page), the full course list in src/data/catalog.ts, direction cards [slug, title, subtitle] in src/data/directions/cards.ts. Why: importing the course list into shared components put ~3 MB into the main bundle of every page.
- Never import @/data/catalog (or programs) from src/components/site/chrome.tsx or other root-layout code; in routes load it inside loader via await import("@/data/catalog"). The catalog-split test guards this.
- Category icons are an explicit map in chrome.tsx (categoryIcons); do not use import * from lucide-react. When adding a direction, add its icon to the map.
- Course page sends only the outline (courseOutline) and chapter pages send neighbours as { slug, title } — keep chapter bodies out of loader data except the current chapter.
