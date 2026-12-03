import { readFileSync } from "node:fs";
import { describe, expect, it } from "vitest";

const sql = readFileSync("db/migrations/0001_progress.sql", "utf8");
const tables = ["profiles", "enrollments", "chapter_progress"];

describe("миграция прогресса и RLS", () => {
  it("включает RLS и force RLS для всех таблиц", () => {
    for (const table of tables) {
      expect(sql, table).toMatch(
        new RegExp(`alter table public\\.${table} enable row level security`, "i"),
      );
      expect(sql, table).toMatch(
        new RegExp(`alter table public\\.${table} force row level security`, "i"),
      );
    }
  });

  it("каждая таблица имеет политики с проверкой владельца и with check", () => {
    for (const table of tables) {
      const policies = sql.match(new RegExp(`create policy "[^"]+" on public\\.${table}`, "gi"));
      expect(policies?.length ?? 0, table).toBeGreaterThanOrEqual(2);
    }
    expect(
      (sql.match(/with check \(auth\.uid\(\) = user_id\)/gi) ?? []).length,
    ).toBeGreaterThanOrEqual(2);
    expect(sql).toMatch(/with check \(auth\.uid\(\) = id\)/i);
  });

  it("функции не принимают user_id и определяют пользователя через auth.uid()", () => {
    const signatures = [
      "touch_course(p_course_slug text, p_chapter_slug text)",
      "complete_chapter(p_course_slug text, p_chapter_slug text)",
      "get_my_progress()",
      "merge_chapters(p_entries jsonb)",
      "export_my_data()",
      "delete_my_progress()",
    ];
    for (const signature of signatures) {
      expect(sql).toContain(signature);
    }
    expect(sql).not.toMatch(/p_user_id/i);
    expect((sql.match(/auth\.uid\(\)/g) ?? []).length).toBeGreaterThan(8);
  });

  it("анонимный ключ не имеет доступа, authenticated получает только нужные права", () => {
    expect(sql).toMatch(
      /revoke all on public\.profiles, public\.enrollments, public\.chapter_progress from anon/i,
    );
    expect(sql).toMatch(/grant select, insert, update, delete on public\.profiles/i);
    expect(sql).toMatch(/revoke all on function public\.get_my_progress\(\) from anon/i);
    expect(sql).toMatch(/grant execute on function public\.complete_chapter/i);
  });

  it("экспорт данных и удаление прогресса предусмотрены", () => {
    expect(sql).toContain("create or replace function public.export_my_data()");
    expect(sql).toContain("create or replace function public.delete_my_progress()");
    expect(sql).toMatch(/'exported_at', now\(\)/i);
  });
});
