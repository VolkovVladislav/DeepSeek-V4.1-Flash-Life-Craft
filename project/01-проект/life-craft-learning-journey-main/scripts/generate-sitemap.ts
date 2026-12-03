/**
 * Генерирует public/sitemap.xml из JSON-контента.
 * При VITE_PUBLIC_INDEXING != true файл удаляется — индексация закрыта.
 *
 * Запуск: bun scripts/generate-sitemap.ts
 */
import { readdir, readFile, rm, writeFile } from "node:fs/promises";
import path from "node:path";

import { categories } from "../src/data/catalog-meta";
import type { CourseOutline, ReadingChapter } from "../src/data/content-types";
import { renderSitemap } from "../src/lib/sitemap";

const ROOT = process.cwd();
const COURSES_DIR = path.join(ROOT, "public/content/courses");
const OUT = path.join(ROOT, "public/sitemap.xml");

if (process.env.VITE_PUBLIC_INDEXING !== "true") {
  await rm(OUT, { force: true });
  console.log("sitemap: индексация закрыта, файл не создаётся");
  process.exit(0);
}

const paths: string[] = ["/", "/catalog", "/directions", "/about", "/contacts"];
for (const category of categories) paths.push(`/directions/${category.slug}`);

const order = (outline: CourseOutline): ReadingChapter[] => [
  outline.intro,
  ...outline.weeks.flatMap((week) =>
    week.modules.flatMap((module) =>
      module.chapters.map((chapter) => ({ ...chapter, week: week.title })),
    ),
  ),
  outline.conclusion,
];

for (const slug of await readdir(COURSES_DIR)) {
  const raw = await readFile(path.join(COURSES_DIR, slug, "course.json"), "utf8");
  const outline = JSON.parse(raw) as CourseOutline;
  paths.push(`/courses/${slug}`);
  for (const chapter of order(outline)) paths.push(`/courses/${slug}/${chapter.slug}`);
}

const baseUrl = process.env.VITE_SITE_URL ?? "https://lifecraft.school";
await writeFile(OUT, renderSitemap(paths, baseUrl), "utf8");
console.log(`sitemap: ${paths.length} URL`);
