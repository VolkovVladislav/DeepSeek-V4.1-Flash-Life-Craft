export type ChapterMeta = { slug: string; title: string; minutes: number };

export type ContentModule = {
  title: string;
  text: string;
  chapters: ChapterMeta[];
};

export type ContentWeek = {
  title: string;
  summary: string;
  hours: string;
  modules: ContentModule[];
};

/** Оглавление курса без текстов глав — то, что грузит страница курса. */
export type CourseOutline = {
  slug: string;
  description: string;
  audience: string[];
  outcomes: string[];
  weeks: ContentWeek[];
  intro: ChapterMeta;
  conclusion: ChapterMeta;
  further: string[];
  sources: string[];
};

export type ChapterContent = ChapterMeta & { body: string };

export type ReadingChapter = ChapterMeta & { week?: string };

/** Программа курса: 5 модулей, которые показываются до появления полного текста. */
export type ProgramModule = {
  title: string;
  text: string;
  lessons: string[];
};
