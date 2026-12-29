# P05 Verified Catalog Backfill Report (`2026-12-07`)

- **Scope:** Normalized all `464` entries in `references/project-catalog.json` and `references/engine-capability-profiles.json` to P05 schema (`canonical_role`, `roles`, `stack`, `license_spdx`, `fork_license_effect`, `extension_mechanisms`, `ui_replaceable`, `build_system`, `windows_build_verified`, `maintenance`, `capability_tags`, `source_present`, `source_checked`) without altering catalog cardinality (`464`).
- **Honesty Guardrail:** Only directly inspected repositories below were upgraded to `source_checked: true` and `license_verified: true`. All uninspected projects retain `UNKNOWN` / `unknown` metadata (`windows_build_verified: false`).

## Directly Verified Backfill Entries (`11` Repositories Inspected via Upstream Raw Files & GitHub API)

| `project_id` | Canonical Role(s) | Verified SPDX License | Fork License Effect | Build & Stack | Inspected Upstream Evidence (`2026-12-07`) |
| --- | --- | --- | --- | --- | --- |
| `qgis-qgis` | `base_application`, `engine_library`, `plugin_host` | `GPL-2.0-or-later` | `strong-copyleft-derivative-must-be-gpl` | `CMake` · `C++`, `Qt`, `Python` | `qgis/QGIS` `COPYING` & `CMakeLists.txt` (`4.5.0`, pushed `2026-12-07`) |
| `pdal-pdal` | `engine_library`, `cli_tool` | `BSD-3-Clause` | `permissive-keep-notice` | `CMake` · `C++`, `GDAL`, `PROJ` | `PDAL/PDAL` `LICENSE.txt` (3-clause BSD) & `CMakeLists.txt` (`2.10.0`, pushed `2026-12-05`) |
| `cloudcompare-cloudcompare` | `base_application`, `cli_tool` | `GPL-2.0-or-later` | `strong-copyleft-derivative-must-be-gpl` | `CMake` · `C++`, `Qt`, `OpenGL` | `CloudCompare/CloudCompare` `license.txt` (GPLv2+) & `CMakeLists.txt` (pushed `2026-12-07`) |
| `potree-potree` | `ui_renderer`, `base_application` | `BSD-2-Clause` | `permissive-keep-notice` | `npm` · `JavaScript`, `WebGL`, `Three.js` | `potree/potree` `LICENSE` (2-clause BSD) & `package.json` (`1.8.2`, pushed `2026-11-20`) |
| `potree-potreeconverter` | `cli_tool` | `BSD-2-Clause` | `permissive-keep-notice` | `CMake` · `C++`, `LAZperf` | `potree/PotreeConverter` `LICENSE` (2-clause BSD) & `CMakeLists.txt` (C++23, pushed `2026-11-02`) |
| `connormanning-entwine` | `engine_library`, `cli_tool` | `LGPL-2.1` | `weak-copyleft-dynamic-or-lgpl` | `CMake` · `C++`, `PDAL` | `connormanning/entwine` `LICENSE` (LGPL2) & `CMakeLists.txt` (`v3.2`, pushed `2026-11-16`) |
| `laspy-laspy` | `engine_library` | `BSD-2-Clause` | `permissive-keep-notice` | `Hatchling` · `Python`, `NumPy` | `laspy/laspy` `LICENSE.txt` (2-clause BSD) & `pyproject.toml` (pushed `2026-05-30`) |
| `openjump-gis-openjump` | `base_application`, `plugin_host` | `GPL-2.0` | `strong-copyleft-derivative-must-be-gpl` | `Maven` · `Java`, `Swing`, `JTS` | `openjump-gis/openjump` `LICENSE` (GPL-2.0) & `pom.xml` (pushed `2026-11-30`) |
| `saga-gis-saga-gis` | `base_application`, `engine_library`, `cli_tool` | `LGPL-2.1-or-later` | `mixed-lgpl-api-gpl-app` | `CMake` · `C++`, `wxWidgets` | `saga-gis/saga-gis` `saga_api.h` (LGPL-2.1+) & `CMakeLists.txt` (pushed `2025-06-12`) |
| `osgeo-grass` | `base_application`, `engine_library`, `cli_tool` | `GPL-2.0-or-later` | `strong-copyleft-derivative-must-be-gpl` | `CMake` · `C`, `Python`, `wxPython` | `OSGeo/grass` `COPYING` (GPLv2+) & `CMakeLists.txt` (pushed `2026-12-06`) |
| `kde-marble` | `base_application`, `ui_renderer`, `engine_library` | `LGPL-2.1-or-later` | `weak-copyleft-dynamic-or-lgpl` | `CMake` · `C++`, `Qt` | `KDE/marble` `LICENSES/LGPL-2.1-or-later.txt` & `CMakeLists.txt` (`27.03.70`, pushed `2026-12-07`) |
| `ecmwf-cfgrib` | `engine_library` | `Apache-2.0` | `permissive-keep-notice` | `setuptools` · `Python`, `ecCodes`, `xarray` | `ecmwf/cfgrib` `LICENSE` (Apache-2.0, checked `2026-12-29`) |
| `ecmwf-eccodes` | `engine_library`, `cli_tool` | `Apache-2.0` | `permissive-keep-notice` | `CMake` · `C`, `Fortran`, `Python` | `ecmwf/eccodes` `LICENSE` (Apache-2.0, checked `2026-12-29`) |
| `pydata-xarray` | `engine_library` | `Apache-2.0` | `permissive-keep-notice` | `setuptools` · `Python`, `NumPy`, `Dask` | `pydata/xarray` `LICENSE` (Apache-2.0, checked `2026-12-29`) |
| `zarr-developers-zarr-python` | `engine_library` | `MIT` | `permissive-keep-notice` | `Hatchling` · `Python`, `NumPy` | `zarr-developers/zarr-python` `LICENSE.txt` (MIT, checked `2026-12-29`) |

## Taxonomy & Discovery Improvements (`F-21`)

- Added multi-OS deployment target IDs (`deploy.macos.bundle`, `deploy.linux.package`, `deploy.cross-platform.installer`) and bilingual `lidar_pointcloud` synonyms to `references/engine-capability-taxonomy.json`.
- Populated capability tags and `open-source` license classifications across `pdal-pdal`, `cloudcompare-cloudcompare`, `potree-potree`, `potree-potreeconverter`, `connormanning-entwine`, `laspy-laspy`, `openjump-gis-openjump`, and `kde-marble`, resolving `F-21`.
