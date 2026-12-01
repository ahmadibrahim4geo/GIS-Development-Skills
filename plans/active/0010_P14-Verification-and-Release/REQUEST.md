# Request `0010_P14-Verification-and-Release`

- **Authorization Timestamp:** `2026-12-01T14:02:32+02:00`
- **Authorized Scope (`I4`):** Complete all remaining `NOT_RUN` and `BLOCKED` work from `0009_FINAL_ACCEPTANCE.ar.md`, install isolated dependencies/tools cleanly where supported, execute real native GIS/Desktop/Browser/Visual/Security/Performance/Sandbox tests, rebuild and verify all 7 plugin bundles (`0.4.0`), merge `codex/engineering-suite` safely into `main`, push to `origin`, verify GitHub Actions and GitHub Pages, cut semantic Release `v0.4.0`, synchronize docs/changelog/indexes, run a final independent review (`INDEPENDENT_AGENT`), and issue an updated Arabic acceptance report + DoneProof.
- **Explicit User Guardrails:**
  - Do not bypass OS security policies (`Restricted` PowerShell policy remains respected).
  - Never commit or push API keys, credentials, secrets, `.venv`, or temporary probe files.
  - Never mark any test as passing unless actually executed cleanly; honestly document any remaining blocked/unavailable step (e.g., if `gh` lacks interactive user login or `ClamAV` daemon conflicts with Windows Defender).
