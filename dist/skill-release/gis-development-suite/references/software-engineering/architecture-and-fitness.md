# Cross-Stack Architecture, Boundaries & Fitness Checks (`ENG-01..ENG-12`)

> Supporting technical guide for `skills/software-engineering-and-architecture/SKILL.md`. Preserves existing domain owners across GIS Desktop, Web, Mobile, Databases, and Pipelines without inventing parallel frameworks.

## 1. Boundary Separation Principles

1. **Delivery Shell vs Domain Logic vs Infrastructure Adapters:** Keep UI frameworks (React/HTML, Qt, WPF), domain math/rules (pure functions, CRS/geodesy, checkout totals), and side-effect adapters (HTTP gateways, SQLite/PostGIS, filesystem, native CLIs) cleanly decoupled via explicit typed contracts.
2. **Acyclic Dependency Graph:** Prohibit reverse imports from core domain layers back into presentation shells or test runners. Validate automatically in target projects:
   - Python: `seddonym/import-linter` (`4a2827d8`)
   - JS/TS: `sverweij/dependency-cruiser` (`2b1bb40e`)
   - JVM / `.NET`: `TNG/ArchUnit` (`be7e1d1e`) / `BenMorris/NetArchTest` (`a761f63b`)
   - Built-in offline check here: acyclic module graph + 1:1 profile/registry checks + contract boundaries.
3. **Contract-First Migrations (`deprecation-and-migration`):** Never break public schemas, REST payloads, CLI flags, or GIS file schemas silently; add additive backward-compatible fields (`schema_version`), deprecation notices, and clean rollback steps before retiring legacy keys.

## 2. Architecture Decision & Change Gate (`ENG-09..12`)

- Check `scripts/search_catalog.py` / `engine-capability-profiles.json` before authoring custom geospatial or UI stacks.
- Capture `L2+` architectural trade-offs concisely inside an ADR or Decision Capsule (alternates considered, hard constraints, security/license boundaries, verification plan).
- Avoid over-engineering simple `L1` tasks; follow [Karpathy Core Coding Discipline](../agent-reasoning/adaptive-controller.md#5-core-coding-discipline-karpathy-guidelines-synthesis-reference-only).
