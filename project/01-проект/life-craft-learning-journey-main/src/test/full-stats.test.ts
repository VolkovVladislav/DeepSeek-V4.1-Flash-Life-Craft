import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { describe, expect, it } from "vitest";

import { courses } from "@/data/catalog";
import type { CourseOutline } from "@/data/content-types";
import { fullStats } from "@/data/full/stats";

const readOutline = (slug: string): CourseOutline =>
  JSON.parse(
    readFileSync(resolve(`public/content/courses/${slug}/course.json`), "utf8"),
  ) as CourseOutline;

const chapterCount = (outline: CourseOutline) =>
  2 +
  outline.weeks.reduce(
    (sum, week) => sum + week.modules.reduce((n, m) => n + m.chapters.length, 0),
    0,
  );

describe("карточка курса совпадает с JSON-контентом", () => {
  it("«Читать людей» — 4 недели и число глав из оглавления", () => {
    const course = courses.find((x) => x.slug === "read-people");
    expect(course?.duration).toBe("4 недели");
    // Курс вырос до 20 глав: добавлены «Базовая линия» и «Тактильный канал».
    expect(course?.lessons).toBe(chapterCount(readOutline("read-people")));
  });

  it("у каждого курса с текстом число глав в карточке равно числу глав в оглавлении", () => {
    for (const slug of Object.keys(fullStats)) {
      const outline = readOutline(slug);
      const course = courses.find((x) => x.slug === slug);
      expect(course?.lessons, slug).toBe(chapterCount(outline));
      expect(fullStats[slug]?.[0], slug).toBe(outline.weeks.length);
      expect(fullStats[slug]?.[1], slug).toBe(chapterCount(outline));
    }
  });
});
