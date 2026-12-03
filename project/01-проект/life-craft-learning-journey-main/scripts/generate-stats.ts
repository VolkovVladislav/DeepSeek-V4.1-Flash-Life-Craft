/**
 * Собирает src/data/full/stats.ts из JSON-оглавлений.
 * Запускается перед сборкой, чтобы карточки курсов не расходились с контентом.
 *
 * Запуск: bun scripts/generate-stats.ts
 */
import { readdir, readFile, writeFile } from "node:fs/promises";
import path from "node:path";

import type { CourseOutline } from "../src/data/content-types";

const ROOT = process.cwd();
const COURSES = path.join(ROOT, "public/content/courses");
const OUT = path.join(ROOT, "src/data/full/stats.ts");

const stats: Record<string, [number, number]> = {};
for (const slug of await readdir(COURSES)) {
  const raw = await readFile(path.join(COURSES, slug, "course.json"), "utf8");
  const outline = JSON.parse(raw) as CourseOutline;
  const chapters =
    2 +
    outline.weeks.reduce(
      (sum, week) => sum + week.modules.reduce((n, module) => n + module.chapters.length, 0),
      0,
    );
  stats[slug] = [outline.weeks.length, chapters];
}

const sorted = Object.fromEntries(Object.entries(stats).sort(([a], [b]) => a.localeCompare(b)));

// Форматируем вручную, как требует prettier: пары остаются в одну строку.
// JSON.stringify(..., null, 2) разбивает [weeks, chapters] на три строки и
// ломает `prettier --check` / `eslint` (правило prettier/prettier).
const body = Object.entries(sorted)
  .map(([slug, [weeks, chapters]]) => `  ${JSON.stringify(slug)}: [${weeks}, ${chapters}],\n`)
  .join("");

await writeFile(
  OUT,
  `// Сгенерировано scripts/generate-stats.ts. Недели и главы (включая введение и заключение).\n` +
    `export const fullStats: Record<string, [number, number]> = {\n${body}};\n`,
  "utf8",
);
console.log(`stats: ${Object.keys(sorted).length} курсов`);
