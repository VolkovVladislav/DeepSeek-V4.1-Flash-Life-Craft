// SEO-хелперы: canonical, robots, Open Graph, JSON-LD.
// VITE_SITE_URL задаёт канонический домен; VITE_PUBLIC_INDEXING=true открывает сайт для индексации.
// До запуска индексация закрыта целиком — это защищает превью и промежуточные сборки.

export const SITE_URL = (import.meta.env["VITE_SITE_URL"] ?? "https://lifecraft.school").replace(
  /\/+$/,
  "",
);

export const PUBLIC_INDEXING = import.meta.env["VITE_PUBLIC_INDEXING"] === "true";

export const OG_IMAGE = "/og/og-default.png";

export const absoluteUrl = (path: string) =>
  `${SITE_URL}${path.startsWith("/") ? path : `/${path}`}`;

export const canonicalLink = (path: string) => ({ rel: "canonical", href: absoluteUrl(path) });

export const robotsContent = (indexable: boolean) => {
  if (!PUBLIC_INDEXING) return "noindex,nofollow";
  return indexable ? "index,follow" : "noindex,follow";
};

type PageHeadOptions = {
  title: string;
  description: string;
  path: string;
  indexable?: boolean;
  type?: "website" | "article";
  image?: string;
  jsonLd?: Record<string, unknown> | Record<string, unknown>[];
  extraLinks?: Array<Record<string, string>>;
};

export function pageHead({
  title,
  description,
  path,
  indexable = true,
  type = "website",
  image = OG_IMAGE,
  jsonLd,
  extraLinks = [],
}: PageHeadOptions) {
  const imageUrl = absoluteUrl(image);
  const url = absoluteUrl(path);
  const head: {
    meta: Array<Record<string, string>>;
    links: Array<Record<string, string>>;
    scripts?: Array<Record<string, unknown>>;
  } = {
    meta: [
      { title },
      { name: "description", content: description },
      { name: "robots", content: robotsContent(indexable) },
      { property: "og:title", content: title },
      { property: "og:description", content: description },
      { property: "og:type", content: type },
      { property: "og:url", content: url },
      { property: "og:image", content: imageUrl },
      { property: "og:image:width", content: "1200" },
      { property: "og:image:height", content: "630" },
      { property: "og:image:alt", content: "LIFE CRAFT — необычные знания для жизни" },
      { property: "og:locale", content: "ru_RU" },
      { property: "og:site_name", content: "LIFE CRAFT" },
      { name: "twitter:card", content: "summary_large_image" },
      { name: "twitter:title", content: title },
      { name: "twitter:description", content: description },
      { name: "twitter:image", content: imageUrl },
    ],
    links: [canonicalLink(path), ...extraLinks],
  };
  if (jsonLd) {
    head.scripts = [
      {
        type: "application/ld+json",
        children: JSON.stringify(jsonLd),
      },
    ];
  }
  return head;
}

/** Первые ~150 символов главы без markdown-разметки — для meta description. */
export function excerpt(markdown: string, max = 150): string {
  const plain = markdown
    .replace(/!\[[^\]]*\]\([^)]*\)/g, " ")
    .replace(/\[([^\]]+)\]\([^)]*\)/g, "$1")
    .replace(/[`*_>#~]/g, " ")
    .replace(/\s+/g, " ")
    .trim();
  if (plain.length <= max) return plain;
  return `${plain.slice(0, max).replace(/\s+\S*$/, "")}…`;
}

export const organizationJsonLd = {
  "@context": "https://schema.org",
  "@type": "Organization",
  name: "LIFE CRAFT",
  url: SITE_URL,
  logo: absoluteUrl(OG_IMAGE),
  description: "Авторские онлайн-курсы о необычных знаниях и практических навыках.",
};

export function courseJsonLd(course: { title: string; subtitle: string; path: string }) {
  return {
    "@context": "https://schema.org",
    "@type": "Course",
    name: course.title,
    description: course.subtitle,
    url: absoluteUrl(course.path),
    inLanguage: "ru",
    provider: {
      "@type": "Organization",
      name: "LIFE CRAFT",
      url: SITE_URL,
    },
    isAccessibleForFree: true,
  };
}

export function chapterJsonLd(chapter: {
  title: string;
  description: string;
  courseTitle: string;
  coursePath: string;
  path: string;
}) {
  return {
    "@context": "https://schema.org",
    "@type": "Article",
    headline: chapter.title,
    description: chapter.description,
    url: absoluteUrl(chapter.path),
    inLanguage: "ru",
    author: { "@type": "Organization", name: "LIFE CRAFT", url: SITE_URL },
    publisher: { "@type": "Organization", name: "LIFE CRAFT", url: SITE_URL },
    isPartOf: {
      "@type": "Course",
      name: chapter.courseTitle,
      url: absoluteUrl(chapter.coursePath),
    },
  };
}

export function breadcrumbJsonLd(items: Array<{ name: string; path: string }>) {
  return {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: items.map((item, index) => ({
      "@type": "ListItem",
      position: index + 1,
      name: item.name,
      item: absoluteUrl(item.path),
    })),
  };
}
