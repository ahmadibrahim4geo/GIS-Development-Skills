# Web Engineering, Rendering Models & Free-First Hosting Architecture (`WEB-P01..15`)

> Owner reference for `skills/web-design-development/SKILL.md`. Separates non-GIS general web applications cleanly from `geospatial-web-mapping` while enforcing UDIES + Impeccable #1 design workflow.

## 1. Architecture & Rendering Model Selection

| Use Case | Recommended Delivery Model | Why |
|---|---|---|
| Documentation, portfolio, showcase, landing page | **Static HTML / SSG** (Astro / Eleventy / Vanilla HTML + Tailwind/CSS) | Zero server attack surface, instant CDN TTFB, GitHub Pages / Cloudflare Pages ready |
| Marketing + interactive pricing/forms/catalog | **Hybrid SSR / Edge Functions** (Astro/Next/Nuxt + static CDN assets) | Server-enforced secret APIs & validation without exposing keys client-side |
| Complex authenticated workspace / SaaS dashboard | **SPA / Full-Stack App** with strict API gateway, CSRF/CORS, RLS | Stateful workflows, role-based access, background workers |
| Offline field or installable web utility | **PWA (Service Worker + Manifest)** | Cached shell + explicit offline indicator (still distinct from native iOS/Android) |

## 2. Hosting Comparison & Limits Disclosure (`WEB-P08..12`)

- **Static / Free-Tier Platforms (verify current quotas/commercial terms per project):** GitHub Pages (public/open-source static; no server secrets or runtime SSR), Cloudflare Pages/Workers (edge functions, Turnstile, R2 presigned flows), Netlify, Vercel (note commercial/Hobby tier distinctions before client handoff).
- **Self-Hosted / Containerized:** Caddy/Nginx reverse proxy + Node/FastAPI/Go service behind strict TLS, headers (`SEC-W04`), and managed backups.

## 3. Core Engineering Standards

- **Frontend State & Bundle Discipline:** Escape user HTML cleanly (`SEC-W02`), avoid shipping server secrets in `VITE_*`/`NEXT_PUBLIC_*`, lazy-load heavy 3D (`Three.js`/`Rive`) modules strictly inside dynamic imports behind `IntersectionObserver`, and provide clean loading/empty/error states.
- **Form, Upload & Commerce Wiring:** Connect contact forms via [secure-contact-and-uploads.md](../security/secure-contact-and-uploads.md) and checkout/payments via [secure-payments.md](../security/secure-payments.md).
- **Verification Discipline:** Verify HTML syntax, `node --check` on ESM scripts, responsive DOM/keyboard focus, and Core Web Vitals targets; label Playwright/Lighthouse `NOT_RUN` when Chromium/Lighthouse binaries are absent locally.
