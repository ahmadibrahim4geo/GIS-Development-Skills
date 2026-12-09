# Skill & Runtime Capability Gap Report (`SKILL_GAP`) — Worked Example (`B4` Multi-OS LiDAR)

- **Request / Task ID:** `B4-LIDAR-VIEWER`
- **Active Host OS:** `windows`
- **Target Deliverables & OS:** `Windows installer + macOS DMG + Web/Desktop LiDAR LAS/LAZ/COPC viewer`
- **Overall Coverage:** `PARTIAL_WITH_GAPS`

## 1. Capability Gap Breakdown

| Requested Item / Target OS | Owner Skill | Blocker Class | Exact Precondition / Reason |
| --- | --- | --- | --- |
| `io.pointcloud.laz` | `terrain-hydrology-lidar` | `os_or_host_unavailable` | PDAL/laspy pipeline scripts can be written & tested via T1 mocks or local PDAL; full multi-GB benchmarks await target binary. |
| `render.3d.pointcloud` | `geospatial-web-mapping` | `os_or_host_unavailable` | Potree WebGL viewer + Three.js config tested offline at HTML/JS level; interactive GPU T3 requires real browser run. |
| `deploy.macos.bundle` | `gis-desktop-e2e-testing` | `os_or_host_unavailable` | Building and signing macOS `.dmg`/`.app` requires a `macos` host + Xcode (`current host OS: windows`). |

## 2. Non-Blocking Work You MAY Implement & Test Now (`T0–T2`)
- Build `Potree` (`BSD-2-Clause`) + `PDAL` (`BSD-3-Clause`) / `laspy` (`BSD-2-Clause`) ingestion & viewer project files, CRS checks, static link checks, and GitHub Actions `macos-latest` packaging workflow YAML.

## 3. Blocked Claims (`NOT RUN` Until Target Runtime Verified)
- Native macOS `.dmg` bundle signing/launch remains **`NOT RUN`** on Windows; interactive WebGL/desktop T3 visual inspection remains **`NOT RUN`** until executed in real browser/GUI.
