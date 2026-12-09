# Build Strategy Selection Rubric & SPDX License Matrix (`Strategy Gate G1`)

Defines unbiased selection criteria across the 6 high-level build strategies and enforces mandatory license and critical-feature non-compensability checks before coding.

## 1. Evaluate OSS Base Applications Before `Embed-Engine` or `Build-New`

When a request asks for a runnable desktop/web GIS application or an open-source replacement for commercial GIS software, evaluate strategies strictly in order of reuse leverage:

| Order | Strategy | When Selected | Required Precondition / Gate |
| --- | --- | --- | --- |
| 1 | `extend-host` | User wants an add-in, plugin, script tool inside an existing host (`QGIS`, `ArcGIS Pro`, `ArcMap`, `Global Mapper`). | Target host confirmed installed or explicitly requested. |
| 2 | `configure-host` | Project/profile/layout/processing model customization solves the request with zero code fork. | Host workspace customization suffices. |
| 3 | `fork-extend` | User wants a runnable desktop/web GIS application or branded open-source alternative and an OSS Base Application (`QGIS`, `OpenJUMP`, `gvSIG`, `uDig`, `CloudCompare`, `GRASS`, `SAGA`, `Marble`) satisfies critical features within license constraints. | License compatibility verified (e.g., GPL disclosure vs Eclipse/BSD/MIT) + UI cleanup inventory (`KEEP/HIDE/DISABLE/REMOVE/REPLACE/DEFER`). |
| 4 | `embed-engine` | Custom UI/product workflow requires proprietary distribution, non-GPL stack, or lightweight footprint where checked Base Applications fail critical requirements (`license_incompatible`, `wrong-ui-stack`, `missing-critical-feature`). | Must document why evaluated OSS Base Applications are unsuitable + validate critical capabilities + run Spike. |
| 5 | `compose-multi` | Single engine cannot cover distinct domains (e.g., `2D` custom CRS + `3D` globe + `CAD` B-Rep + routing). | Explicit `ICrsTransformer`, `IDataProvider`, renderer separation contracts. |
| 6 | `build-new` | Custom component/algorithm strictly needed because no audited catalog engine fits. | Mandatory approved `ADR` + `SPIKE_REPORT` proof; zero unverified reimplementation of `PROJ`/`GDAL`/`Geometry`. |

## 2. Weighted Dimension Anchors (`0–5`, Non-Compensable Critical Features)

Weighted scoring only ranks **eligible** candidates that ALREADY satisfy:
- All **critical required features** (non-compensable: missing or `unsupported` rejects the candidate regardless of score);
- Target operating system(s) or explicit worker-boundary viability;
- Free-first cost constraints (`free_only`) and license policy.

**Anti-Bias Rule (`F-03`):** Deployment footprint must NEVER penalize an OSS `Application` / `Fork` simply for being an application when the user asked for a complete runnable desktop/web app. Conversely, when a user specifically asks for a tiny headless CLI/utility (`e.g., CRS-only converter`), keep `Library`/`CLI` favored cleanly.

## 3. SPDX License Compatibility Matrix (Reproducible Redistribution Rules)

| SPDX License / Family | Copyleft Strength | In-Process Static Link Effect | Dynamic Link Effect | Source Fork / Derivative Distribution | Out-of-Process Subprocess / IPC Worker | Allowed in Permissive Commercial Binary? |
| --- | --- | --- | --- | --- | --- | --- |
| `MIT` / `BSD-2-Clause` / `BSD-3-Clause` / `ISC` | Permissive | Preserve copyright & notice | Preserve copyright & notice | Derivative may be proprietary or OSS | Unrestricted | Yes (preserve attribution notice) |
| `Apache-2.0` | Permissive + Patent Grant | Preserve NOTICE + state changes; GPLv2 conflict | Same as static | Preserve notices + PATENT grant | Unrestricted | Yes (`GPLv3` OK; avoid mixing inside `GPLv2-only`) |
| `BSL-1.0` (Boost) | Permissive | Attribution on source; binary unrestricted | Same as static | Permissive | Unrestricted | Yes |
| `MPL-2.0` | File-level Weak Copyleft | Modified `.mpl` files must stay MPL-2.0 | Combined larger work can be proprietary | File-level disclosure required | Isolated cleanly | Yes (if MPL files shared) |
| `LGPL-2.1` / `LGPL-3.0` | Library Weak Copyleft | Trigger full source/relink obligation unless shared/object-relk provided | Larger app may be closed if user can relink dynamic LGPL shared lib | Modified library stays LGPL | Cleanly isolated | Yes via **dynamic shared library** |
| `EPL-1.0` / `EPL-2.0` | Module/Program Weak Copyleft | Derivatives/extensions in same module must follow EPL | Separate modules permitted per EPL terms | Must keep derivative EPL + disclose source | Isolated cleanly | Yes under Eclipse module boundary |
| `GPL-2.0-only` | Strong Copyleft | Entire combined executable must be GPL-2.0 (`Apache-2.0` incompatible) | Combined process triggers GPL-2.0 | Whole forked desktop/app must be GPL-2.0 | Subprocess/IPC worker isolates proprietary caller (verify boundary) | **No in-process**; isolated worker/fork only |
| `GPL-2.0-or-later` / `GPL-3.0` | Strong Copyleft | Entire combined binary must be GPL-3.0 | Combined process triggers GPL-3.0 | Whole forked app + plugins linking core must be GPL-3.0 | Isolated CLI/local worker boundary (no shared memory/ABI linkage) | **No in-process**; GPL distribution or isolated CLI worker |
| `AGPL-3.0` | Network Strong Copyleft | Same as GPL-3.0 plus network interaction triggers source offer | Same as static + network SaaS clause | Source disclosure over network users | Even IPC/HTTP microservice users must receive source offer | **No** without AGPL compliance |
| `Proprietary` / `Commercial-SDK` | Closed Vendor Terms | Vendor SDK runtime & seat license required | Vendor redistributable terms apply | Fork forbidden unless source license granted | Vendor EULA/process restrictions apply | Requires `free_only: false` & explicit user consent |
