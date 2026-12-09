# Engine Decision Gate (`ENGINE_DECISION`)

```json
{
  "schema_version": "1.0",
  "decision_id": "DEC-YYYYMMDD-001",
  "goal": "<Specific user GIS outcome and delivery target>",
  "strategy": "fork-extend | embed-engine | extend-host | configure-host | compose-multi | build-new",
  "selected_candidates": [
    {
      "project_id": "<catalog project_id>",
      "role": "<base-application | compute-engine | 2d-renderer | 3d-globe | routing>",
      "license_spdx": "<verified SPDX e.g. GPL-3.0-or-later | MIT | LGPL-2.1>",
      "weighted_score": 0,
      "critical_features_supported": ["<feature-1>"],
      "critical_features_missing": []
    }
  ],
  "rejected_alternatives": [
    {
      "project_id": "<rejected candidate project_id>",
      "reason": "<Concrete disqualifier: license / missing critical feature / OS / architecture>"
    }
  ],
  "single_candidate_rationale": null,
  "critical_features": ["<feature-1>"],
  "base_apps_considered": {
    "checked_candidates": ["qgis-qgis"],
    "why_base_app_selected_or_unsuitable": "<Explicit reason base app was chosen or why an embedded/composed stack was required>"
  },
  "license_compatibility": {
    "policy": "oss-compatible",
    "compatible": true,
    "boundary": "source-fork-copyleft",
    "notes": "<Attribution / relinking / GPL source disclosure / subprocess isolation notes>"
  },
  "spike_report": {
    "status": "PASSED",
    "report_ref": "SPIKE_REPORT.md",
    "observed_tier": "T1"
  }
}
```
