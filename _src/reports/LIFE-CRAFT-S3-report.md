# S3 — доступность до WCAG 2.2 AA: отчёт

**Дата:** 29 ноября 2026
**Статус:** 11 из 12 задач закрыты; S3-12 — автоматическая часть в CI работает, ручной прогон VoiceOver остаётся за командой.

---

## Результат в цифрах

| Проверка | До | После |
|---|---:|---:|
| Lighthouse a11y, главная | 93 | **100** |
| Lighthouse a11y, каталог | 93 | **100** |
| Lighthouse a11y, страница курса | — | **100** |
| Lighthouse a11y, глава | 92 | **100** |
| Lighthouse a11y, направление | — | **100** |
| Lighthouse a11y, «О платформе» | — | **100** |
| Контраст `accent` как текст | 2,40:1 | **4,90:1** (`accent-text`) |
| Контраст границы поля ввода | 1,29:1 | **3,13:1** |

Автоматический гейт `bun x lhci autorun` проходит на всех 6 шаблонах с `minScore: 1`.

---

## Что сделано

| ID | Задача | Результат |
|---|---|---|
| S3-01 | Контраст | Новый токен `--accent-text: oklch(0.54 0.12 55)` (4,9:1 на фоне, 5,2:1 на карточке); `text-accent` заменён на `text-accent-text` во всех текстах и иконках на светлом фоне. Тёмные плашки (логотип, аватар автора) сохранили старый акцент |
| S3-02 | Границы полей | `--input: oklch(0.64 0.02 85)` — 3,13:1; поиск в каталоге использует `border-input` |
| S3-03 | Порядок заголовков | `main`-лендмарк на главной и страницах ошибок; футер `h4` → `h2`; в каталоге и на направлении добавлены скрытые `h2` перед сеткой карточек |
| S3-04 | Alt и подписи | В главах `alt=""`, подпись остаётся видимой; дублирование описания убрано |
| S3-05 | Размеры изображений | У иллюстраций `width={1280} height={853}` и `decoding="async"` — CLS исключён |
| S3-06 | Skip-link | «Перейти к содержанию» появляется по Tab, ведёт на `#content` с `tabIndex={-1}` |
| S3-07 | Фокус | Глобальный `:focus-visible` с `outline: 2px var(--ring)` и отступом |
| S3-08 | Анимации | `prefers-reduced-motion: reduce` отключает `animate-rise` и `animate-drift` |
| S3-09 | ARIA | Рейтинги читаются как «Рейтинг 4,9 из 5»; звёзды `aria-hidden`; `aria-current="page"` в шапке |
| S3-10 | Тап-таргеты | Пункты меню, логотип, кнопка «Войти» и ссылки футера — минимум 44 px / 24 px |
| S3-11 | Поиск | Настоящий `<label for>`, иконка `aria-hidden`, статус результатов `role="status" aria-live="polite"` |
| S3-12 | Автотесты | Lighthouse CI (axe-core) на 6 шаблонах + job `a11y` в GitHub Actions |

---

## Автоматизация

Добавлены:

- `@lhci/cli` и `.lighthouserc.json`: 6 URL, только категория accessibility, порог `1`.
- Скрипт `bun run test:a11y` (сборка node-сервера + прогон).
- Job `a11y` в `.github/workflows/ci.yml`: build + `bunx lhci autorun`.
- `.lighthouseci/` в `.gitignore`.

Локальный прогон:

```bash
bun run test:a11y
# All results processed! — 6/6, accessibility 100
```

По пути LHCI поймал регрессию: на главной не было `<main>` (`landmark-one-main`), из-за чего оценка упала до 0.98. Добавлен `main` на главную, 404 и экран ошибки — гейт снова зелёный.

---

## Что осталось

**S3-12 — ручной прогон VoiceOver.** Автоматические проверки (axe/Lighthouse) покрывают контраст, заголовки, alt, ARIA и лендмарки, но не качество озвучивания и порядок фокуса в реальном скринридере. В этом окружении VoiceOver недоступен, поэтому задача отмечена «На проверке» — её нужно пройти на macOS вручную перед запуском.

Также стоит помнить: Lighthouse a11y не проверяет `target-size` по WCAG 2.2 в полном объёме и не заменяет экспертную проверку клавиатурной навигации.

---

## Файлы

- `src/styles.css` — токены `accent-text`, `input`, `:focus-visible`, reduced-motion.
- `src/components/course/Prose.tsx` — изображения без дублирующего alt, с размерами.
- `src/components/site/chrome.tsx` — заголовки футера, тап-таргеты, ARIA рейтингов и навигации.
- `src/components/site/breadcrumbs.tsx` — контрастные разделители.
- `src/routes/__root.tsx` — skip-link, `#content`, `main` на 404/ошибке.
- `src/routes/index.tsx`, `catalog.tsx`, `courses.$slug.tsx`, `courses.$slug_.$chapter.tsx`, `directions.$slug.tsx` — заголовки, поиск, разметка.
- `.lighthouserc.json`, `.github/workflows/ci.yml`, `package.json` — гейт доступности.

---

## Следующий шаг

**S4 — производительность:** иллюстрации 30 МБ → ≈9 МБ, hero 455 КБ → WebP/AVIF, `srcset`, immutable-кэш для `/illustrations/*`, самохостинг шрифтов с preload, Lighthouse-бюджеты в CI.