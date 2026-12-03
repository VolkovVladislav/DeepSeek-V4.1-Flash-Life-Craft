/**
 * Проверка клиентской навигации: каталог → курс → глава.
 * Убеждается, что JSON-контент грузится в браузере, а не только при SSR.
 *
 * Запуск: bun scripts/smoke-client.ts (нужен запущенный preview на :3000)
 */
import { chromium } from "playwright-core";

const base = process.env.BASE_URL ?? "http://127.0.0.1:3000";
const executablePath =
  process.env.CHROME_PATH ?? "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";

const browser = await chromium.launch({ executablePath, headless: true });
const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
const errors: string[] = [];
page.on("pageerror", (error) => errors.push(String(error)));
page.on("console", (message) => {
  if (message.type() === "error") errors.push(message.text());
});
page.on("requestfailed", (request) =>
  errors.push(`request failed: ${request.url()} ${request.failure()?.errorText ?? ""}`),
);

await page.goto(`${base}/catalog`, { waitUntil: "networkidle" });
await page.locator('a[href="/courses/read-people"]').first().click();
await page.waitForURL("**/courses/read-people");
await page.getByRole("heading", { level: 1, name: "Читать людей" }).waitFor();
const courseTitle = await page.locator("h1").first().innerText();

await page.locator('a[href="/courses/read-people/intro"]').first().click();
await page.waitForURL("**/courses/read-people/intro");
await page.getByRole("heading", { level: 1, name: "Введение" }).waitFor();
await page.waitForSelector("article");
const chapterTitle = await page.locator("h1").first().innerText();
const articleLength = (await page.locator("article").innerText()).length;

await page.getByRole("button", { name: "Отметить главу прочитанной" }).click();
await page.getByRole("button", { name: "Глава прочитана" }).waitFor();

await page.goto(`${base}/my`, { waitUntil: "networkidle" });
await page.getByText("Читать людей").first().waitFor();
const myText = await page.locator("main").innerText();

const downloadPromise = page.waitForEvent("download");
await page.getByRole("button", { name: /Скачать мои данные/ }).click();
const download = await downloadPromise;
const exportName = download.suggestedFilename();

await page.goto(`${base}/courses/read-people`, { waitUntil: "networkidle" });
await page.getByText("Продолжить чтение").first().waitFor();

await page.goto(`${base}/login`, { waitUntil: "networkidle" });
const loginText = await page.locator("main").innerText();

console.log(
  JSON.stringify(
    {
      courseTitle,
      chapterTitle,
      articleLength,
      myHasProgress: myText.includes("1 из 18"),
      exportName,
      loginFallback: loginText.includes("Аккаунты ещё не подключены"),
      errors,
    },
    null,
    2,
  ),
);
await browser.close();

const ok =
  courseTitle &&
  chapterTitle &&
  articleLength > 200 &&
  myText.includes("1 из 18") &&
  exportName.startsWith("life-craft-progress-") &&
  loginText.includes("Аккаунты ещё не подключены") &&
  errors.length === 0;
if (!ok) process.exit(1);
