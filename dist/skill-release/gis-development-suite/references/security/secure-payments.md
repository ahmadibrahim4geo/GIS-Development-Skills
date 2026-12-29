# Secure Payments, Checkout, Subscriptions & Ledger Architecture (`PAY-01..PAY-24`)

> Canonical security and reliability specification for digital commerce, SaaS subscriptions, GIS dataset/consultancy checkouts, and payment integrations (`Paymob`, `Stripe`, `Kashier`, hosted payment links). Inspect live provider docs and PCI scope before production go-live.

## 1. Payment Provider Selection & Hosted Flows (`PAY-01..08`)

- **Hosted / Redirect / Tokenizer First:** Prefer PCI SAQ-A architectures (`Stripe Checkout` / `Stripe Elements`, `Paymob Intention API + Unified Checkout`) so raw PAN/CVV card numbers never touch your backend servers or logs.
- **MENAP / Regional Audit (`Paymob` / `Kashier`):** Consult [`Paymob-AI-Integration-Skill`](https://github.com/PaymobAccept/Paymob-AI-Integration-Skill) (`174b95ac`, MIT) and [`stripe/ai`](https://github.com/stripe/ai) (`d4b19a98`, MIT) as reviewed reference patterns. Always validate eligibility, settlement currencies, local card/wallet/Aman/Fawry rules, and sandbox credentials outside code.
- **Zero-Cost Static Fallbacks (`WEB-P` / GitHub Pages):** On static hosts with zero trusted server runtime, use audited external hosted payment links or manual invoice/review requests rather than client-side secret API calls (`401`/key leak).

## 2. Integrity, Idempotency & Webhook Verification (`PAY-09..18`)

1. **Server-Computed Totals:** Compute unit prices, discounts, tax, shipping, and currency (`ISO-4217`) strictly server-side from trusted product records in **integer minor units** (piasters/cents); ignore client-submitted prices or totals.
2. **Idempotency Keys:** Generate unique per-order `idempotency_key` headers/columns to block double charges on flaky networks or retry clicks.
3. **Cryptographic Webhook Verification:**
   - **Raw Body & Constant-Time Digest:** Compute HMAC over the exact ordered provider fields (`Paymob` sorted fields HMAC-SHA512) or raw signed payload + tolerance window (`Stripe-Signature` HMAC-SHA256) using `hmac.compare_digest` / `crypto.timingSafeEqual`.
   - **Replay Protection & State Machine:** Deduplicate processed `provider_event_id` in DB unique constraint; allow valid transitions (`CREATED -> PENDING -> AUTHORIZED/PAID -> REFUNDED | FAILED | DISPUTED`) cleanly without browser redirect trust alone (`never mark PAID solely from ?success=true return URL!`).
4. **Reconciliation & Refunds:** Run scheduled/on-demand reconciliation against provider transaction APIs; authorize partial/full refunds server-side with role checks and append-only ledger rows.

## 3. Secrets, Logging & Sandbox Rules (`PAY-19..24` & `DEMO-01..10`)

- Store `PAYMOB_API_KEY`, `PAYMOB_HMAC_SECRET`, `STRIPE_SECRET_KEY`, `STRIPE_WEBHOOK_SECRET` solely in server secrets; expose only publishable/public keys safely when documented by provider.
- **Synthetic Testing Only (`DEMO_UNVERIFIED_PROVIDER`):** Offline tests and demos use deterministic fake/sandbox state machines and documented synthetic test tokens — never charge real cards or send live provider API calls inside automated tests.
