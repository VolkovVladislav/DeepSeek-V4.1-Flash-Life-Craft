/**
 * Оптимизация иллюстраций и hero.
 *
 * Исходники кладутся в `illustrations-src/` (в git не попадают), результат — в
 * `public/illustrations/` и `src/assets/`. Для каждой иллюстрации создаются четыре файла:
 * 960×640 WebP/AVIF и 640×427 WebP/AVIF.
 *
 * Запуск: bun scripts/optimize-images.ts
 */
import sharp from "sharp";
import { mkdir, readdir, writeFile } from "node:fs/promises";
import { existsSync } from "node:fs";
import path from "node:path";

const SRC = "illustrations-src";
const OUT = "public/illustrations";
const HERO_SRC = path.join(SRC, "hero.jpg");

const ILLUSTRATION = { width: 960, height: 640 } as const;
const ILLUSTRATION_SMALL = { width: 640, height: 427 } as const;

async function optimizeIllustrations() {
  const files = (await readdir(SRC)).filter(
    (name) => name.endsWith(".webp") && !name.includes("-640"),
  );
  let webpTotal = 0;
  let avifTotal = 0;

  for (const name of files) {
    const input = path.join(SRC, name);
    const base = name.replace(/\.webp$/, "");
    const source = sharp(input).rotate();

    const [webp960, webp640, avif960, avif640] = await Promise.all([
      source
        .clone()
        .resize(ILLUSTRATION.width, ILLUSTRATION.height, { fit: "cover", position: "centre" })
        .webp({ quality: 60, effort: 5 })
        .toBuffer(),
      source
        .clone()
        .resize(ILLUSTRATION_SMALL.width, ILLUSTRATION_SMALL.height, {
          fit: "cover",
          position: "centre",
        })
        .webp({ quality: 60, effort: 5 })
        .toBuffer(),
      source
        .clone()
        .resize(ILLUSTRATION.width, ILLUSTRATION.height, { fit: "cover", position: "centre" })
        .avif({ quality: 50, effort: 4 })
        .toBuffer(),
      source
        .clone()
        .resize(ILLUSTRATION_SMALL.width, ILLUSTRATION_SMALL.height, {
          fit: "cover",
          position: "centre",
        })
        .avif({ quality: 50, effort: 4 })
        .toBuffer(),
    ]);

    await Promise.all([
      writeFile(path.join(OUT, `${base}.webp`), webp960),
      writeFile(path.join(OUT, `${base}-640.webp`), webp640),
      writeFile(path.join(OUT, `${base}.avif`), avif960),
      writeFile(path.join(OUT, `${base}-640.avif`), avif640),
    ]);

    webpTotal += webp960.length;
    avifTotal += avif960.length;
    process.stdout.write(".");
  }

  console.log(
    `\nИллюстрации: ${files.length}; WebP 960 — ${(webpTotal / 1048576).toFixed(1)} МБ ` +
      `(в среднем ${Math.round(webpTotal / files.length / 1024)} КБ); ` +
      `AVIF 960 — ${(avifTotal / 1048576).toFixed(1)} МБ ` +
      `(в среднем ${Math.round(avifTotal / files.length / 1024)} КБ).`,
  );
}

async function optimizeHero() {
  if (!existsSync(HERO_SRC)) {
    console.warn("hero.jpg не найден — пропускаю hero.");
    return;
  }
  const out = "src/assets";
  await mkdir(out, { recursive: true });
  const source = sharp(HERO_SRC);
  const sizes = [
    [448, 672],
    [896, 1344],
  ] as const;

  for (const [width, height] of sizes) {
    const [webp, avif] = await Promise.all([
      source.clone().resize(width, height, { fit: "cover" }).webp({ quality: 72 }).toBuffer(),
      source.clone().resize(width, height, { fit: "cover" }).avif({ quality: 50 }).toBuffer(),
    ]);
    await writeFile(path.join(out, `hero-${width}.webp`), webp);
    await writeFile(path.join(out, `hero-${width}.avif`), avif);
    console.log(
      `hero-${width}: WebP ${Math.round(webp.length / 1024)} КБ, AVIF ${Math.round(avif.length / 1024)} КБ`,
    );
  }
}

await mkdir(OUT, { recursive: true });
await optimizeIllustrations();
await optimizeHero();
