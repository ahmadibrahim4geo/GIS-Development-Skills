# Pre-Production Hardening Fix Kit: Secrets, Rate Limits, Auth & Multi-Tenant Data

> Implements `SEC-SECRET-01..12`, `RATE-01..08`, `AUTH-01..08`, and `DATA-01..07` across backend APIs, spatial databases, serverless workers, and desktop bridges.

## 1. Secrets & PII Prevention (`SEC-SECRET-01..12`)

- **Strict Server-Only Custody:** Secrets (`PAYMOB_HMAC_SECRET`, `STRIPE_SECRET_KEY`, DB credentials, webhook signing secrets, OAuth client secrets) reside exclusively in OS secret stores, platform KMS, or host-injected server environment variables—never in client JS bundles, `NEXT_PUBLIC_*`/`VITE_*` variables, `.git` commits, screenshots, logs, or plugin ZIP archives.
- **Non-Echoing Scanner Behavior:** Secret scanning tools report file paths, line numbers, and rule codes only; matched candidate strings are **never** printed to stdout, logs, tests, or DoneProof artifacts.
- **Rotation & Breach Containment:** Exposed keys require immediate provider revocation before cleanup; scrubbing working files alone leaves compromised tokens active in Git history or external caches.

## 2. Rate Limiting & Abuse Controls (`RATE-01..08`)

- **Algorithm & Store:** Use atomic sliding-window or token-bucket counters backed by distributed Valkey/Redis (`upstash/ratelimit-js`, `express-rate-limit` Redis store, Python `slowapi`) for multi-instance consistency.
- **Route Tiering:**
  - `auth/login`, `auth/otp`, `auth/reset`: strict per-IP + per-identifier backoff + temporary lockout.
  - `contact/upload` & `checkout/create-intent`: burst cap + payload ceiling + idempotency key.
  - `webhook/*`: signature verification before expensive DB work + replay cache (`event_id`).
- **Fail-Closed vs Graceful Degrade:** Security-critical mutations (login, OTP, password reset, payment initiation, admin export) fail closed (`429` / `503`) if limiter store malfunctions; non-sensitive public read routes may degrade carefully with edge WAF limits.
- **Standard Response Contract:** Return `HTTP 429` with `Retry-After` and generic JSON (`{"error": "rate_limited", "retry_after_seconds": N}`).

## 3. Authentication, Sessions & Access (`AUTH-01..08`)

- **Password & Token Hygiene:** Hash passwords with Argon2id (or bcrypt cost >= 12 only when Argon2id unavailable); store opaque refresh/API tokens via cryptographic SHA-256/HMAC digest rather than plaintext.
- **MFA, OAuth & Rotation:** Enforce OAuth 2.1 Authorization Code + PKCE + verified CSRF `state`; support TOTP/WebAuthn MFA for privileged/admin/commerce roles; rotate session IDs on login and privilege escalation and revoke all active tokens on password change.
- **Email & Account Verification:** Verify email ownership before enabling password recovery, tenant invites, or webhook notifications; neutralize user enumeration with uniform timing/responses on login/reset routes.

## 4. Multi-Tenant & Spatial Data Isolation (`DATA-01..07`)

- **Row-Level Security (`postgres` / `supabase`):** Enable `ENABLE ROW LEVEL SECURITY` and `FORCE ROW LEVEL SECURITY` on every tenant-scoped table; authenticate tenant context inside connection transactions (`set_config('app.tenant_id', ..., true)` / `auth.uid()`), never trusting client-supplied `tenant_id` in request bodies.
- **Index & Query Discipline:** Include leading `tenant_id` columns on composite B-Tree indexes alongside GiST spatial indexes; reject unscoped `SELECT *` or service-role bypass inside browser/edge handlers.
- **Financial & Quota Integrity:** Represent ledger amounts in integer minor units (`amount_minor`, ISO `currency`) with unique idempotency/transaction constraints preventing negative balances or double spend under concurrent callbacks.
- **Audit Trail:** Record actor, action, resource ID, revision, timestamp, and outcome (never raw PII/secrets) in append-only DB audit tables.
