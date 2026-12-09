# Repository Capability Gap Backlog (`P07`)

Tracks structural or host-dependent gaps surfaced across behavioral testing (`P00`) and addressed cleanly by `scripts/skill_gap_check.py` and `references/capability-map.json`:

1. **`B4` Cross-Platform Native Packaging (`macos` / `linux` installers from Windows host):**
   - **Status:** Mapped (`deploy.macos.bundle`, `deploy.linux.package` -> `EXTERNAL_RUNTIME_REQUIRED`).
   - **Resolution:** Separate non-blocking T0/T1 authoring (CMake/WiX/AppImage/GitHub Actions macOS workflow templates) from target-OS native build claims (`NOT RUN` when host OS != target OS).
2. **Closed-Source Host Extensions (`ArcGIS Pro`, `Global Mapper`):**
   - **Status:** Mapped (`host.arcgis_pro`, `host.global_mapper` -> explicit OSS fallbacks to `PyQGIS`/`GDAL`/`PDAL`).
   - **Resolution:** Author syntactically clean `.pyt`/`.gms` starters offline while offering verified open-source fallback options and never claiming licensed host execution offline.
3. **Mobile iOS Builds on Non-macOS Workstations:**
   - **Status:** Mapped (`mobile.ios` -> `EXTERNAL_RUNTIME_REQUIRED`).
   - **Resolution:** Author offline sync schemas/logic tests independently; keep Xcode/iOS Simulator `NOT RUN`.
4. **Proprietary Procedural City Rules (`CityEngine` `.cga`):**
   - **Status:** Mapped (`city.building.procedural` -> `compose-multi` OSS decomposition with `GDAL` + `Clipper2` + `OpenCASCADE`/`Three.js`).
5. **Unverified Cloud / Offline Network Services (`service.external_live_api`):**
   - **Status:** Mapped (`PARTIAL` under `--offline`).
   - **Resolution:** Build fixture-backed mock STAC/API clients cleanly without live internet failures freezing progress.
