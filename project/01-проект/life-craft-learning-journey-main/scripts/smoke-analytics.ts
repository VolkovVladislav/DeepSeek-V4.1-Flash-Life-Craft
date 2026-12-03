/**
 * Проверка согласия и событий аналитики. Требует сборку с VITE_ANALYTICS_PROVIDER=console.
 * Запуск: VITE_ANALYTICS_PROVIDER=console bun run build:node && bun scripts/preview-server.ts &
 *         bun scripts/smoke-analytics.ts
 */
import { chromium } from "playwright-core";

const base = process.env.BASE_URL ?? "http://127.0.0.1:3000";
const executablePath =
  process.env.CHROME_PATH ?? "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const browser = await chromium.launch({ executablePath, headless: true });

const readEvents = async (page: import("playwright-core").Page) =>
  JSON.parse(
    (await page.evaluate(() => localStorage.getItem("lifecraft.analytics.debug.v1"))) ?? "[]",
  ) as Array<{ event: string }>;

const page = await browser.newPage();
await page.goto(`${base}/`);
await page.getByRole("button", { name: "Разрешить аналитику" }).click();
await page.goto(`${base}/catalog`);
await page.locator('a[href="/courses/read-people"]').first().click();
await page.getByRole("heading", { level: 1, name: "Читать людей" }).waitFor();
await page.locator('a[href="/courses/read-people/intro"]').first().click();
await page.getByRole("heading", { level: 1, name: "Введение" }).waitFor();
await page.getByRole("button", { name: "Отметить главу прочитанной" }).click();
await page.getByRole("button", { name: "Глава прочитана" }).waitFor();
const events = await readEvents(page);
const names = [...new Set(events.map((event) => event.event))];

const denied = await browser.newPage();
await denied.goto(`${base}/`);
await denied.getByRole("button", { name: "Только необходимое" }).click();
await denied.goto(`${base}/catalog`);
const deniedEvents = await readEvents(denied);

console.log(JSON.stringify({ names, deniedEvents: deniedEvents.length }, null, 2));
await browser.close();

const ok =
  names.includes("page_view") &&
  names.includes("course_view") &&
  names.includes("chapter_start") &&
  names.includes("chapter_complete") &&
  deniedEvents.length === 0;
if (!ok) process.exit(1);
