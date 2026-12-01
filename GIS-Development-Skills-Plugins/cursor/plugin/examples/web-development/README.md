# Offline Web Development, Security & ANIM Demos (`DEMO-01..10`)

Self-contained reference demos demonstrating secure patterns cleanly offline (**`DEMO_UNVERIFIED_PROVIDER`** — zero live Stripe/Paymob/email network requests):

- [`demo-checkout/checkout_sandbox.py`](demo-checkout/checkout_sandbox.py) — server-side minor-unit catalog pricing (`PAY-01..24`), idempotency keys, constant-time HMAC signature checks, and event replay deduplication.
- [`demo-contact/contact_upload_demo.py`](demo-contact/contact_upload_demo.py) — sliding-window rate limiter (`RATE-01..08`), honeypot/validation (`COM-01..18`), and upload quarantine (`FILE-01..14` via `security_guardian.py`).
- [`an-demo-showcase/`](an-demo-showcase/index.html) — bilingual RTL/LTR Canvas 2D constellation showcase (`showcase.mjs`) with explicit `prefers-reduced-motion` pause toggle and SVG fallback (`ANIM` §5.9 / `DES-MOTION-01`).
