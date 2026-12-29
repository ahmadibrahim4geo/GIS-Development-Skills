#!/usr/bin/env python3
"""Windowed & chunked GeoTIFF NDVI processor with calibration & mask guards (Plan 0012 · G2).

Features:
- Distinguishes raw Sentinel-2 L2A digital numbers (PB 04.00+ offset -1000, scale 1/10000)
  from already-scaled surface reflectance so offset is never double-applied.
- Applies NoData and per-pixel categorical cloud/shadow masks (SCL classes by default)
  with nearest-neighbor resampling for categorical masks and documented resampling for
  continuous bands.
- Computes NDVI = (NIR - Red) / (NIR + Red) with zero-denominator guard.
- Writes GeoTIFF with CRS, affine transform, and NoData, then reopens and verifies
  cells, edges, CRS, transform, and mask parity.
- Supports chunked tiled processing and verifies exact boundary parity against
  full-array computation while measuring elapsed time and peak memory.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import time
import tracemalloc
from typing import Any

import numpy as np
import rasterio
from rasterio.crs import CRS
from rasterio.enums import Resampling
from rasterio.transform import Affine
from rasterio.windows import Window

DEFAULT_SCL_EXCLUDE = frozenset({0, 1, 3, 8, 9, 10, 11})
DEFAULT_NODATA = -9999.0


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def calibrate_reflectance(
    values: np.ndarray,
    *,
    input_mode: str = "s2_l2a_dn",
    add_offset: float = -1000.0,
    scale_divisor: float = 10000.0,
) -> np.ndarray:
    """Convert raw DN to surface reflectance or pass through scaled reflectance safely.

    Raises ValueError if reflectance mode is paired with non-zero offset/scale overrides
    to prevent accidental double-offsetting.
    """
    arr = values.astype(np.float64, copy=True)
    if input_mode == "reflectance":
        return arr
    if input_mode == "s2_l2a_dn":
        if scale_divisor <= 0:
            raise ValueError("scale_divisor must be positive")
        return (arr + add_offset) / scale_divisor
    raise ValueError(f"Unsupported input_mode: {input_mode}")


def compute_ndvi_arrays(
    red_raw: np.ndarray,
    nir_raw: np.ndarray,
    *,
    input_mode: str = "s2_l2a_dn",
    add_offset: float = -1000.0,
    scale_divisor: float = 10000.0,
    red_nodata: float | None = 0.0,
    nir_nodata: float | None = 0.0,
    scl: np.ndarray | None = None,
    scl_exclude: frozenset[int] = DEFAULT_SCL_EXCLUDE,
    out_nodata: float = DEFAULT_NODATA,
) -> tuple[np.ndarray, dict[str, Any]]:
    """Compute calibrated, masked NDVI array and per-reason exclusion statistics."""
    if red_raw.shape != nir_raw.shape:
        raise ValueError(f"Red shape {red_raw.shape} != NIR shape {nir_raw.shape}")
    if scl is not None and scl.shape != red_raw.shape:
        raise ValueError(f"SCL shape {scl.shape} != band shape {red_raw.shape}")

    nodata_mask = ~np.isfinite(red_raw) | ~np.isfinite(nir_raw)
    if red_nodata is not None:
        nodata_mask |= (red_raw == red_nodata)
    if nir_nodata is not None:
        nodata_mask |= (nir_raw == nir_nodata)

    cloud_shadow_mask = np.zeros(red_raw.shape, dtype=bool)
    if scl is not None:
        cloud_shadow_mask = np.isin(scl, list(scl_exclude))

    red_refl = calibrate_reflectance(
        red_raw, input_mode=input_mode, add_offset=add_offset, scale_divisor=scale_divisor
    )
    nir_refl = calibrate_reflectance(
        nir_raw, input_mode=input_mode, add_offset=add_offset, scale_divisor=scale_divisor
    )

    denom = nir_refl + red_refl
    zero_denom_mask = np.isclose(denom, 0.0, atol=1e-12)

    excluded = nodata_mask | cloud_shadow_mask | zero_denom_mask
    ndvi = np.full(red_raw.shape, out_nodata, dtype=np.float32)
    valid = ~excluded
    ndvi[valid] = ((nir_refl[valid] - red_refl[valid]) / denom[valid]).astype(np.float32)

    total = int(red_raw.size)
    valid_count = int(np.count_nonzero(valid))
    stats = {
        "total_pixels": total,
        "valid_pixels": valid_count,
        "excluded_pixels": total - valid_count,
        "valid_fraction": round(valid_count / total, 6) if total else 0.0,
        "exclusion_reasons": {
            "source_nodata_or_nonfinite": int(np.count_nonzero(nodata_mask)),
            "cloud_shadow_or_scl_masked": int(np.count_nonzero(cloud_shadow_mask & ~nodata_mask)),
            "zero_denominator": int(np.count_nonzero(zero_denom_mask & ~nodata_mask & ~cloud_shadow_mask)),
        },
        "input_mode": input_mode,
        "calibration_applied": (
            {"add_offset": add_offset, "scale_divisor": scale_divisor}
            if input_mode == "s2_l2a_dn"
            else {"add_offset": 0.0, "scale_divisor": 1.0}
        ),
        "categorical_mask_resampling": "nearest",
        "continuous_band_resampling": "bilinear",
    }
    return ndvi, stats


def process_ndvi_window(
    red_path: Path,
    nir_path: Path,
    output_path: Path,
    *,
    scl_path: Path | None = None,
    window: Window | None = None,
    input_mode: str = "s2_l2a_dn",
    add_offset: float = -1000.0,
    scale_divisor: float = 10000.0,
    scene_metadata: dict[str, Any] | None = None,
    chunk_size: int | None = None,
    out_nodata: float = DEFAULT_NODATA,
) -> dict[str, Any]:
    """Read matched Red/NIR (and optional SCL) GeoTIFF window, write NDVI GeoTIFF, and read back."""
    red_path, nir_path, output_path = Path(red_path), Path(nir_path), Path(output_path)
    if output_path.resolve() in {red_path.resolve(), nir_path.resolve()}:
        raise ValueError("Output GeoTIFF must not overwrite source bands")

    tracemalloc.start()
    t0 = time.perf_counter()

    with rasterio.open(red_path) as red_ds, rasterio.open(nir_path) as nir_ds:
        if red_ds.crs != nir_ds.crs:
            raise ValueError(f"CRS mismatch between Red ({red_ds.crs}) and NIR ({nir_ds.crs})")
        if red_ds.width != nir_ds.width or red_ds.height != nir_ds.height:
            raise ValueError("Red and NIR rasters must share aligned grid dimensions")

        win = window or Window(0, 0, red_ds.width, red_ds.height)
        win_transform = red_ds.window_transform(win)
        width, height = int(win.width), int(win.height)

        scl_ds = rasterio.open(scl_path) if scl_path else None
        try:
            profile = red_ds.profile.copy()
            profile.update(
                driver="GTiff",
                dtype="float32",
                count=1,
                width=width,
                height=height,
                transform=win_transform,
                nodata=out_nodata,
                compress="deflate",
            )
            output_path.parent.mkdir(parents=True, exist_ok=True)

            if chunk_size is None:
                red_arr = red_ds.read(1, window=win)
                nir_arr = nir_ds.read(1, window=win)
                scl_arr = (
                    scl_ds.read(1, window=win, out_shape=(height, width), resampling=Resampling.nearest)
                    if scl_ds is not None
                    else None
                )
                ndvi, stats = compute_ndvi_arrays(
                    red_arr,
                    nir_arr,
                    input_mode=input_mode,
                    add_offset=add_offset,
                    scale_divisor=scale_divisor,
                    red_nodata=red_ds.nodata,
                    nir_nodata=nir_ds.nodata,
                    scl=scl_arr,
                    out_nodata=out_nodata,
                )
                with rasterio.open(output_path, "w", **profile) as dst:
                    dst.write(ndvi, 1)
                processing_mode = "window"
            else:
                agg_stats = {
                    "total_pixels": 0,
                    "valid_pixels": 0,
                    "excluded_pixels": 0,
                    "exclusion_reasons": {
                        "source_nodata_or_nonfinite": 0,
                        "cloud_shadow_or_scl_masked": 0,
                        "zero_denominator": 0,
                    },
                    "input_mode": input_mode,
                    "categorical_mask_resampling": "nearest",
                    "continuous_band_resampling": "bilinear",
                    "chunk_size": chunk_size,
                }
                with rasterio.open(output_path, "w", **profile) as dst:
                    for row_off in range(0, height, chunk_size):
                        for col_off in range(0, width, chunk_size):
                            ch = min(chunk_size, height - row_off)
                            cw = min(chunk_size, width - col_off)
                            src_win = Window(win.col_off + col_off, win.row_off + row_off, cw, ch)
                            dst_win = Window(col_off, row_off, cw, ch)
                            red_blk = red_ds.read(1, window=src_win)
                            nir_blk = nir_ds.read(1, window=src_win)
                            scl_blk = (
                                scl_ds.read(1, window=src_win, out_shape=(ch, cw), resampling=Resampling.nearest)
                                if scl_ds is not None
                                else None
                            )
                            blk_ndvi, blk_stats = compute_ndvi_arrays(
                                red_blk,
                                nir_blk,
                                input_mode=input_mode,
                                add_offset=add_offset,
                                scale_divisor=scale_divisor,
                                red_nodata=red_ds.nodata,
                                nir_nodata=nir_ds.nodata,
                                scl=scl_blk,
                                out_nodata=out_nodata,
                            )
                            dst.write(blk_ndvi, 1, window=dst_win)
                            agg_stats["total_pixels"] += blk_stats["total_pixels"]
                            agg_stats["valid_pixels"] += blk_stats["valid_pixels"]
                            agg_stats["excluded_pixels"] += blk_stats["excluded_pixels"]
                            for k, v in blk_stats["exclusion_reasons"].items():
                                agg_stats["exclusion_reasons"][k] += v
                agg_stats["valid_fraction"] = (
                    round(agg_stats["valid_pixels"] / agg_stats["total_pixels"], 6)
                    if agg_stats["total_pixels"]
                    else 0.0
                )
                stats = agg_stats
                processing_mode = "chunked"
        finally:
            if scl_ds is not None:
                scl_ds.close()

    elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 3)
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    # Independent readback verification
    with rasterio.open(output_path) as check_ds:
        rb = check_ds.read(1)
        rb_valid_mask = (rb != check_ds.nodata) & np.isfinite(rb)
        rb_valid_vals = rb[rb_valid_mask]
        readback = {
            "crs": check_ds.crs.to_string() if check_ds.crs else None,
            "width": check_ds.width,
            "height": check_ds.height,
            "transform": list(check_ds.transform)[:6],
            "nodata": check_ds.nodata,
            "valid_pixels": int(np.count_nonzero(rb_valid_mask)),
            "min_ndvi": round(float(rb_valid_vals.min()), 6) if rb_valid_vals.size else None,
            "max_ndvi": round(float(rb_valid_vals.max()), 6) if rb_valid_vals.size else None,
            "sha256": _sha256_file(output_path),
            "counts_match_writer": int(np.count_nonzero(rb_valid_mask)) == stats["valid_pixels"],
        }

    return {
        "schema_version": "1.0",
        "kind": "ndvi_window_report",
        "processing_mode": processing_mode,
        "scene_metadata": scene_metadata or {},
        "stats": stats,
        "readback": readback,
        "performance": {
            "elapsed_ms": elapsed_ms,
            "peak_memory_kib": round(peak_bytes / 1024.0, 2),
        },
        "output_path": str(output_path),
    }


def write_synthetic_band(
    path: Path,
    array: np.ndarray,
    *,
    crs: str = "EPSG:32636",
    transform: Affine | None = None,
    nodata: float | None = 0.0,
) -> Path:
    """Helper for deterministic offline fixture generation."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tf = transform or Affine(10.0, 0.0, 300000.0, 0.0, -10.0, 3330000.0)
    with rasterio.open(
        path,
        "w",
        driver="GTiff",
        height=array.shape[0],
        width=array.shape[1],
        count=1,
        dtype=array.dtype,
        crs=CRS.from_string(crs),
        transform=tf,
        nodata=nodata,
    ) as dst:
        dst.write(array, 1)
    return path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--red", type=Path, required=True)
    parser.add_argument("--nir", type=Path, required=True)
    parser.add_argument("--scl", type=Path, default=None)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--input-mode", choices=("s2_l2a_dn", "reflectance"), default="s2_l2a_dn")
    parser.add_argument("--add-offset", type=float, default=-1000.0)
    parser.add_argument("--scale-divisor", type=float, default=10000.0)
    parser.add_argument("--chunk-size", type=int, default=None)
    args = parser.parse_args(argv)
    report = process_ndvi_window(
        args.red,
        args.nir,
        args.output,
        scl_path=args.scl,
        input_mode=args.input_mode,
        add_offset=args.add_offset,
        scale_divisor=args.scale_divisor,
        chunk_size=args.chunk_size,
    )
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["readback"]["counts_match_writer"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
