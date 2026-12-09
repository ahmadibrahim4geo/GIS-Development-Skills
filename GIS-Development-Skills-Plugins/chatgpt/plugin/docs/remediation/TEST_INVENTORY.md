# P00 Baseline Test Inventory & Gap Analysis

**Pinned baseline commit:** `6ecaecf7d18ed461c9fc81f54e26d05a1b775a02`
**Observed runnable baseline test files:** `100` (`96` root Python `tests/test_*.py`, `1` mobile Python `tests/mobile-gis/test_mobile_contracts.py`, `2` Node `.test.mjs`, `2` `plugin-system/tests/test_*.py` minus 2 root `load_tests` wrapper adapters counted in the 96 root files -> 100 files total)

---

## 1. Executed Test Suites Summary

| Runner / Scope | Test files | Cases executed | Passed | Skipped | Errors/Failed | Evidence Tier | Notes |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `unittest discover -s tests` | 96 root `.py` (incl. 2 wrappers to `plugin-system/tests`) | 622 | 619 | 1 | **2 ERROR** | T0/T1 | Symlink test skipped without Admin/DevMode; 2 `git` calls fail on Windows (`F-14`) |
| `unittest discover -s plugin-system/tests` | 2 `.py` | 23 | 23 | 0 | 0 | T0/T1 | Also wrapped in root discovery (`test_p09_platform_adapters.py`, `test_plugin_lifecycle.py`) |
| `node --test tests/web-gis/*.test.mjs` | 2 `.test.mjs` | 7 | 7 | 0 | 0 | T0/T1 | Web GIS + animation showcase contracts |
| `unittest tests/mobile-gis/test_mobile_contracts.py` | 1 `.py` | 10 | 10 | 0 | 0 | T0/T1 | Offline mobile contract checks |
| **Unique executed baseline** | **100 files** | **639 test defs** (622+7+10 unique) | **636** | **1** | **2** | **T0/T1 only** | Static/offline checks pass mostly; **zero live T2/T3/T4 or agent behavioral runs in baseline** |

---

## 2. Per-File Test Definition Count (`639` total definitions)

- `plugin-system/tests/test_p09_platform_adapters.py`: `13` (wrapped by `tests/test_p09_platform_adapters.py`)
- `plugin-system/tests/test_plugin_lifecycle.py`: `10` (wrapped by `tests/test_plugin_lifecycle.py`)
- `tests/mobile-gis/test_mobile_contracts.py`: `10`
- `tests/web-gis/anim_showcase_contract.test.mjs`: `1`
- `tests/web-gis/web_gis_contract.test.mjs`: `6`
- `tests/test_aaref_policy_and_reasoning.py`: `8`
- `tests/test_api_catalog.py`: `10`
- `tests/test_archify_integration.py`: `6`
- `tests/test_architecture_fitness.py`: `2`
- `tests/test_architecture_intent.py`: `19`
- `tests/test_automated_geospatial_research.py`: `3`
- `tests/test_cartography_device_context.py`: `7`
- `tests/test_catalog.py`: `9`
- `tests/test_catalog_validator_failures.py`: `9`
- `tests/test_clean_room_reference_skill.py`: `3`
- `tests/test_code_discovery.py`: `23`
- `tests/test_contextual_routing.py`: `6`
- `tests/test_crs_catalog.py`: `7`
- `tests/test_data_repository_catalog.py`: `7`
- `tests/test_development_journal.py`: `9`
- `tests/test_discoverability.py`: `3`
- `tests/test_doneproof.py`: `14`
- `tests/test_earth_view_reference.py`: `4`
- `tests/test_engine_architecture_migration.py`: `3`
- `tests/test_engine_compatibility.py`: `2`
- `tests/test_engine_profiles.py`: `3`
- `tests/test_engine_selection.py`: `5`
- `tests/test_engineering_workflow.py`: `4`
- `tests/test_esri_python_env.py`: `6`
- `tests/test_evidence_contract.py`: `6`
- `tests/test_evidence_tiers.py`: `4`
- `tests/test_free_first_presentation.py`: `6`
- `tests/test_geocoding_example.py`: `6`
- `tests/test_gis_fixtures.py`: `3`
- `tests/test_gis_mobile_application.py`: `12`
- `tests/test_gis_mobile_device_evidence.py`: `8`
- `tests/test_gis_pathway_behavior.py`: `2`
- `tests/test_gis_software_source_registry.py`: `6`
- `tests/test_gis_ui_quality_four_skills.py`: `16`
- `tests/test_gishub_software.py`: `5`
- `tests/test_git_repository_delivery.py`: `2` (**ERROR at baseline: `F-14`**)
- `tests/test_global_mapper_references.py`: `5`
- `tests/test_goal_first_workflow_cli.py`: `5`
- `tests/test_golden_qgis_coordinate_audit.py`: `10`
- `tests/test_google_earth_blog_reference.py`: `5`
- `tests/test_home_redesign.py`: `5`
- `tests/test_how_to_use.py`: `4`
- `tests/test_icon_manager.py`: `7`
- `tests/test_impeccable_udies.py`: `4`
- `tests/test_intent_orchestrator.py`: `16`
- `tests/test_interactive_hub.py`: `6`
- `tests/test_kml_kmz_contract.py`: `8`
- `tests/test_kml_license_review.py`: `2`
- `tests/test_kml_preservation.py`: `5`
- `tests/test_kml_style_preservation.py`: `8`
- `tests/test_landing_page.py`: `12`
- `tests/test_license_audit.py`: `4`
- `tests/test_manifest_and_metadata.py`: `3`
- `tests/test_mcp_tool_router.py`: `8`
- `tests/test_mobile_gis_expansion.py`: `5`
- `tests/test_owner_case_studies.py`: `5`
- `tests/test_p03_knowledge_base.py`: `9`
- `tests/test_p07_source_reuse_and_examples.py`: `5`
- `tests/test_p08_repo_integration.py`: `4`
- `tests/test_p10_comprehensive_matrix.py`: `7` (**ERROR in 1 subtest at baseline: `F-14`**)
- `tests/test_production_examples.py`: `5`
- `tests/test_project_governance.py`: `15`
- `tests/test_project_readiness.py`: `10`
- `tests/test_project_wizard_behavior.py`: `1`
- `tests/test_project_wizard_integration.py`: `4`
- `tests/test_qgis_engine_integration.py`: `3`
- `tests/test_readme_layout.py`: `2`
- `tests/test_release_readiness_contract.py`: `10`
- `tests/test_remote_sensing_indices.py`: `24`
- `tests/test_repository_internal_links.py`: `1`
- `tests/test_repository_orchestration_contract.py`: `5`
- `tests/test_security_guardian.py`: `11`
- `tests/test_security_pay_com.py`: `2`
- `tests/test_security_performance.py`: `2`
- `tests/test_service_monitor.py`: `3`
- `tests/test_skill_activation_evidence.py`: `6`
- `tests/test_skill_distribution.py`: `6`
- `tests/test_skill_flow_audit.py`: `4`
- `tests/test_skill_intake.py`: `4`
- `tests/test_skill_pack.py`: `5`
- `tests/test_skill_readiness.py`: `4`
- `tests/test_stac_offline.py`: `5`
- `tests/test_system_capabilities_permissions.py`: `6`
- `tests/test_terrain_slope.py`: `6`
- `tests/test_test_runs.py`: `4`
- `tests/test_toolchain_discovery.py`: `13`
- `tests/test_urban_design_competency.py`: `9`
- `tests/test_visual_assets.py`: `14`
- `tests/test_web_gis_expansion.py`: `3`
- `tests/test_web_guidance.py`: `3`
- `tests/test_website_runtime_integrity.py`: `2`
- `tests/test_workflow_event_policy.py`: `2`
- `tests/test_world_gazetteer.py`: `5`

