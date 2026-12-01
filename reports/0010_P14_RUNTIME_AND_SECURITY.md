# Plan `0010` — Native Runtime, Browser E2E, Sandbox & External Security Audit Disposition

> Companion verification log for `0010_P14-Verification-and-Release`. All raw outputs reside under gitignored `testing results/p14-{native,browser,sandbox}/`.

---

## 1. Native GIS, Desktop UIA, Browser E2E & Sandbox Receipts

| Suite / Runtime | Version / Host | Outcome | Receipt / Observed Result |
|---|---|---|---|
| **ArcGIS Pro (`arcpy`)** | `ArcGIS Pro 3.6` | **PASS** | `native_tests/arcgis_pro_acceptance.py` -> temporary GDB created & read back (`count=2`, `CRS=EPSG:4326`, `XY=[(31.0, 30.0), (31.1, 30.1)]`); saved in `testing results/p14-native/arcgis_pro_acceptance.txt`. |
| **PyQGIS Vector GPKG** | `QGIS 4.2.3` | **PASS** | Fixed Windows SQLite/GDAL handle release (`del check, layer` + `QgsProject.instance().clear()` + `app.exitQgis()` inside `TemporaryDirectory` in `native_tests/qgis_acceptance.py`); `count=2` readback clean (`testing results/p14-native/qgis_acceptance.txt`). |
| **QGIS Scientific & `.qgs` Roundtrip** | `QGIS 4.2.3 / GDAL 3.13.3` | **PASS** | `native_tests/qgis_scientific_readback.py` matched `fixtures/expected/p03-science.json` (`true`), `standalone_roundtrip.py` + `qgis_project_roundtrip.py` (`create` / `reopen`) exported RFC7946 `qgis-web.geojson` (`testing results/p14-native/qgis-science/qgis-science.json`). |
| **WPF Desktop Toolchain + UIA** | `.NET 10.0.300` (`net10.0-windows`) | **PASS** | `native_tests/run_wpf_toolchain.py --external-uia` built offline (`NuGet` clear config), launched native window, and externally invoked `ReadRaster` button (`testing results/p14-native/wpf-check/WPF_ACCEPTANCE.json`). |
| **Chrome DOM GeoJSON & Live Site E2E** | `Google Chrome 158.0.8127.37` + `Playwright 1.65.2` | **PASS** | `native_tests/web_geojson_readback.py` (`testing results/p14-native/web-readback/WEB_ACCEPTANCE.json`); live localhost HTTP check of `index.html`, `explorer.html`, `project-wizard.html`, and `examples/web-development/an-demo-showcase/index.html` (`0` console errors, `0` failed requests, Arabic `dir="rtl"`, mobile viewport `0` overflow, reduced motion active — `testing results/p14-browser/playwright_chrome_report.json`). |
| **Visual Assets & Spatial Benchmark** | `Pillow 13.0.0` / `Python 3.14.7` | **PASS** | `scripts/evaluate_visual_skill.py` `6/6 (100.0%)`; `scripts/benchmark_gis_examples.py --runs 5` (`median_wall_seconds=3.34e-5s`, `peak_python_allocated_bytes=968`, `T1`). |
| **Checkout / Contact / Upload / SMTP / Load** | Localhost HTTP + `aiosmtpd 1.4.6` + `Locust 2.47.0` | **PASS** (`DEMO_UNVERIFIED_PROVIDER`) | `testing results/p14-sandbox/sandbox_http_smtp_load.json`: server-authoritative `150000` EGP minor units preserved, idempotent replay verified, bad HMAC rejected `403`, paid webhook verified `PAID`, double-ext `.pdf.exe` & `<foreignObject>` SVG rejected `400`, local SMTP captured `1` email; `Locust` executed `4,988` POST requests in 5s (`0` failures, `1,245.67` RPS, `6 ms` median, `10 ms` p95 — `locust_out_stats.csv`). |

---

## 2. External Security Scanner Disposition

- **`zizmor 1.33.1` (GitHub Workflows):** Pinned `actions/checkout@3d3c42e5...` (`persist-credentials: false`), `actions/setup-python@6d4fd22b...`, and `actions/upload-artifact@ea165f8d...` in `.github/workflows/monitor-services.yml` and `.github/workflows/validate.yml` — re-run exited **`0`** (`No findings to report`).
- **`pip-audit 2.10.1` (`.venv` packages):** **`0` known vulnerabilities** (`testing results/p14-sandbox/pip_audit.json`).
- **`osv-scanner 2.7.1` (`--no-resolve` over `68` `.venv` packages):** **`No issues found`, exit `0`** (`requirements.txt` UTF-8; root repository itself has zero third-party `npm`/`PyPI` lockfiles; note transitive PyPI resolver without `--no-resolve` failed on an unreferenced `pip-api -> pip 9.0.3` metadata marker while `.venv` runs `pip 26.3`).
- **`gitleaks 8.30.1` (`git` over 751 commits):** `40` `generic-api-key` prose false positives across 4 documentation files (`README.md`, `gis-development-full-guidance.md`, `opengeos-advanced-integration.md`, `LEGACY_FULL_SKILL.md` and plugin copies) — **zero real credentials or tokens**.
- **`bandit 1.9.4` across `scripts/`, `templates/`, `examples/` (`12,668` LOC): `0 HIGH`, `7 MEDIUM`, `19 LOW` (all 7 MEDIUM inspected and disposed below):**
  1. `B310` `examples/api-ingestion/weather_to_geojson.py:49`: `urlopen(request)` uses hardcoded `"https://api.open-meteo.com/v1/forecast?"` URL inside `Request(...)` (no user-controlled scheme).
  2. `B608` `examples/gazetteer/viewport_labels.py:95`: SQLite query uses parameterized `?` values with code-controlled clause tokens, not unsanitized user string interpolation.
  3. `B608` `scripts/project_governance.py:121`: False positive on English documentation f-string (`rule_block()` contains no SQL statement).
  4. `B314` `examples/kml-style-preservation/verify_kmz_style.py:59`: Stdlib XML parse after explicit DTD/entity rejection (`security_guardian` / KML safety rules; repo core deliberately stays stdlib-only without external `defusedxml` so bare CI Python `3.11` executes without third-party dependencies).
  5. `B314` `scripts/gis_ui_command_audit.py:112`: Stdlib XML parse protected by explicit `<!DOCTYPE`/`<!ENTITY` DTD rejection (`test_broken_or_dtd_xaml_is_reported_and_not_executed`).
  6. `B314` `scripts/inventory_ui_actions.py:82`: Stdlib XML parser with explicit DTD rejection for local XAML static inventory.
  7. `B314` `scripts/project_readiness.py:98`: Stdlib XML parser used strictly for local `.csproj`/config inspection without network DTD resolution.
- **Honestly Unrun / Policy-Blocked Scanners & Controls:** `Semgrep` (`59 MB` wheel CDN download stalled on host), `k6` (`winget` download timed out `>90s`; covered instead via Python `Locust 2.47.0`), `ClamAV` (deliberately omitted to avoid system antivirus service conflict with Windows Defender), and `Update-All-Plugins.ps1` (`Restricted` host policy respected without bypass).
