import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

const IMAGE_SIZES = "(min-width: 768px) 720px, calc(100vw - 48px)";

export function Prose({ md }: { md: string }) {
  return (
    <div className="prose-lc">
      <ReactMarkdown
        remarkPlugins={[remarkGfm]}
        components={{
          img: ({ src, alt }) => {
            const raw = typeof src === "string" ? src : undefined;
            const local =
              typeof raw === "string" && raw.startsWith("/illustrations/") && raw.endsWith(".webp");
            const base = local && raw ? raw.replace(/\.webp$/, "") : "";
            return (
              <span className="block">
                {local && raw ? (
                  <picture>
                    <source
                      type="image/avif"
                      srcSet={`${base}.avif 960w, ${base}-640.avif 640w`}
                      sizes={IMAGE_SIZES}
                    />
                    <img
                      src={raw}
                      srcSet={`${raw} 960w, ${base}-640.webp 640w`}
                      sizes={IMAGE_SIZES}
                      alt=""
                      width={960}
                      height={640}
                      loading="lazy"
                      decoding="async"
                    />
                  </picture>
                ) : (
                  <img src={raw} alt="" width={960} height={640} loading="lazy" decoding="async" />
                )}
                {alt && (
                  <span className="mt-3 block text-center text-sm italic text-muted-foreground">
                    {alt}
                  </span>
                )}
              </span>
            );
          },
        }}
      >
        {md}
      </ReactMarkdown>
    </div>
  );
}
