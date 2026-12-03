import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { describe, expect, it } from "vitest";

import { categories } from "@/data/catalog-meta";
import { courses } from "@/data/catalog";
import { directionCards } from "@/data/directions";
import type { ProgramModule } from "@/data/content-types";

const readProgram = (slug: string): ProgramModule[] =>
  JSON.parse(
    readFileSync(resolve(`public/content/programs/${slug}.json`), "utf8"),
  ) as ProgramModule[];

describe("каталог и программы из JSON-контента", () => {
  it("у каждой карточки направления есть программа из 5 модулей", () => {
    for (const list of Object.values(directionCards)) {
      for (const [slug] of list) {
        expect(readProgram(slug), slug).toHaveLength(5);
      }
    }
  });

  it("у каждого курса каталога есть непустая программа", () => {
    for (const course of courses) {
      expect(readProgram(course.slug).length, course.slug).toBeGreaterThan(0);
    }
  }, 30000);

  it("шапка и карточки не подключают полный список курсов", () => {
    // chrome.tsx входит в корневой макет; импорт @/data/catalog вернёт весь каталог в общий бандл.
    const chrome = readFileSync("src/components/site/chrome.tsx", "utf8");
    const meta = readFileSync("src/data/catalog-meta.ts", "utf8");
    expect(chrome).not.toMatch(/from "@\/data\/catalog"/);
    expect(meta).not.toMatch(/from "\.\/(catalog|direction-courses|directions|people-courses)"/);
  });
});

describe("иконки направлений", () => {
  it("для каждого направления есть иконка в явном списке", () => {
    const chrome = readFileSync("src/components/site/chrome.tsx", "utf8");
    const block = chrome.slice(
      chrome.indexOf("const categoryIcons"),
      chrome.indexOf("};", chrome.indexOf("const categoryIcons")),
    );
    for (const category of categories) {
      expect(block, `${category.slug}: ${category.icon}`).toMatch(
        new RegExp(`\\b${category.icon}\\b`),
      );
    }
  });
});
