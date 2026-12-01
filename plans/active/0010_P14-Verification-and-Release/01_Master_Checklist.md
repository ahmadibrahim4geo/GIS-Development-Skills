# Plan `0010_P14-Verification-and-Release` Execution Matrix

- **Target Version:** `0.4.0` (tag `v0.4.0`)
- **Workstream:**
  1. `T01_ISOLATED_ENV_AND_TOOLS` — Isolated `.venv` (`bandit`, `pip-audit`, `playwright`, `locust`, `pillow`, `aiosmtpd`) + user-scoped CLI probes (`gitleaks`, `osv-scanner`, `zizmor`, `k6`, `gh`)
  2. `T02_NATIVE_GIS_AND_DESKTOP` — `ArcGIS Pro 3.6`, `QGIS 4.2.3 / GDAL 3.13.3`, `.NET 10.0.300` WPF External UIA
  3. `T03_BROWSER_SANDBOX_SEC_PERF` — Chrome headless `web_geojson_readback.py`, Playwright E2E on `index.html`/`explorer.html`/`project-wizard.html`/`an-demo-showcase`, localhost HTTP Checkout/Contact/Upload/SMTP/Load tests, security scans, visual 6/6 & GIS microbenchmark
  4. `T04_RELEASE_PREP_AND_PLUGINS` — Version `0.4.0`, CHANGELOG, bilingual docs, manifest, 7 plugin rebuilds (`UP_TO_DATE`), full regression (`621+23+7+10`), and final `INDEPENDENT_AGENT` review
  5. `T05_MERGE_PUSH_PAGES_RELEASE` — Clean commit on `codex/engineering-suite`, safe merge into `main`, `git push` + tag `v0.4.0`, GitHub Actions + Pages readback verification, `gh release` (or honest `BLOCKED` if interactive auth missing), DoneProof, journal closure, and updated Arabic report
