# Application Performance, Caching, Background Jobs & Load Testing

> Complements `docs/PERFORMANCE_RELIABILITY.md` with `CACHE-01..06`, `JOB-01..08`, and `LOAD-01..07` patterns from Plan 03 (`SEC-COM-PAY v1.0`).

## 1. Multi-Layer Caching (`CACHE-01..06`)

- **Static / Edge Assets:** Immutable content-hashed bundles (`Cache-Control: public, max-age=31536000, immutable`); HTML shells use short revalidation (`no-cache` / `must-revalidate`).
- **Distributed Server Cache (`Valkey` / `Redis` / `Caffeine`):** Namespace keys (`tenant_id:resource:version`), attach bounded TTLs + jitter to stop cache stampedes, and invalidate deterministically on verified DB mutations.
- **Strict Non-Cacheable Rules:** Never cache authenticated private responses, CSRF tokens, signed presigned upload/download URLs, checkout intents, or webhook receipts inside shared public CDN caches (`Cache-Control: private, no-store`).

## 2. Idempotent Background Jobs & Queues (`JOB-01..08`)

- Offload heavy GIS exports, report PDFs, media transcoding, and outbound email/webhook retries to dedicated workers (`BullMQ`, `Dramatiq`, `Celery`, `Hangfire`, `Trigger.dev`, `Inngest`, `pg-boss`).
- Require every job payload to carry a stable **`idempotency_key`**, bounded retry budget with exponential backoff + jitter, explicit Dead-Letter Queue (`DLQ`) inspection, graceful shutdown draining, and clean tenant authorization validation inside worker execution (never trust stale pre-enqueue state).

## 3. Load, Soak & Latency Budgets (`LOAD-01..07`)

- Define p95 / p99 targets per tier (static edge `< 100ms`, API read `< 250ms`, checkout intent `< 600ms`, async worker handoff `< 200ms`).
- Validate concurrency using [`k6`](https://github.com/grafana/k6) (`9ef3a725`) or [`Locust`](https://github.com/locustio/locust) (`e390185d`) against **isolated staging environments only**—never stress-test third-party payment gateways, map tile providers, or external hosts (`NOT_RUN` unless authorized target exists).