*(Plus static agent benchmark fixtures: `tests/agent_behavior/pilot_cases.json` = `8` prompts, `tests/agent_behavior/holdout_cases.json` = `6` prompts; no live LLM agent execution ran at baseline prior to P00.)*

---

## 3. Target Expansion Mapping (`639 -> 3,000` Unique Scenarios in P10)

| Family | Baseline est. | Target unique scenarios | Key baseline gaps |
| --- | ---: | ---: | --- |
| 1. Intent, routing, approval, existing-project preservation | ~80 | 350 | Missing single-gate vs multi-revision checks, thin dialect/colloquial coverage, no preflight route precedence matrix |
| 2. Strategy, discovery, catalog, architecture, license | ~75 | 350 | Library bias unflagged in comparator tests, missing role-gated negative checks, incomplete base-app license/fork tests |
| 3. Install, packaging, plugin parity, upgrades/rollback | ~35 | 300 | No isolated Path A/B/C install probe, Unicode/spaces/read-only/stale-install checks, or anchor enforcement tests |
| 4. Skill graph, references, schema, CLI contracts | ~55 | 250 | No cross-skill anchor check, prose count contradiction test, or frontmatter completeness negative cases |
| 5. Desktop/CAD/3D and UI command/data flow | ~45 | 400 | Missing pre-code `ENGINE_DECISION.md` + `SPIKE_REPORT.md` gate tests, command/trace/undo negative cases |
| 6. ArcGIS Pro/ArcMap and QGIS | ~25 | 300 | Native QGIS host tests (`QGIS 4.2.3`) and ArcMap->Pro migration edge cases largely unexercised |
| 7. Web/mobile/RTL/accessibility | ~75 | 250 | Thin live RTL/WCAG/responsive failure fixtures and offline tile fallback tests |
| 8. GIS processing/CRS/RS/terrain/cartography | ~70 | 400 | Need comprehensive deterministic numerical/CRS/datum/NoData/McFeeters-vs-Gao/topology/label edge-case scenarios |
| 9. API/data discovery/MCP/security and resilience | ~90 | 250 | Need XXE (`B314`), traversal, forged approval, prompt injection, offline quota/retry/rollback scenarios |
| 10. End-to-end agent evaluations and release regression | ~15 | 150 | No isolated multi-model/benchmark trace & rubric harness at baseline |
| *(Cross-cutting meta / website / assets / CI / docs)* | ~74 | *(Distributed above)* | Consolidated cleanly into families above in P10 manifest |
| **Total** | **639** | **3,000** | Tracked with `test_id, family, requirement_id, risk, fixture, oracle, environment, expected, actual, status, evidence, commit` |
