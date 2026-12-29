# Secure Contact Forms, Support Workflows & File Uploads (`COM-01..18` & `FILE-01..14`)

> Standardizes accessible, spam-resistant, server-validated communication flows and untrusted upload quarantine across static sites (`GitHub Pages`), edge workers (`Cloudflare Workers`, `Netlify`), and full-stack APIs.

## 1. Contact & Support Flows (`COM-01..18`)

| Host Environment | Safe Recommended Architecture | Key Guardrails |
|---|---|---|
| Pure Static (`GitHub Pages`) | Direct `mailto:` / GitHub Issues template OR audited external form backend (`Formspree` / `Web3Forms` / `osTicket`/`Chatwoot` URL) | Explicitly disclose third-party form SaaS quotas and privacy; never embed SMTP credentials or private tokens in HTML/JS. |
| Serverless / Edge (`Cloudflare Workers`, `Vercel`, `Netlify`) | Edge `POST /api/contact` with schema validation + Turnstile/hCaptcha verification + transactional mail API | Server-side rate limit (`RATE-01..08`), honeypot + timestamp check, structured receipt ID without leaking internal stack traces. |
| Full-Stack App / Support Portal | Authenticated / guest ticket creation persisted in DB + background queue worker (`JOB-01..08`) -> [`Mailpit`](https://github.com/axllent/mailpit) (`cee9e912`) local testing | Accessible inline validation (`aria-invalid`, `aria-describedby`), confirmation receipt (`reference_id`), RTL/LTR form layout, strict XSS encoding before admin display. |

- **No Silent Mock Transmission (`DEMO_UNVERIFIED_PROVIDER`):** Any client-side offline demo form must explicitly display that submissions run locally in demo/simulation mode and are not delivered to live email/CRM servers.

## 2. Untrusted File Upload Quarantine (`FILE-01..14`)

All user-uploaded documents, images, KML/KMZ, Shapefile ZIPs, and GeoJSON layers pass these gates cleanly:
1. **Presigned Private Storage:** Upload directly to isolated quarantine/staging object bucket (`private` ACL, zero public listing/execution, zero predictable object keys).
2. **Filename & Extension Hygiene:** Strip directory paths/control chars, normalize extension to lowercase, allowlist strict extensions, and **reject double extensions** (`parcel.geojson.exe`, `doc.pdf.js`) via `scripts/security_guardian.py` (`inspect_upload_candidate`).
3. **Magic-Byte & Size Caps:** Enforce strict content-length ceilings AND verify leading binary signatures (`%PDF-`, PNG, `PK\x03\x04` ZIP/KMZ, `SQLite format 3` GeoPackage, JSON/XML structure) — never trust client `Content-Type` headers alone.
4. **Archive & SVG/Image Sanitization:** Screen archives with `inspect_archive()` (member cap, ratio cap, traversal/symlink block); strip EXIF GPS metadata from user support photos unless location is explicitly consented; reject `<script>` / `on*` / external entity expansion in SVG/KML/XML.
5. **Malware Scanning Honesty:** Run [`ClamAV`](https://github.com/Cisco-Talos/clamav) (`cad7b18a`) when installed on worker hosts; record **`NOT_RUN`** whenever `clamscan` / AV service is absent locally rather than pretending malware scanning succeeded.
