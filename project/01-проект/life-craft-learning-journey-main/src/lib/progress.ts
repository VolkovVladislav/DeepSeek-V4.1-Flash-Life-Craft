import { useEffect, useState } from "react";
import { getSupabase } from "./supabase";

export type CourseProgress = { completed: string[]; last?: string; updatedAt: number };

const STORAGE_KEY = "lifecraft.progress.v1";
const EVENT = "lifecraft:progress";
const mergedUsers = new Set<string>();

type ProgressMap = Record<string, CourseProgress>;
type RemoteProgress = {
  chapters?: Array<{ course_slug: string; chapter_slug: string }>;
  enrollments?: Array<{ course_slug: string; last_chapter: string | null }>;
};

const empty = (): CourseProgress => ({ completed: [], updatedAt: 0 });

function readAll(): ProgressMap {
  if (typeof window === "undefined") return {};
  try {
    const raw = window.localStorage.getItem(STORAGE_KEY);
    return raw ? (JSON.parse(raw) as ProgressMap) : {};
  } catch {
    return {};
  }
}

function writeAll(map: ProgressMap) {
  if (typeof window === "undefined") return;
  window.localStorage.setItem(STORAGE_KEY, JSON.stringify(map));
  window.dispatchEvent(new CustomEvent(EVENT));
}

export function getCourseProgress(slug: string): CourseProgress {
  return readAll()[slug] ?? empty();
}

export function allCourseProgress(): Array<{ slug: string; progress: CourseProgress }> {
  return Object.entries(readAll())
    .filter(([, progress]) => progress.completed.length > 0 || progress.last)
    .map(([slug, progress]) => ({ slug, progress }));
}

/** Сбрасывает кэш слияния при выходе, чтобы следующий вход снова подтянул облако. */
export function resetMergeCache() {
  mergedUsers.clear();
}

export function markChapterLast(slug: string, chapter: string, userId?: string | null) {
  const current = getCourseProgress(slug);
  const changed = current.last !== chapter;
  const map = readAll();
  map[slug] = { ...current, last: chapter, updatedAt: Date.now() };
  writeAll(map);
  // Не пишем в БД, если глава не изменилась: экономия запросов.
  if (userId && changed) void touchRemote(slug, chapter);
}

export async function markChapterCompleted(
  slug: string,
  chapter: string,
  userId?: string | null,
): Promise<void> {
  const current = getCourseProgress(slug);
  const completed = current.completed.includes(chapter)
    ? current.completed
    : [...current.completed, chapter];
  const map = readAll();
  map[slug] = { completed, last: chapter, updatedAt: Date.now() };
  writeAll(map);

  if (userId) {
    const client = await getSupabase();
    if (client) {
      await client.rpc("complete_chapter", {
        p_course_slug: slug,
        p_chapter_slug: chapter,
      });
    }
  }
}

async function touchRemote(slug: string, chapter: string) {
  const client = await getSupabase();
  await client?.rpc("touch_course", { p_course_slug: slug, p_chapter_slug: chapter });
}

/** Подтягивает облачный прогресс один раз за сессию и отправляет локальные главы, которых нет в облаке. */
export async function mergeRemoteProgress(userId: string): Promise<void> {
  if (mergedUsers.has(userId)) return;
  mergedUsers.add(userId);

  const client = await getSupabase();
  if (!client) return;

  const { data, error } = await client.rpc("get_my_progress");
  if (error || !data) return;
  const remote = data as RemoteProgress;

  const map = readAll();
  const remoteChapters = new Map<string, Set<string>>();
  for (const row of remote.chapters ?? []) {
    const set = remoteChapters.get(row.course_slug) ?? new Set<string>();
    set.add(row.chapter_slug);
    remoteChapters.set(row.course_slug, set);
  }

  for (const [slug, set] of remoteChapters) {
    const current = map[slug] ?? empty();
    const completed = new Set([...current.completed, ...set]);
    map[slug] = { ...current, completed: [...completed], updatedAt: Date.now() };
  }

  const toPush: Array<Record<string, string>> = [];
  for (const [slug, current] of Object.entries(map)) {
    for (const chapter of current.completed) {
      if (!remoteChapters.get(slug)?.has(chapter)) {
        toPush.push({
          course_slug: slug,
          chapter_slug: chapter,
          completed_at: new Date().toISOString(),
        });
      }
    }
  }
  if (toPush.length) {
    await client.rpc("merge_chapters", { p_entries: toPush });
  }

  for (const row of remote.enrollments ?? []) {
    if (!row.last_chapter) continue;
    const current = map[row.course_slug] ?? empty();
    if (!current.last) {
      map[row.course_slug] = {
        ...current,
        last: row.last_chapter,
        updatedAt: Date.now(),
      };
    }
  }
  writeAll(map);
}

/** Экспорт данных: облако (если есть сессия) или локальный прогресс. */
export async function exportUserData(userId?: string | null): Promise<unknown> {
  const local = {
    exported_at: new Date().toISOString(),
    source: "local-storage",
    courses: readAll(),
  };
  if (!userId) return local;

  const client = await getSupabase();
  if (!client) return local;

  await mergeRemoteProgress(userId);
  const { data, error } = await client.rpc("export_my_data");
  if (error || !data) return local;
  return { ...(data as Record<string, unknown>), source: "database", local_courses: readAll() };
}

/** Клиентский хук: прогресс курса из localStorage, обновляется после отметок. */
export function useCourseProgress(slug: string): CourseProgress {
  const [progress, setProgress] = useState<CourseProgress>(empty);
  useEffect(() => {
    const update = () => setProgress(getCourseProgress(slug));
    update();
    window.addEventListener(EVENT, update);
    window.addEventListener("storage", update);
    return () => {
      window.removeEventListener(EVENT, update);
      window.removeEventListener("storage", update);
    };
  }, [slug]);
  return progress;
}

/** Клиентский хук: все курсы с локальным прогрессом. */
export function useAllProgress(): Array<{ slug: string; progress: CourseProgress }> {
  const [items, setItems] = useState<Array<{ slug: string; progress: CourseProgress }>>([]);
  useEffect(() => {
    const update = () => setItems(allCourseProgress());
    update();
    window.addEventListener(EVENT, update);
    window.addEventListener("storage", update);
    return () => {
      window.removeEventListener(EVENT, update);
      window.removeEventListener("storage", update);
    };
  }, []);
  return items;
}
