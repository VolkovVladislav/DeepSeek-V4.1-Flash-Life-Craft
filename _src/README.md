# крафт новый — снимок проекта LIFE CRAFT

## Состав

- `01-проект/life-craft-learning-journey-main/` — исходники со всеми изменениями S0–S7.
  Кеши (`node_modules`, `.output`, `.lighthouseci`, `.wrangler`, `.tanstack`) исключены:
  перед запуском `bun install`.
- `02-отчёты/` — аудит, план, Excel-реестр задач, отчёты по этапам, памятка.
- `03-переписка/переписка.md` — вся стенограмма диалога.
- `START-HERE.md` — правила и порядок работы для ИИ.

## Запуск

```bash
cd 01-проект/life-craft-learning-journey-main
bun install
bun run dev        # http://127.0.0.1:5173
```

## Где что лежит (важно для правок)

| Что | Файл |
|---|---|
| Названия и описания курсов | `src/data/catalog.ts` |
| Категории и склонения | `src/data/catalog-meta.ts` |
| Карточки направлений | `src/data/directions/cards.ts` |
| Оглавления курсов | `public/content/courses/<slug>/course.json` |
| Главы | `public/content/courses/<slug>/chapters/<slug>.json` |
| Программы курсов | `public/content/programs/<slug>.json` |
| Загрузка контента | `src/lib/content.ts` |
| SEO | `src/lib/seo.ts` |
| Схема БД и RPC | `db/migrations/0001_progress.sql` |
