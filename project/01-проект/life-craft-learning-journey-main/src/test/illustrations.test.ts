import { existsSync, readFileSync, readdirSync } from "node:fs";
import { resolve } from "node:path";
import { describe, expect, it } from "vitest";

type Illustration = {
  course: string;
  status: "generated" | "pending";
  file?: string;
  original?: string;
};

const registry = JSON.parse(
  readFileSync(resolve("src/data/illustration-status.json"), "utf8"),
) as Illustration[];

const courseBodies = (slug: string) =>
  readdirSync(resolve(`public/content/courses/${slug}/chapters`))
    .filter((name) => name.endsWith(".json"))
    .map((name) => readFileSync(resolve(`public/content/courses/${slug}/chapters/${name}`), "utf8"))
    .join("\n");

const courseSlugs = () =>
  readdirSync(resolve("public/content/courses"))
    .filter((name) => existsSync(resolve(`public/content/courses/${name}/course.json`)))
    .sort();

describe("новые иллюстрации курсов", () => {
  it("учитывает исходные замены и новые иллюстрации без повторов", () => {
    expect(registry.length).toBeGreaterThanOrEqual(23);
    expect(new Set(registry.map((item) => item.file ?? item.original)).size).toBe(registry.length);
  });

  it("для каждого рисунка есть WebP, AVIF, 640-варианты и ссылка из главы", () => {
    const generated = registry.filter((item) => item.status === "generated");
    expect(generated).toHaveLength(registry.length);
    for (const item of generated) {
      expect(item.file).toMatch(/^\/illustrations\/[a-z0-9-]+\.webp$/);
      const file = resolve("public", item.file!.slice(1));
      for (const variant of [
        file,
        file.replace(/\.webp$/, ".avif"),
        file.replace(/\.webp$/, "-640.webp"),
        file.replace(/\.webp$/, "-640.avif"),
      ]) {
        expect(existsSync(variant), variant).toBe(true);
      }
      const bytes = readFileSync(file);
      expect(bytes.subarray(0, 4).toString()).toBe("RIFF");
      expect(bytes.subarray(8, 12).toString()).toBe("WEBP");
      expect(courseBodies(item.course)).toContain(item.file);
    }
  });

  it("в главах не осталось ссылок на старые ресурсы Lovable", () => {
    for (const slug of courseSlugs()) {
      const source = courseBodies(slug);
      expect(source, slug).not.toContain("/__l5e/assets-v1/");
      const links = [...source.matchAll(/!\[[^\]]*\]\((\/illustrations\/[^)]+)\)/g)];
      for (const [, url] of links) {
        expect(
          registry.some((item) => item.file === url),
          `${slug}: ${url}`,
        ).toBe(true);
      }
    }
  });

  it("план иллюстрирования охватывает все полные курсы и соблюдает границы", () => {
    const plan = JSON.parse(readFileSync(resolve("src/data/illustration-plan.json"), "utf8")) as {
      minimum: number;
      maximum: number;
      targets: Record<string, number>;
    };
    const slugs = courseSlugs();
    // Строгая проверка: у каждого курса с текстом есть план иллюстрирования,
    // и число нарисованных иллюстраций попадает в границы minimum..maximum.
    expect(Object.keys(plan.targets).sort()).toEqual(slugs);
    for (const slug of slugs) {
      const target = plan.targets[slug];
      expect(target, `нет плана иллюстрирования для ${slug}`).toBeGreaterThanOrEqual(plan.minimum);
      expect(target, slug).toBeLessThanOrEqual(plan.maximum);
      const actual = registry.filter((item) => item.course === slug).length;
      expect(
        actual,
        `${slug}: нарисовано ${actual}, нужно ≥ ${plan.minimum}`,
      ).toBeGreaterThanOrEqual(plan.minimum);
      expect(actual, slug).toBeLessThanOrEqual(plan.maximum);
    }
    for (const item of registry) expect(slugs).toContain(item.course);
  });

  it("пилот «Читать людей» больше не ссылается на ресурсы среды Lovable", () => {
    expect(courseBodies("read-people")).not.toContain("/__l5e/assets-v1/");
    expect(
      registry.filter((item) => item.course === "read-people" && item.status === "generated"),
    ).toHaveLength(5);
  });
});
