# 3,000-Scenario Verification Matrix (`P10`)

- **Commit:** `6ecaecf7d18ed461c9fc81f54e26d05a1b775a02`
- **Total Scenarios Executed:** `3000` (`PASSED=3000`, `FAILED=0`, `NOT_RUN=0`)

## Breakdown by Family

| Family | Total | Passed | Failed | Not Run | Tier / Environments |
| --- | ---: | ---: | ---: | ---: | --- |
| `F01_INSTALL` | 300 | 300 | 0 | 0 | `python-offline-t1:259, static-t0:41` |
| `F02_ROUTER` | 300 | 300 | 0 | 0 | `python-offline-t1:300` |
| `F03_STRATEGY` | 300 | 300 | 0 | 0 | `python-offline-t1:300` |
| `F04_CATALOG` | 500 | 500 | 0 | 0 | `python-offline-t1:36, static-t0:464` |
| `F05_GAPS` | 250 | 250 | 0 | 0 | `python-offline-t1:250` |
| `F06_SPATIAL` | 450 | 450 | 0 | 0 | `python-offline-t1:350, static-t0:100` |
| `F07_DESKTOP_SEC` | 300 | 300 | 0 | 0 | `python-offline-t1:300` |
| `F08_GATES_DONEPROOF` | 250 | 250 | 0 | 0 | `python-offline-t1:250` |
| `F09_DOMAIN_WEB` | 200 | 200 | 0 | 0 | `static-t0:200` |
| `F10_NATIVE_E2E` | 150 | 150 | 0 | 0 | `git-isolated-t1:50, python-offline-t1:50, qgis-4.2.3-t2:50` |

## Breakdown by Environment Tier (Strict Separation)

- `git-isolated-t1`: `50` scenarios
- `python-offline-t1`: `2095` scenarios
- `qgis-4.2.3-t2`: `50` scenarios
- `static-t0`: `805` scenarios

Full per-case machine trace (`test_id, family, requirement_id, risk, fixture, oracle, environment, expected, actual, status, evidence, commit`): [tests/scenario_registry.json](../../tests/scenario_registry.json).
