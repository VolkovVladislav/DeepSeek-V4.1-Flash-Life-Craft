/**
 * Локальный предпросмотр прод-сборки со сжатием, как на edge-хостинге.
 * Нужен для честных замеров Lighthouse CI: node-сервер сам по себе не сжимает ответы.
 *
 * Запуск: bun scripts/preview-server.ts (после bun run build:node)
 */
import { spawn } from "node:child_process";
import { gzipSync } from "node:zlib";

const PORT = 3000;
const UPSTREAM = 3001;
const shouldCompress = (contentType: string) =>
  /^(text\/|application\/(javascript|json|xml|manifest)|image\/svg)/i.test(contentType);

const child = spawn("node", [".output/server/index.mjs"], {
  env: { ...process.env, PORT: String(UPSTREAM) },
  stdio: "inherit",
});

async function waitForUpstream() {
  for (let attempt = 0; attempt < 100; attempt++) {
    try {
      const response = await fetch(`http://127.0.0.1:${UPSTREAM}/`);
      if (response.ok) return;
    } catch {
      // сервер ещё поднимается
    }
    await new Promise((resolve) => setTimeout(resolve, 100));
  }
  throw new Error("node-сервер не поднялся на порту 3001");
}

await waitForUpstream();

Bun.serve({
  hostname: "127.0.0.1",
  port: PORT,
  async fetch(request) {
    const url = new URL(request.url);
    const target = `http://127.0.0.1:${UPSTREAM}${url.pathname}${url.search}`;
    const headers = new Headers(request.headers);
    headers.delete("host");

    const upstream = await fetch(target, {
      method: request.method,
      headers,
      body: request.method === "GET" || request.method === "HEAD" ? undefined : request.body,
      redirect: "manual",
    });

    const responseHeaders = new Headers(upstream.headers);
    // Edge-хостинг берёт эти правила из public/_headers; локальный прокси повторяет их.
    if (/^\/(assets|illustrations|og)\//.test(url.pathname)) {
      responseHeaders.set("cache-control", "public, max-age=31536000, immutable");
    } else if (url.pathname.startsWith("/content/")) {
      responseHeaders.set("cache-control", "public, max-age=300, stale-while-revalidate=86400");
    }
    const contentType = responseHeaders.get("content-type") ?? "";
    const acceptsGzip = (request.headers.get("accept-encoding") ?? "").includes("gzip");

    if (upstream.body && acceptsGzip && shouldCompress(contentType)) {
      const body = Buffer.from(await upstream.arrayBuffer());
      if (body.length > 1024) {
        const compressed = gzipSync(body, { level: 6 });
        responseHeaders.set("content-encoding", "gzip");
        responseHeaders.set("vary", "accept-encoding");
        responseHeaders.delete("content-length");
        return new Response(compressed, { status: upstream.status, headers: responseHeaders });
      }
      return new Response(body, { status: upstream.status, headers: responseHeaders });
    }

    return new Response(upstream.body, { status: upstream.status, headers: responseHeaders });
  },
});

console.log("Preview on http://127.0.0.1:3000/");

const shutdown = () => {
  child.kill();
  process.exit(0);
};
process.on("SIGTERM", shutdown);
process.on("SIGINT", shutdown);
