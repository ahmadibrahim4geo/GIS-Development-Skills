# Web & Application Security Controls (`SEC-W01..SEC-W28`)

> Authoritative canonical checklist mapped cleanly to [OWASP ASVS](https://github.com/OWASP/ASVS) and [OWASP CheatSheetSeries](https://github.com/OWASP/CheatSheetSeries) alongside `skills/gis-security-guardian/SKILL.md`. External scanners (`Semgrep`, `Bandit`, `Gitleaks`, `OSV-Scanner`, `zizmor`, `OWASP ZAP`) remain `NOT_RUN` unless verified natively.

| Control ID | Surface / Control | Enforced Rule & Verification |
|---|---|---|
| `SEC-W01` | Strict Input Schema Validation | Validate all API/form inputs server-side (allowlists, max lengths, types, finite numbers). |
| `SEC-W02` | Output Encoding & XSS Prevention | Default text-content DOM bindings (`textContent`); prohibit unsanitized `innerHTML` on user/external HTML/SVG; require tested sanitizer (`DOMPurify` + SVG `<script>`/`on*` stripping). |
| `SEC-W03` | Strict Content-Security-Policy (CSP) | Enforce explicit `default-src 'self'`; never weaken CSP `script-src` / `connect-src` in production or for live-mode editing injectors. |
| `SEC-W04` | Security Headers Baseline | Configure `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `X-Frame-Options` / `frame-ancestors`, and strict `Permissions-Policy`. |
| `SEC-W05` | Strict CORS Allowlists | Reject `Access-Control-Allow-Origin: *` combined with `Access-Control-Allow-Credentials: true`; validate origin against explicit allowlist. |
| `SEC-W06` | CSRF & Origin Checks | Pair `SameSite=Lax/Strict` cookies with anti-CSRF tokens or verified Origin/Referer checks on state-changing routes. |
| `SEC-W07` | Parameterized SQL & ORM Safety | Zero string-concatenated SQL (`ST_MakeValid`, RLS, identifier allowlists, read-only audit roles). |
| `SEC-W08` | SSRF Egress Filtering | Enforce outbound HTTPS allowlists; reject loopback (`127.0.0.0/8`, `::1`), RFC1918 private ranges, link-local (`169.254.0.0/16`), and cloud metadata IPs at networking + redirect layers. |
| `SEC-W09` | Webhook Signature & Timing Safety | Verify raw request body HMAC signatures with constant-time comparison (`hmac.compare_digest` / `crypto.timingSafeEqual`) + replay timestamp window. |
| `SEC-W10` | Subresource Integrity (SRI) & Pinning | Pin immutable hashes/versions on external scripts/styles; avoid unpinned `latest` CDN tags. |
| `SEC-W11` | Secure Cookie & Session Transport | Enforce `HttpOnly`, `Secure`, `SameSite`, server-side session revocation, and zero tokens in query URLs. |
| `SEC-W12` | No Open Redirects | Validate post-auth `next`/`returnTo` paths against same-origin relative path allowlists only. |
| `SEC-W13` | Rate Limiting & Brute-Force Guard | Apply `RATE-01..08` per-IP + per-account limits across auth, OTP, password reset, checkout, contact, and webhook routes. |
| `SEC-W14` | Authorization & IDOR Prevention | Enforce object-level ownership and database Row-Level Security (`DATA-01..07`) on every read/write/export endpoint. |
| `SEC-W15` | Untrusted File Upload Quarantine | Enforce `FILE-01..14`: presigned URLs, magic bytes, extension checks, ZIP/KMZ bomb bounds, EXIF strip, private object ACLs. |
| `SEC-W16` | Secret & Env Hygiene (`SEC-SECRET-01..12`) | Zero credentials in frontend JS bundles, Vite `VITE_*`/`NEXT_PUBLIC_*` public vars, `.git` history, logs, artifacts, or plugin ZIPs. |
| `SEC-W17` | Dependency Lockfiles & Integrity | Pin reproducible lockfiles (`package-lock.json`, `requirements.txt` hashes) and monitor `OSV-Scanner`/`dependabot`. |
| `SEC-W18` | Redacted Structured Error Handling | Return generic user error IDs + codes; never leak stack traces, DB schemas, SQL queries, or tokens in HTTP responses. |
| `SEC-W19` | GitHub Actions & CI Hardening | Pin actions to immutable full 40-char SHAs, minimal `permissions`, never pull untrusted fork PR secrets (`pull_request_target`). |
| `SEC-W20` | WebView2 / Electron Bridge Least-Privilege | Restrict host-to-WebView bridges to typed JSON schemas; disable arbitrary filesystem/shell invocation from loaded web contexts. |
| `SEC-W21` | Archive & XML XXE Defense | Parse XML/KML/SVG with entity expansion disabled (`defusedxml` or safe non-resolving parsers); inspect ZIP members before extraction. |
| `SEC-W22` | PII & Geolocation Minimization | Hash/pseudonymize logs, mask card/phone/national IDs, obtain explicit GPS consent, and separate scene coordinates from device location. |
| `SEC-W23` | Admin & Debug Surface Lockout | Disable debug banners, GraphiQL/Swagger introspection, source maps with internal URLs, and test seeds in production builds. |
| `SEC-W24` | TLS & Certificate Strictness | Never ship `verify=False`, `NODE_TLS_REJECT_UNAUTHORIZED=0`, `--insecure`, or `CERT_NONE`. |
| `SEC-W25` | Supply-Chain & Skill Quarantine | Keep external agent skills/plugins inside quarantine until audited; block remote `curl|sh` or hidden evals. |
| `SEC-W26` | Backup, Retention & Right-to-Erase | Encrypt backups separately from primary keys, enforce TTL on contact/upload artifacts, and support verified account deletion. |
| `SEC-W27` | Honest Security Evidence Gate | Report local static checks (`security_audit.py`) separately from absent SAST/DAST/pentest binaries (`NOT_RUN`). |
| `SEC-W28` | Pre-Release Blocker Policy | Block shipping on any confirmed unresolved `HIGH`/`CRITICAL` secret exposure, auth bypass, SSRF, SQLi, webhook forgery, or traversal flaw. |
