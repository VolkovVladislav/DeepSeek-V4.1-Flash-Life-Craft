# S2 — SEO-гигиена: отчёт о выполнении

**Дата:** 29 ноября 2026
**Статус:** 10 из 12 задач закрыты; S2-11 и S2-12 отложены до появления домена.
**Главный принцип:** пока платформа не готова, сайт полностью закрыт от индексации. Открытие — одной переменной окружения перед публичным запуском.

---

## Что сделано

| ID | Задача | Результат |
|---|---|---|
| S2-01 | Canonical | `SITE_URL` и `canonicalLink()`; canonical на всех страницах, включая пагинацию каталога |
| S2-02 | Заглушки | Курсы без полного текста — `noindex,follow`; в sitemap не попадают |
| S2-03 | Sitemap и robots | `/sitemap.xml` — 445 URL (5 статических + 16 направлений + 24 курса + 400 глав); `/robots.txt` генерируется сервером |
| S2-04 | Поисковые URL | `?q=` и `?dir=` — `noindex,follow`, canonical на `/catalog` |
| S2-05 | Неизвестный `dir` | `?dir=nonsense` → **404** вместо пустой выдачи 200 |
| S2-06 | Open Graph | `og-default.png` 1200×630, `og:image`, `twitter:image`, `og:locale=ru_RU`, `og:site_name` |
| S2-07 | JSON-LD | `Organization` (главная), `Course` (курс), `Article` (глава), `BreadcrumbList` |
| S2-08 | Пагинация | Каталог по 24 карточки, `?page=`, настоящие ссылки «Назад/Вперёд», 40 страниц |
| S2-09 | Description глав | Первые ~150 символов текста без markdown |
| S2-10 | Хлебные крошки | На направлении, курсе и главе; видны и в разметке |
| S2-11 | Search Console / Вебмастер | **Отложено** — нужен домен и публичный запуск |
| S2-12 | www/https/редиректы | **Отложено** — настраивается на домене/Cloudflare |

---

## Режим «до запуска» (по умолчанию)

`VITE_PUBLIC_INDEXING=false` — именно это состояние отгружается сейчас:

| Что | Поведение |
|---|---|
| `meta robots` | `noindex,nofollow` на **всех** страницах |
| `/robots.txt` | `User-agent: *` + `Disallow: /` |
| `/sitemap.xml` | 404 |
| Превью и промежуточные сборки | Не попадут в поиск |

## Режим «запуск»

`VITE_PUBLIC_INDEXING=true` + `VITE_SITE_URL=https://ваш-домен` → пересборка:

| Что | Поведение |
|---|---|
| Главная, направления, курсы с текстом, главы, «О платформе», контакты | `index,follow` |
| Курсы без полного текста | `noindex,follow` |
| `?q=` / `?dir=` | `noindex,follow` + canonical на `/catalog` |
| `/robots.txt` | `Allow: /` + `Sitemap: https://домен/sitemap.xml` |
| `/sitemap.xml` | 200, только индексируемые URL |

---

## Проверки

```bash
bun run typecheck        # 0 ошибок
bun run test             # 33/33 (добавлены 6 тестов SEO и sitemap)
bun run lint             # 0 ошибок
bun run format:check     # OK
bun run build            # Cloudflare Worker
bun run preview          # проверены оба режима индексации
```

Проверено в production-сборке:

- **Prelaunch:** `robots.txt` → `Disallow: /`; `/sitemap.xml` → 404; все страницы `noindex,nofollow`.
- **Indexing on:** `robots.txt` → `Allow` + `Sitemap`; sitemap 200, **445 URL**; главная/курс — `index,follow`; заглушка — `noindex,follow`; поиск — `noindex,follow` + canonical `/catalog`.
- JSON-LD парсится: `Organization`; `Course` + `BreadcrumbList`; `Article` + `BreadcrumbList`.
- Description главы — 147 символов, без markdown.
- `/catalog?page=2` — 24 карточки, canonical с `?page=2`, ссылки на 3-ю страницу; `?dir=nonsense` — 404.
- OG-картинка отдаётся: 200, `image/png`, 29 КБ.

---

## Найденная и исправленная регрессия

Первая сборка S2 увеличила главный чанк с 327 до **488 КБ** raw (103 → 154 КБ gzip): статический импорт каталога в маршруте попал в общий бандл, потому что loader маршрута стал частью главного чанка.

Исправлено: каталог грузится динамически внутри loader (`await import("@/data/catalog")`), `categories` берутся из лёгкого `catalog-meta`. Итог — **329 КБ raw / 104 КБ gzip**, данные каталога снова в отдельном чанке (166 КБ).

---

## Файлы

- `src/lib/seo.ts` — canonical, robots, OG, JSON-LD, `excerpt`, `pageHead`.
- `src/lib/sitemap.server.ts` — sitemap и robots.
- `src/server.ts` — отдача `/sitemap.xml` и `/robots.txt`, prelaunch-гейт.
- `src/components/site/breadcrumbs.tsx` — хлебные крошки.
- `public/og/og-default.png` — OG-изображение 1200×630.
- `src/routes/*` — все страницы переведены на `pageHead()`; каталог — на серверную пагинацию.
- `.env.example` — `VITE_SITE_URL`, `VITE_PUBLIC_INDEXING`.
- `src/test/seo.test.ts` — 6 тестов.

---

## Следующий шаг

**S3 — доступность до WCAG AA:** контраст, порядок заголовков, alt без дублей, `width/height`, skip-link, focus-visible, reduced-motion, axe в CI. После S3 — S4 (изображения и шрифты). Сейчас сайт закрыт от индексации, поэтому SEO-эффект S2 проявится только после `VITE_PUBLIC_INDEXING=true`.