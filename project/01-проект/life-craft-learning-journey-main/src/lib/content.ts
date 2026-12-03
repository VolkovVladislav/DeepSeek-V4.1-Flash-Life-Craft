import { createIsomorphicFn } from "@tanstack/react-start";

import { categories } from "@/data/catalog-meta";
import type {
  ChapterContent,
  CourseOutline,
  ProgramModule,
  ReadingChapter,
} from "@/data/content-types";

// Контент лежит в public/content и грузится по URL: он больше не входит в JS-бандл.
// createIsomorphicFn разделяет реализацию: на сервере — ASSETS/HTTP, в браузере — fetch.

const outlineCache = new Map<string, CourseOutline | null>();
const chapterCache = new Map<string, ChapterContent | null>();
const programCache = new Map<string, ProgramModule[] | null>();

type AssetsBinding = { fetch: (request: Request) => Promise<Response> };

const fetchContent = createIsomorphicFn()
  .server(async (path: string): Promise<unknown | null> => {
    // Cloudflare Workers: статические ассеты доступны через биндинг ASSETS.
    try {
      const moduleName = "cloudflare:workers";
      const cloudflare = (await import(/* @vite-ignore */ moduleName)) as {
        env?: { ASSETS?: AssetsBinding };
      };
      const assets = cloudflare.env?.ASSETS;
      if (assets) {
        const response = await assets.fetch(new Request(`https://assets.local${path}`));
        return response.ok ? await response.json() : null;
      }
    } catch {
      // Не Cloudflare — идём в HTTP к своему origin.
    }

    const { getRequestUrl } = await import("@tanstack/react-start/server");
    const response = await fetch(new URL(path, getRequestUrl().origin));
    return response.ok ? await response.json() : null;
  })
  .client(async (path: string): Promise<unknown | null> => {
    const response = await fetch(path);
    return response.ok ? await response.json() : null;
  });

async function fetchContentJson<T>(path: string): Promise<T | null> {
  return (await fetchContent(path)) as T | null;
}

export async function loadCourseOutline(slug: string): Promise<CourseOutline | undefined> {
  if (outlineCache.has(slug)) return outlineCache.get(slug) ?? undefined;
  const outline = await fetchContentJson<CourseOutline>(`/content/courses/${slug}/course.json`);
  outlineCache.set(slug, outline);
  return outline ?? undefined;
}

export async function loadChapter(
  slug: string,
  chapter: string,
): Promise<ChapterContent | undefined> {
  const key = `${slug}/${chapter}`;
  if (chapterCache.has(key)) return chapterCache.get(key) ?? undefined;
  const content = await fetchContentJson<ChapterContent>(
    `/content/courses/${slug}/chapters/${chapter}.json`,
  );
  chapterCache.set(key, content);
  return content ?? undefined;
}

/** Плоский список глав в порядке чтения: введение, главы недель, заключение. */
export function readingOrder(outline: CourseOutline): ReadingChapter[] {
  return [
    outline.intro,
    ...outline.weeks.flatMap((week) =>
      week.modules.flatMap((module) =>
        module.chapters.map((chapter) => ({ ...chapter, week: week.title })),
      ),
    ),
    outline.conclusion,
  ];
}

const genericProgram = (slug: string, category: string): ProgramModule[] => {
  const title = categories.find((item) => item.slug === category)?.title ?? slug;
  return [
    {
      title: "Точка входа",
      text: `Почему тема «${title}» касается каждого и с чего начать.`,
      lessons: ["Зачем это нужно", "С чего начать", "Частые ожидания"],
    },
    {
      title: "Как это устроено",
      text: "Механизмы и законы, о которых обычно молчат учебники.",
      lessons: ["Основные понятия", "Как это работает", "Примеры"],
    },
    {
      title: "Ловушки и мифы",
      text: "Самые частые ошибки и как их распознать заранее.",
      lessons: ["Популярные мифы", "Ошибки", "Как проверить себя"],
    },
    {
      title: "Примеры из жизни",
      text: "Разбираем реальные ситуации и объясняем, как знания помогают понимать повседневную жизнь.",
      lessons: ["Рабочие ситуации", "Отношения", "Быт"],
    },
    {
      title: "Целостная картина",
      text: "Объединяем основные идеи курса и предлагаем материалы для дальнейшего чтения.",
      lessons: ["Как связать идеи", "Что читать дальше", "Куда расти"],
    },
  ];
};

export async function loadCourseProgram(course: {
  slug: string;
  category: string;
}): Promise<ProgramModule[]> {
  if (programCache.has(course.slug)) return programCache.get(course.slug) ?? [];
  const program = await fetchContentJson<ProgramModule[]>(`/content/programs/${course.slug}.json`);
  const result = program?.length ? program : genericProgram(course.slug, course.category);
  programCache.set(course.slug, result);
  return result;
}
