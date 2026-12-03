import { describe, expect, it } from "vitest";
import { chaptersLabel, courses, hasFullText } from "@/data/catalog";
import { fullStats } from "@/data/full/stats";

describe("подача курсов в каталоге", () => {
  it.each([
    [1, "1 глава"],
    [2, "2 главы"],
    [4, "4 главы"],
    [5, "5 глав"],
    [11, "11 глав"],
    [12, "12 глав"],
    [14, "14 глав"],
    [18, "18 глав"],
    [21, "21 глава"],
    [23, "23 главы"],
    [25, "25 глав"],
    [111, "111 глав"],
  ])("склоняет число глав: %s", (count, expected) => {
    expect(chaptersLabel(count)).toBe(expected);
  });

  it("показывает доступный текст только для курсов из реестра полных текстов", () => {
    const available = courses.filter((c) => hasFullText(c.slug));
    expect(available.map((c) => c.slug).sort()).toEqual(Object.keys(fullStats).sort());
    expect(hasFullText("read-people")).toBe(true);
    expect(hasFullText("online-reading")).toBe(true);
    expect(hasFullText("poker-face")).toBe(true);
    // любой курс, у которого нет текста в реестре, не должен обещать материал
    const withoutText = courses.find((c) => !hasFullText(c.slug));
    if (withoutText) expect(hasFullText(withoutText.slug)).toBe(false);
    expect(hasFullText("unknown-course")).toBe(false);
    expect(hasFullText("toString")).toBe(false);
  });
});
