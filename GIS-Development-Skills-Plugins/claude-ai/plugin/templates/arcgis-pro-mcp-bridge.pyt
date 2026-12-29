# -*- coding: utf-8 -*-
"""Clean-Room MIT ArcGIS Pro Dual-Mode Python Toolbox (.pyt) + Local MCP Bridge.

Targets ArcGIS Pro 3.0-3.8 (arcgispro-py3) without copying external code.

Architecture:
1. Pure-Python T1-testable safety & planning core (works offline without arcpy):
   - Loopback-only host validation (127.0.0.1 / localhost only; rejects 0.0.0.0).
   - Dual-Key Safety Gate: requires BOTH server-level checkbox (allow_writes=True)
     AND per-call confirmation (confirm=True) for any write/GP execution.
   - Non-destructive output guard (refuses overwriting source datasets).
   - Arbitrary ArcPy code evaluation (execute_arcpy_code) is strictly disabled.
2. Deterministic Tool Parity:
   - Exposes standard geoprocessing tools (InspectLayerMetadata, SafeCopyFeatures)
     alongside StartLocalMcpBridge so critical ETL runs deterministically even
     when MCP is not active.
3. Optional lazy-imported MCP HTTP bridge (uvicorn + starlette) bound strictly to
   127.0.0.1; never imported at module load time so ArcGIS Pro startup stays clean.
"""

from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
from typing import Any

LOOPBACK_HOSTS = frozenset({"127.0.0.1", "localhost", "::1"})
DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 8765


class BridgeSafetyPolicy:
    """Enforces loopback binding, Dual-Key confirmation, and no raw source mutation."""

    def __init__(
        self,
        host: str = DEFAULT_HOST,
        port: int = DEFAULT_PORT,
        allow_writes_checkbox: bool = False,
        allow_arbitrary_arcpy_eval: bool = False,
    ) -> None:
        self.host = host
        self.port = port
        self.allow_writes_checkbox = allow_writes_checkbox
        self.allow_arbitrary_arcpy_eval = allow_arbitrary_arcpy_eval

    def validate(self) -> None:
        if self.host not in LOOPBACK_HOSTS:
            raise ValueError(f"Refusing non-loopback MCP bind host: {self.host!r} (use 127.0.0.1)")
        if not (1024 <= int(self.port) <= 65535):
            raise ValueError(f"Port must be an unprivileged TCP port (1024-65535), got {self.port}")
        if self.allow_arbitrary_arcpy_eval:
            raise ValueError("Arbitrary ArcPy evaluation (execute_arcpy_code) is disabled by policy")

    def check_write_gate(self, *, confirm: bool, dry_run: bool = True) -> dict[str, Any]:
        """Verify Dual-Key Safety Gate before mutating or creating outputs."""
        if dry_run:
            return {"permitted": True, "mode": "dry_run", "reason": "Dry-run preview performs zero writes."}
        if not self.allow_writes_checkbox:
            return {
                "permitted": False,
                "mode": "blocked",
                "reason": "Dual-Key Gate blocked: server checkbox allow_writes_checkbox is False.",
            }
        if confirm is not True:
            return {
                "permitted": False,
                "mode": "blocked",
                "reason": "Dual-Key Gate blocked: per-call confirm=True is required for writes.",
            }
        return {"permitted": True, "mode": "execute_write", "reason": "Dual-Key Gate satisfied."}


def validate_non_destructive_paths(source_path: str, target_path: str) -> tuple[Path, Path]:
    """Ensure target output never overwrites the original source dataset."""
    src = Path(source_path).resolve()
    dst = Path(target_path).resolve()
    if src == dst:
        raise ValueError("Refusing destructive overwrite: output path equals source path")
    return src, dst


def build_run_receipt(
    *,
    tool_name: str,
    parameters: dict[str, Any],
    mode: str,
    status: str,
    notes: list[str] | None = None,
) -> dict[str, Any]:
    """Emit a deterministic JSON run receipt without secrets."""
    payload_bytes = json.dumps(parameters, sort_keys=True, ensure_ascii=False).encode("utf-8")
    return {
        "schema_version": "1.0",
        "kind": "arcpy_run_receipt",
        "tool_name": tool_name,
        "timestamp_utc": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "mode": mode,
        "status": status,
        "parameters_sha256": hashlib.sha256(payload_bytes).hexdigest(),
        "notes": notes or [],
    }


