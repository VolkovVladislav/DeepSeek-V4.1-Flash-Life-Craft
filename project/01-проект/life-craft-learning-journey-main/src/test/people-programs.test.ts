import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { describe, expect, it } from "vitest";

import { courses } from "@/data/catalog";
import type { ProgramModule } from "@/data/content-types";

const readProgram = (slug: string): ProgramModule[] =>
  JSON.parse(
    readFileSync(resolve(`public/content/programs/${slug}.json`), "utf8"),
  ) as ProgramModule[];

describe("предварительные программы «Люди насквозь»", () => {
  const people = courses.filter((course) => course.category === "psychology");

  it("сохраняет пять содержательных модулей для каждого из 50 курсов", () => {
    expect(people).toHaveLength(50);
    for (const course of people) {
      const program = readProgram(course.slug);
      expect(program, course.slug).toHaveLength(5);
      for (const module of program) {
        expect(module.title.trim(), course.slug).not.toBe("");
        expect(module.text.trim(), course.slug).not.toBe("");
        expect(module.lessons.length, course.slug).toBeGreaterThanOrEqual(3);
        expect(
          module.lessons.every((topic) => topic.trim().length > 0),
          course.slug,
        ).toBe(true);
      }
    }
  });

  it("не предлагает задания, тесты, дневники, отчёты и сертификаты", () => {
    const prohibited =
      /задани|упражнени|практикум|(?:^|[\s;])тест(?:[\s;,.]|$)|дневник|отч[её]т|тренаж[её]р|сертифик|итоговый проект/i;
    for (const course of people) {
      for (const module of readProgram(course.slug)) {
        expect([module.title, module.text, ...module.lessons].join("; "), course.slug).not.toMatch(
          prohibited,
        );
      }
    }
  });
});
