---
name: clean-room-reference-implementation
description: Analyze permitted reference behavior and independently build/test interoperable GIS functionality using provenance and evidence gates.
license: MIT
---

# Clean-Room Reference Implementation — GIS Development Skills


**Free-first licensing:** [policy and commercial exceptions](../../references/free-first-policy.md).

## Purpose
Reproduce observable functionality and interoperable data behavior of reference software using independently authored code, without copying protected source, assets, credentials, or restricted services.

## Roles and separation
1. **Reference observer**: exercise permitted public UI, record inputs/outputs, versions, screenshots where authorized, and reproducible steps. Do not inspect disassembly, proprietary source, or bypass protections.
2. **Specification reviewer**: convert observations and public standards into implementation-neutral requirements, with provenance and legal review flags.
3. **Independent implementer**: receive only approved specifications and public standards; implement with original code and properly licensed dependencies.
4. **Verification agent**: run the same test cases against both products where permitted, record deviations, regressions, and reproducible evidence.
5. **Security/licensing gate**: review permissions, asset licensing, privacy, API terms, and third-party notices before release.

Strict clean-room claims require enforceable team/context separation and documented information barriers. AI agents sharing the same context are **not** a strict clean room; describe that as reference-driven independent implementation instead.

## Authorized Provider Boundaries (`ACT-RE-01`)

When optional local inspection tools (`craft-anything-cli` / `rea-agents`) are present on host PATH, run read-only diagnostics (`capabilities`, `doctor`, `triage`, static inspection) exclusively against **user-owned repositories, audited open-source code, or synthetic fixtures** with documented evidence in [provider-verification-log.md](../../references/software-engineering/provider-verification-log.md). Refuse requests to bypass licensing/DRM, inspect unauthorized binaries, extract credentials, or copy proprietary UI assets/icons.

## Workflow
INTENT -> reference inventory -> allowed observation -> behavior specification -> provenance/license gate -> independent design -> implementation -> unit/integration/UI tests -> reference parity matrix -> evidence-based acceptance -> release.

Each requirement: ID, reference product/version, feature, setup, steps, expected observable behavior, edge cases, input fixtures, output format, public documentation, restrictions, implementer handoff, tests, observed result, confidence, status.

Never mark a feature DONE based solely on UI presence, mock/fake engine, code review, or green CI. For desktop globe commands require native Windows + WebView2/GPU execution evidence; otherwise mark NOT VERIFIED.

## First ZEarth pilot
Use Google Earth Pro as a functional reference, not a source of code or imagery. Start with Placemark create/edit/delete, folder persistence, KML/KMZ round-trip, camera navigation, and grid toggles. Follow with sunlight, search, layers, and interoperability. Respect Google trademarks and data/service licensing.

Example acceptance for placemark: create WGS84 point with name, description and icon; save KML; close and reopen project; import saved KML; verify coordinates, styling where supported, tree state and visibility. Record unsupported features explicitly.

## Integration
Route through existing GIS intent router, security and MCP capability authorization, KML/KMZ, UI command audit, desktop end-to-end tests and GIS data-flow diagnostics. MCP capability discovery is not permission; require explicit authorization for side effects. Do not silently replace existing skills.

## ZEarth twelve-role reference lab example

The [ZEarth reference lab](https://github.com/ahmadibrahim4geo/Z-EARTH/tree/main/docs/google-earth-reference) contains eight **reference-analysis workstreams** R01–R08 and four **implementation audits** Z01–Z04. The manifest, distinct reports and 30-feature comparison are auditable. Upstream Z-EARTH's `reference_lab_audit.py` runner checks each role's source-evidence contract; GitHub Actions runs twelve read-only role jobs and retains their reports.

**Evidence boundary:** these are deterministic auditors and role-specific authored analyses, **not independent LLM agents** or a real Windows comparison. An external agent host may dispatch the roles individually using the manifest, subject to scoped tool access, provenance, review and licensing.

Example:
```bash
python scripts/reference_lab_audit.py --all --out-dir reference-evidence
node --test tests/cloud-layer.test.cjs
```

## Release gates
- Provenance and licensing checked
- Original code and approved dependencies
- Reproducible fixtures and negative cases
- Native UI evidence where required
- No regression in KML round-trip or project save/open
- README/index and changelog describe only verified work

## OSS Base Precondition & Proprietary vs OSS Decision Table

**Mandatory Precondition (`P06`):** Before initiating clean-room UI/workflow engineering (`build-new` / `embed-engine` with `reference-inspired-ui`), verify `ENGINE_DECISION.md` (`scripts/check_engine_decision.py`) has explicitly checked audited OSS **Base Applications** (`qgis-qgis`, `openjump-gis-openjump`, `cloudcompare-cloudcompare`, `osgeo-grass`, `saga-gis-saga-gis`, `kde-marble`). Never invent clean-room rewrites solely out of library bias when a compatible OSS Base Application fits cleanly!

| Reference Software Ownership | Can Fork Directly? | Authorized Engineering Route | Forbidden Actions |
| --- | --- | --- | --- |
| **Proprietary Closed-Source** (`ArcGIS Pro`, `Google Earth Pro`, `Global Mapper`, `ENVI`) | **No** (closed source / vendor EULA) | Clean-Room behavioral specification -> original OSS UI shell (`Qt6`/`WPF`/`MapLibre`/`Cesium`) OR `fork-extend` on an OSS Base App (`QGIS`) styled to clean workflows | Never decompile proprietary DLLs, copy `.daml`, steal vendor icons, or infringe trademarks |
| **Permissive OSS Base** (`MIT` / `BSD` / `Apache-2.0`, e.g., `Potree`, `OpenLayers`) | **Yes** | Fork, embed, or compose directly preserving original copyright & license notice (`permissive-keep-notice`) | Never strip attribution notices or claim upstream authorship |
| **Weak-Copyleft OSS Base** (`LGPL-2.1` / `EPL`, e.g., `Marble`, `SAGA API`, `OCCT`) | **Yes** | Dynamic shared linkage or module-boundary reuse keeping library source obligations intact | Never static-link closed blobs over LGPL without relinking/source provisions |
| **Strong-Copyleft OSS Base** (`GPL-2.0+` / `GPL-3.0`, e.g., `QGIS`, `CloudCompare`, `OpenJUMP`, `GRASS`) | **Yes (under GPL)** | `fork-extend` desktop app distributed under matching GPL (`FORK_CHARTER.md`), **or** invoke upstream CLI via out-of-process `worker-service` boundary | Never embed GPL source inside proprietary closed-source binaries or relicense to MIT |
