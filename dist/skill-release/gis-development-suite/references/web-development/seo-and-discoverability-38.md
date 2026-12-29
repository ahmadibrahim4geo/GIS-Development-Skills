# SEO & Discoverability Checklist (`SEO-01..SEO-38`)

> Complete pre-launch technical, semantic, multilingual, structured-data, and Core Web Vitals SEO checklist for `web-design-development` and public repository/site pages.

1. **Crawl & Index Foundations (`SEO-01..10`):**
   - `SEO-01`: Valid HTTP 200 status and zero unintended `noindex` on public pages.
   - `SEO-02`: Single authoritative `<link rel="canonical" href="...">` matching live URL + subpath safely.
   - `SEO-03`: Valid `robots.txt` without accidentally blocking CSS/JS needed for rendering.
   - `SEO-04`: Valid XML `sitemap.xml` synchronized cleanly with `lastmod` & canonical paths (no staging/draft/404 URLs).
   - `SEO-05`: Clean semantic URL slugs (lowercase kebab-case, zero session query bloat).
   - `SEO-06`: Proper HTTP 301/308 redirects for moved pages (zero redirect chains).
   - `SEO-07`: Custom accessible `404` page with working navigation back home.
   - `SEO-08`: Clean trailing-slash consistency across internal links and canonical tags.
   - `SEO-09`: Server-rendered or static semantic HTML for critical hero copy and metadata (never empty client-only shell for SEO pages).
   - `SEO-10`: Subpath-relative safe links (`./assets/...` or `explorer.html`) supporting project subpath hosting (e.g. GitHub Pages `/repo/`).
2. **On-Page Semantics & Multilingual (`SEO-11..20`):**
   - `SEO-11`: Unique descriptive `<title>` (50–60 chars target) per route.
   - `SEO-12`: Unique compelling `<meta name="description">` (120–160 chars target).
   - `SEO-13`: Exactly one visible `<h1>` per page matching primary user intent.
   - `SEO-14`: Hierarchical `h1 -> h2 -> h3` outline with no skipped levels for visual styling.
   - `SEO-15`: Meaningful `alt` text on informative images; `alt=""` / `aria-hidden="true"` on purely decorative SVGs.
   - `SEO-16`: Accurate `<html lang>` + `<html dir="rtl|ltr">` synchronized with active locale.
   - `SEO-17`: `hreflang` alternates (`en`, `ar`, `x-default`) when distinct localized URLs exist cleanly on host.
   - `SEO-18`: Descriptive anchor link text (avoid bare `"click here"` / `"read more"` links).
   - `SEO-19`: Clean semantic `<main>`, `<header>`, `<nav>`, `<article>`, `<section>`, `<footer>`.
   - `SEO-20`: Zero doorway/keyword-stuffed hidden DOM blocks.
3. **Structured Data & Social Cards (`SEO-21..28`):**
   - `SEO-21`: Valid Schema.org `JSON-LD` (`Organization`, `WebSite`, `SoftwareSourceCode`, `Article`, `FAQPage`, `Product`/`Offer`) reflecting only visible truthful content.
   - `SEO-22`: Complete Open Graph tags (`og:title`, `og:description`, `og:type`, `og:url`, `og:image`, `og:locale`).
   - `SEO-23`: Twitter/X card metadata (`twitter:card="summary_large_image"`, title, description, image).
   - `SEO-24`: Brand favicon (`assets/brand/icon.svg` / PNG fallbacks) and `theme-color` meta tag.
   - `SEO-25`: Verified author/publisher attribution matching visible site page footer (`#author`).
   - `SEO-26`: Explicit license/pricing/availability claims in `JSON-LD` matching UI disclosures (`MIT` / synthetic price never misrepresented as live offer).
   - `SEO-27`: Clean breadcrumbs (`BreadcrumbList` JSON-LD) on deep docs/explorer routes.
   - `SEO-28`: Structured validation tested via offline parser (`json.loads` over `<script type="application/ld+json">`); Rich Results live Google test noted `NOT_RUN` unless executed.
4. **Performance, Security & Analytics (`SEO-29..38`):**
   - `SEO-29`: Target Core Web Vitals (`LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1`).
   - `SEO-30`: Explicit `width` / `height` attributes on images/banners preventing CLS layout shift.
   - `SEO-31`: `fetchpriority="high"` on LCP hero asset; `loading="lazy"` on below-the-fold images.
   - `SEO-32`: Responsive typography and mobile viewport tag (`width=device-width, initial-scale=1.0`).
   - `SEO-33`: HTTPS everywhere with valid HSTS/security headers (`SEC-W04`).
   - `SEO-34`: External `target="_blank"` links enforce `rel="noopener noreferrer"`.
   - `SEO-35`: Privacy-safe analytics consent/minimization (no PII in page query parameters).
   - `SEO-36`: Preconnect/font `display=swap` avoiding render-blocking blank text.
   - `SEO-37`: Compressed modern raster/vector formats (`SVG`, `WebP`, `AVIF` with fallbacks).
   - `SEO-38`: Internal dead-link audit clean (`validate_skill_pack.py` / `lychee` when installed).