def build_mcp_tool_manifest(policy: BridgeSafetyPolicy) -> dict[str, Any]:
    """Return the advertised MCP tool manifest for the local bridge (never includes arcpy eval)."""
    policy.validate()
    return {
        "schema_version": "1.0",
        "bind_url": f"http://{policy.host}:{policy.port}/mcp",
        "dual_key_writes_enabled": policy.allow_writes_checkbox,
        "arbitrary_arcpy_eval_enabled": False,
        "tools": [
            {
                "name": "inspect_layer_metadata",
                "capability": "arcgis.pro.session.inspect",
                "side_effects": ["read"],
                "deterministic_pyt_parity": "InspectLayerMetadata",
            },
            {
                "name": "safe_copy_features",
                "capability": "arcgis.pro.gp.execute",
                "side_effects": ["execute", "write"],
                "requires_confirm_param": True,
                "default_dry_run": True,
                "deterministic_pyt_parity": "SafeCopyFeatures",
            },
        ],
    }


def _create_optional_starlette_app(policy: BridgeSafetyPolicy):
    """Lazy-import Starlette only when the user explicitly starts the local MCP server."""
    policy.validate()
    from starlette.applications import Starlette  # type: ignore
    from starlette.responses import JSONResponse  # type: ignore
    from starlette.routing import Route  # type: ignore

    async def health(_request):
        return JSONResponse({"status": "ok", "bind": f"{policy.host}:{policy.port}", "writes_enabled": policy.allow_writes_checkbox})

    async def manifest(_request):
        return JSONResponse(build_mcp_tool_manifest(policy))

    return Starlette(routes=[Route("/health", health), Route("/mcp/manifest", manifest)])


class Toolbox:
    """ArcGIS Pro Python Toolbox with Deterministic Tool Parity + Optional Local MCP Bridge."""

    def __init__(self) -> None:
        self.label = "GIS Development Skills Safe MCP & ETL Toolbox"
        self.alias = "gis_skills_mcp_bridge"
        self.tools = [InspectLayerMetadata, SafeCopyFeatures, StartLocalMcpBridge]


class InspectLayerMetadata:
    """Read-only deterministic tool inspecting feature count, CRS, and schema."""

    def __init__(self) -> None:
        self.label = "Inspect Layer Metadata (Read-Only)"
        self.description = "Inspect spatial reference, geometry type, feature count, and fields without mutating source data."
        self.canRunInBackground = False

    def getParameterInfo(self):
        import arcpy  # type: ignore

        in_layer = arcpy.Parameter(
            displayName="Input Feature Layer or Dataset",
            name="in_layer",
            datatype="GPFeatureLayer",
            parameterType="Required",
            direction="Input",
        )
        out_json = arcpy.Parameter(
            displayName="Optional Metadata JSON Output",
            name="out_json",
            datatype="DEFile",
            parameterType="Optional",
            direction="Output",
        )
        return [in_layer, out_json]

    def execute(self, parameters, messages) -> None:
        import arcpy  # type: ignore

        source = parameters[0].valueAsText
        out_json = parameters[1].valueAsText
        desc = arcpy.Describe(source)
        sr = desc.spatialReference
        count = int(arcpy.management.GetCount(source)[0])
        fields = [{"name": f.name, "type": f.type, "nullable": f.isNullable} for f in arcpy.ListFields(source)]
        summary = {
            "source": source,
            "shape_type": getattr(desc, "shapeType", "Unknown"),
            "crs_name": sr.name if sr else "Unknown",
            "crs_wkid": sr.factoryCode if sr else None,
            "feature_count": count,
            "fields": fields,
        }
        messages.addMessage(json.dumps(summary, indent=2, ensure_ascii=False))
        if out_json:
            Path(out_json).write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


