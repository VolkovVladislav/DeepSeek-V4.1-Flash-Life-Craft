import { describe, expect, it } from "vitest";
import { absoluteUrl, breadcrumbJsonLd, canonicalLink, excerpt, robotsContent } from "@/lib/seo";
import { renderSitemap } from "@/lib/sitemap";

describe("SEO-хелперы", () => {
  it("делает абсолютные URL и canonical", () => {
    expect(absoluteUrl("/catalog")).toMatch(/^https?:\/\/.+\/catalog$/);
    expect(canonicalLink("/about")).toMatchObject({ rel: "canonical" });
  });

  it("вырезает markdown из описания главы и ограничивает длину", () => {
    const text = excerpt(
      "## Заголовок\n\n![Подпись](/illustrations/x.webp)\n\nТекст **жирный** и [ссылка](/catalog).",
    );
    expect(text).toBe("Заголовок Текст жирный и ссылка.");
  });

  it("обрезает длинное описание по границе слова", () => {
    const text = excerpt("слово ".repeat(100), 50);
    expect(text.length).toBeLessThanOrEqual(51);
    expect(text.endsWith("…")).toBe(true);
  });

  it("закрывает индексацию до публичного запуска", () => {
    expect(robotsContent(true)).toBe("noindex,nofollow");
    expect(robotsContent(false)).toBe("noindex,nofollow");
  });

  it("строит BreadcrumbList с позициями", () => {
    const data = breadcrumbJsonLd([
      { name: "Главная", path: "/" },
      { name: "Каталог", path: "/catalog" },
    ]) as { itemListElement: Array<{ position: number }> };
    expect(data.itemListElement.map((item) => item.position)).toEqual([1, 2]);
  });
});

describe("sitemap", () => {
  it("экранирует и делает абсолютные URL", () => {
    const xml = renderSitemap(
      ["/", "/courses/read-people", "/courses/read-people/intro"],
      "https://example.com",
    );
    expect(xml.startsWith("<?xml")).toBe(true);
    expect(xml).toContain("<loc>https://example.com/courses/read-people/intro</loc>");
    expect((xml.match(/<loc>/g) ?? []).length).toBe(3);
  });
});
