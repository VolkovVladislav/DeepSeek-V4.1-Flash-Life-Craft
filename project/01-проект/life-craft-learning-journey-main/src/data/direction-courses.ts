import type { Course } from "./catalog-meta";
import { directionCards } from "./directions";

const durations = ["2 недели", "3 недели", "4 недели", "5 недель", "6 недель"];
const levels = ["С нуля", "Базовый", "Продвинутый"];

// Курсы направлений: метаданные (цена, длительность, рейтинг) генерируются детерминированно.
export function packCourses(existing: Set<string>): Course[] {
  const out: Course[] = [];
  for (const [category, list] of Object.entries(directionCards)) {
    list.forEach(([slug, title, subtitle], i) => {
      if (existing.has(slug)) return;
      out.push({
        slug,
        title,
        subtitle,
        category,
        duration: durations[i % 5] ?? "4 недели",
        lessons: 15,
        price: 3900 + ((i * 500) % 4500),
        level: levels[i % 3] ?? "С нуля",
        rating: Math.round((4.6 + ((i * 3) % 5) / 10) * 10) / 10,
        students: 300 + ((i * 431) % 4500),
      });
    });
  }
  return out;
}