class SafeCopyFeatures:
    """Deterministic non-destructive feature copy with dry-run default & env snapshot/restore."""

    def __init__(self) -> None:
        self.label = "Safe Copy Features (Dry-Run Default)"
        self.description = "Copy features to a new output path without mutating inputs, preserving arcpy.env and emitting a run receipt."
        self.canRunInBackground = False

    def getParameterInfo(self):
        import arcpy  # type: ignore

        in_features = arcpy.Parameter(
            displayName="Input Features",
            name="in_features",
            datatype="GPFeatureLayer",
            parameterType="Required",
            direction="Input",
        )
        out_features = arcpy.Parameter(
            displayName="Output Feature Class (New Path)",
            name="out_features",
            datatype="DEFeatureClass",
            parameterType="Required",
            direction="Output",
        )
        dry_run = arcpy.Parameter(
            displayName="Dry Run (Preview Only — No Write)",
            name="dry_run",
            datatype="GPBoolean",
            parameterType="Optional",
            direction="Input",
        )
        dry_run.value = True
        confirm_write = arcpy.Parameter(
            displayName="Confirm Output Creation (Required when Dry Run is unchecked)",
            name="confirm_write",
            datatype="GPBoolean",
            parameterType="Optional",
            direction="Input",
        )
        confirm_write.value = False
        return [in_features, out_features, dry_run, confirm_write]

    def execute(self, parameters, messages) -> None:
        import arcpy  # type: ignore

        src_text = parameters[0].valueAsText
        dst_text = parameters[1].valueAsText
        is_dry_run = bool(parameters[2].value)
        confirmed = bool(parameters[3].value)

        validate_non_destructive_paths(src_text, dst_text)
        policy = BridgeSafetyPolicy(allow_writes_checkbox=True)
        gate = policy.check_write_gate(confirm=confirmed, dry_run=is_dry_run)
        if not gate["permitted"]:
            raise RuntimeError(gate["reason"])

        if is_dry_run:
            receipt = build_run_receipt(
                tool_name="SafeCopyFeatures",
                parameters={"in_features": src_text, "out_features": dst_text, "dry_run": True},
                mode="dry_run",
                status="NOT_RUN",
                notes=["Dry-run preview succeeded; uncheck Dry Run and check Confirm Output Creation to write."],
            )
            messages.addMessage(json.dumps(receipt, indent=2, ensure_ascii=False))
            return

        saved_overwrite = arcpy.env.overwriteOutput
        try:
            arcpy.env.overwriteOutput = False
            arcpy.management.CopyFeatures(src_text, dst_text)
            receipt = build_run_receipt(
                tool_name="SafeCopyFeatures",
                parameters={"in_features": src_text, "out_features": dst_text, "dry_run": False},
                mode="execute_write",
                status="PASS",
                notes=["Copy completed non-destructively; run scripts/gis_post_run_validator.py for T3 readback."],
            )
            messages.addMessage(json.dumps(receipt, indent=2, ensure_ascii=False))
        finally:
            arcpy.env.overwriteOutput = saved_overwrite


class StartLocalMcpBridge:
    """Opt-in local MCP server bound strictly to 127.0.0.1 with Dual-Key write gate."""

    def __init__(self) -> None:
        self.label = "Start Local MCP Bridge (127.0.0.1 Only)"
        self.description = "Start a localhost-only MCP manifest/bridge server with explicit Dual-Key write gating."
        self.canRunInBackground = False

    def getParameterInfo(self):
        import arcpy  # type: ignore

        port = arcpy.Parameter(
            displayName="Localhost Port (127.0.0.1)",
            name="port",
            datatype="GPLong",
            parameterType="Required",
            direction="Input",
        )
        port.value = DEFAULT_PORT
        allow_writes = arcpy.Parameter(
            displayName="Enable Dual-Key Writes (Server Checkbox)",
            name="allow_writes",
            datatype="GPBoolean",
            parameterType="Optional",
            direction="Input",
        )
        allow_writes.value = False
        return [port, allow_writes]

    def execute(self, parameters, messages) -> None:
        port = int(parameters[0].value)
        allow_writes = bool(parameters[1].value)
        policy = BridgeSafetyPolicy(host=DEFAULT_HOST, port=port, allow_writes_checkbox=allow_writes)
        policy.validate()
        import uvicorn  # type: ignore

        app = _create_optional_starlette_app(policy)
        messages.addMessage(f"Starting local MCP bridge on http://{policy.host}:{policy.port}/mcp (writes={allow_writes})")
        uvicorn.run(app, host=policy.host, port=policy.port)
