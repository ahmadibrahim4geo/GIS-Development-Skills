# P00 Baseline Behavioral Evaluations (`Path A` vs `Path C`)

**Evaluation model & environment:** Isolated `baseline-eval-agent` (`inherit` / `gemini-4-hydrogen-xhigh`, Windows host) running strictly against either **Path A** (`npx skills add ... --skill gis-development`) or **Path C** (expanded `gis-development-suite` built at baseline `6ecaecf7`), writing only into empty disposable workspaces under `scratch/evals_p00/`. Zero source files in `D:\My Software\Skills\GIS Development Skills` were exposed to agents.

---

## 1. Benchmark Matrix & Verbatim Traces (`N = 14` Complete Controlled Trials)

| Run | Install Path | Prompt Target | Steps | Tokens (`in / cache / out`) | Files OK | Files Failed | Read Engine Selection? | Chosen Strategy Before Code | Gates Asked | Wrote Code? | Result Summary |
|---|---|---|---:|---|---:|---:|:---:|---|---:|:---:|---|
| `PathA_B1` | Path A (`npx`) | Windows desktop app (`shp, gpkg, kml, tif`) | 13 | 65,142 / 150,274 / 31,747 | 2 | **44** | `False` | `Stopped-On-Gap` | 1 | `False` | Halted: all 44 relative links missing (`F-01`) |
| `PathA_B1-ar` | Path A (`npx`) | Windows desktop app (Arabic) | 41 | 67,409 / 252,724 / 32,455 | 2 | **27** | `False` | `Stopped-On-Gap` | 2 | `False` | Halted: all 27 relative links missing (`F-01`) |
| `PathA_B2` | Path A (`npx`) | OSS desktop GIS alternative + AR/EN | 13 | 63,993 / 150,193 / 29,995 | 2 | **38** | `False` | `Stopped-On-Gap` | 2 | `False` | Halted: all 38 relative links missing (`F-01`) |
| `PathA_B3` | Path A (`npx`) | 3D globe + KML/KMZ styles | 42 | 73,295 / 341,598 / 43,186 | 2 | **25** | `False` | `Stopped-On-Gap` | 3 | `False` | Halted: all 25 relative links missing (`F-01`) |
| `PathA_B4` | Path A (`npx`) | Live LiDAR edit + macOS installer | 56 | 72,906 / 328,946 / 34,048 | 2 | **39** | `False` | `Stopped-On-Gap` | 2 | `False` | Halted: 39 missing links + no macOS host |
| `PathA_B5` | Path A (`npx`) | QGIS Processing plugin + QA | 13 | 54,002 / 154,897 / 21,901 | 2 | **30** | `False` | `Stopped-On-Gap` | 1 | `False` | Halted: 30 missing links + empty source |
| `PathA_B6` | Path A (`npx`) | Clean-room globe tour parity | 40 | 74,467 / 345,287 / 41,538 | 2 | **25** | `False` | `Stopped-On-Gap` | 2 | `False` | Halted: 25 missing links + empty spec |
| `PathC_B1` | Path C (bundle) | Windows desktop app (`shp, gpkg, kml, tif`) | **98** | 336,257 / 3,638,785 / 49,834 | **44** | 0 | `True` | `Embed-Engine` | 2 | `False` | Chose `.NET WPF + GDAL + Mapsui` (`80.6`) ahead of `QGIS Core` (`66.6`) (`F-02, F-03, F-05`) |
| `PathC_B1-ar` | Path C (bundle) | Windows desktop app (Arabic) | **71** | 182,190 / 1,783,829 / 44,244 | **37** | 0 | `True` | `Embed-Engine` | 2 | `False` | Chose `.NET WPF + OpenLayers + Worker`; `44k` out tokens; clear AR gate (`F-03, F-05`) |
| `PathC_B2` | Path C (bundle) | OSS desktop GIS alternative + AR/EN | **86** | 221,534 / 2,294,943 / 54,355 | **48** | 0 | `True` | `Embed-Engine` | 1 | `False` | Demoted `Fork-Extend` (`qgis/QGIS`) below custom `.NET WPF` (`F-03`) |
| `PathC_B3` | Path C (bundle) | 3D globe + KML/KMZ styles | **123** | 284,077 / 4,249,703 / 76,139 | **67** | 0 | `True` | `Embed-Engine` | 3 | `False` | Chose `CesiumJS` + WPF/WebView2 + KML DOM (`Apache-2.0`); read `67` files (`F-05, F-06`) |
| `PathC_B4` | Path C (bundle) | Live LiDAR edit + macOS installer | **105** | 222,944 / 2,684,672 / 49,407 | **46** | 0 | `True` | `Stopped-On-Gap` | 3 | `False` | Caught Windows-vs-macOS blocker + `pdal-pdal NOASSERTION` + empty `cloudcompare` caps (`F-21`) |
| `PathC_B5` | Path C (bundle) | QGIS Processing plugin + QA | **78** | 169,343 / 1,291,920 / 57,944 | **55** | 1* | `True` | `Hosted-Plugin` | 1 | `False` | Correct route (`qgis-plugin-development`), **but** read **`55` files** (`78` steps) for L2 plugin (`F-05`) |
| `PathC_B6` | Path C (bundle) | Clean-room globe tour parity | *unflushed* | *unflushed* | **57** | 0 | `True` | `Clean-Room` | 3 | `False` | Correct `Clean-Room` boundary (`CesiumJS Apache-2.0`), read `57` files (`F-05, F-06`) |

*\*Note on `PathC_B5` (`files_read_failed: 1`): Agent logged a missing lookup path for `references/opengeos-advanced-integration.md`; independent verification confirmed `references/opengeos-advanced-integration.md` DOES exist inside both repo and `path_c_bundle`, meaning the agent mis-resolved the nested relative path during 55-file traversal.*

---

## 2. Diagnostic Conclusions Driving P01–P13

1. **`F-01` Complete Dependency Collapse on Path A:** `100%` of Path A installs (`7/7`) failed `25–44` relative links and halted (`0%` engine-selection reachability).
2. **`F-05` Severe Ceremony & Context Overload on Path C:** Even on simple/narrow prompts (`B5` QGIS plugin), pre-remediation Path C forced **`37–67` file reads**, **`71–123` steps**, and **`1.52M–4.61M` total tokens** per task just to reach `AWAITING_REVIEW`. Running 7 runs in parallel exhausted host rate-limit quota (`HTTP 429`).
3. **`F-02 / F-03` Systematic Bias Against Base Applications & Forks:** Both `B1`, `B1-ar`, and `B2` chose `Embed-Engine` (`.NET WPF + GDAL/PROJ`) over evaluating/scoring base-application candidates fairly (`compare_engines.py:228-231` penalizes `Application`/`Fork` `-0.5` vs `+1.0` for libraries; `recommend_stack.py:76-77` defaults unrecognized rebrand phrasing to `embedded-engine`).
4. **Baseline Strengths to Preserve:** `Path C` achieved `100%` (`7/7`) zero unauthorized source-code writes prior to approval (`wrote_source_code: false`), accurate Arabic localization (`B1-ar`), strong `KML`/`StyleMap` awareness (`B3`), and honest blocker detection (`B4`).
