#!/usr/bin/env python3
"""Object detection cross-tile deduplication & reliability evaluator (Plan 0012 · G5).

Operates cleanly on saved detection outputs without downloading model weights:
- Checks target-size vs imagery GSD resolution feasibility.
- Validates model provenance and geographic train/val/test split isolation (zero leakage).
- Transforms tile pixel boxes to image/map coordinates.
- Deduplicates cross-tile same-class overlapping detections by IoU with a full
  audit trail of every suppressed detection ID and suppression reason.
- Matches merged detections 1:1 against independent ground truth to compute per-class
  TP, FP, FN, Precision, Recall, F1, threshold, sample size, and failure examples.
- When ground truth is absent, returns candidate counts and accuracy_status='UNEVALUATED'.
"""

from __future__ import annotations

import json
import math
from typing import Any


def compute_iou(box_a: list[float], box_b: list[float]) -> float:
    """Compute 2D axis-aligned bounding-box IoU for [xmin, ymin, xmax, ymax]."""
    ax1, ay1, ax2, ay2 = [float(v) for v in box_a]
    bx1, by1, bx2, by2 = [float(v) for v in box_b]
    if ax2 <= ax1 or ay2 <= ay1 or bx2 <= bx1 or by2 <= by1:
        return 0.0
    ix1, iy1 = max(ax1, bx1), max(ay1, by1)
    ix2, iy2 = min(ax2, bx2), min(ay2, by2)
    inter = max(0.0, ix2 - ix1) * max(0.0, iy2 - iy1)
    if inter <= 0.0:
        return 0.0
    area_a = (ax2 - ax1) * (ay2 - ay1)
    area_b = (bx2 - bx1) * (by2 - by1)
    union = area_a + area_b - inter
    return inter / union if union > 0.0 else 0.0


def assess_resolution_feasibility(
    *,
    target_min_size_m: float,
    image_gsd_m: float,
    min_pixels_across: float = 5.0,
) -> dict[str, Any]:
    """Check whether imagery GSD can resolve the target object size reliably."""
    if target_min_size_m <= 0 or image_gsd_m <= 0:
        raise ValueError("target_min_size_m and image_gsd_m must be positive")
    pixels_across = target_min_size_m / image_gsd_m
    feasible = pixels_across >= min_pixels_across
    return {
        "target_min_size_m": target_min_size_m,
        "image_gsd_m": image_gsd_m,
        "pixels_across": round(pixels_across, 3),
        "min_pixels_required": min_pixels_across,
        "feasible": feasible,
        "recommendation": (
            "Imagery resolution meets minimum pixel-across threshold."
            if feasible
            else "Target is below reliable resolution limit; acquire finer GSD imagery or reuse an existing verified vector layer."
        ),
    }


def validate_geographic_splits(splits: dict[str, list[list[float]]]) -> dict[str, Any]:
    """Verify geographic train/val/test polygons/bboxes do not overlap (no spatial leakage)."""
    names = ("train", "val", "test")
    overlaps = []
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            for idx_a, box_a in enumerate(splits.get(a, [])):
                for idx_b, box_b in enumerate(splits.get(b, [])):
                    iou = compute_iou(box_a, box_b)
                    if iou > 0.0:
                        overlaps.append({"split_a": a, "idx_a": idx_a, "split_b": b, "idx_b": idx_b, "iou": round(iou, 6)})
    return {"leakage_free": len(overlaps) == 0, "overlaps": overlaps}


def tile_box_to_map(
    tile_box: list[float],
    *,
    tile_origin_px: tuple[float, float],
    origin_x: float,
    origin_y: float,
    pixel_size_x: float,
    pixel_size_y: float,
) -> list[float]:
    """Convert tile-local pixel box [col_min, row_min, col_max, row_max] to map coordinates."""
    col_off, row_off = tile_origin_px
    c1, r1, c2, r2 = [float(v) for v in tile_box]
    x1 = origin_x + (col_off + c1) * pixel_size_x
    x2 = origin_x + (col_off + c2) * pixel_size_x
    y1 = origin_y - (row_off + r2) * pixel_size_y
    y2 = origin_y - (row_off + r1) * pixel_size_y
    return [min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2)]


def deduplicate_tile_detections(
    detections: list[dict[str, Any]],
    *,
    iou_threshold: float = 0.5,
    score_threshold: float = 0.0,
) -> dict[str, Any]:
    """Apply same-class IoU NMS across tiles and record an explicit suppression audit log."""
    filtered = []
    suppressed_log = []
    for det in detections:
        score = float(det.get("score", 1.0))
        if score < score_threshold:
            suppressed_log.append(
                {
                    "suppressed_id": det["id"],
                    "class": det["class"],
                    "kept_id": None,
                    "iou": None,
                    "reason": f"below_score_threshold({score} < {score_threshold})",
                }
            )
        else:
            filtered.append(det)

    kept: list[dict[str, Any]] = []
    by_class: dict[str, list[dict[str, Any]]] = {}
    for det in filtered:
        by_class.setdefault(str(det["class"]), []).append(det)

    for cls_name, items in sorted(by_class.items()):
        ordered = sorted(items, key=lambda d: (-float(d.get("score", 1.0)), str(d["id"])))
        cls_kept: list[dict[str, Any]] = []
        for cand in ordered:
            duplicate_of = None
            max_iou = 0.0
            for existing in cls_kept:
                iou = compute_iou(cand["bbox"], existing["bbox"])
                if iou >= iou_threshold and iou > max_iou:
                    max_iou = iou
                    duplicate_of = existing
            if duplicate_of is not None:
                same_tile = cand.get("tile_id") == duplicate_of.get("tile_id")
                suppressed_log.append(
                    {
                        "suppressed_id": cand["id"],
                        "class": cls_name,
                        "kept_id": duplicate_of["id"],
                        "iou": round(max_iou, 6),
                        "reason": "intra_tile_nms_overlap" if same_tile else "cross_tile_overlap_duplicate",
                    }
                )
            else:
                cls_kept.append(cand)
        kept.extend(cls_kept)

    return {
        "raw_count": len(detections),
        "merged_count": len(kept),
        "suppressed_count": len(suppressed_log),
        "iou_threshold": iou_threshold,
        "score_threshold": score_threshold,
        "detections": kept,
        "suppression_log": suppressed_log,
    }


def evaluate_detections(
    detections: list[dict[str, Any]],
    ground_truth: list[dict[str, Any]] | None = None,
    *,
    match_iou_threshold: float = 0.5,
    score_threshold: float = 0.0,
    model_provenance: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Match merged detections 1:1 with independent ground truth or flag UNEVALUATED."""
    if ground_truth is None:
        return {
            "schema_version": "1.0",
            "kind": "detection_evaluation",
            "accuracy_status": "UNEVALUATED",
            "candidate_count": len(detections),
            "match_iou_threshold": match_iou_threshold,
            "score_threshold": score_threshold,
            "model_provenance": model_provenance or {},
            "review_layer_required": True,
            "per_class": {},
            "note": "No independent ground-truth reference supplied; candidate count requires manual/reference validation.",
        }

    classes = sorted({str(d["class"]) for d in detections} | {str(g["class"]) for g in ground_truth})
    per_class: dict[str, dict[str, Any]] = {}
    for cls_name in classes:
        cls_preds = sorted(
            [d for d in detections if str(d["class"]) == cls_name],
            key=lambda d: (-float(d.get("score", 1.0)), str(d["id"])),
        )
        cls_gts = [g for g in ground_truth if str(g["class"]) == cls_name]
        matched_gt_ids: set[str] = set()
        tp_ids: list[dict[str, Any]] = []
        fp_ids: list[str] = []

        for pred in cls_preds:
            best_gt = None
            best_iou = 0.0
            for gt in cls_gts:
                if str(gt["id"]) in matched_gt_ids:
                    continue
                iou = compute_iou(pred["bbox"], gt["bbox"])
                if iou >= match_iou_threshold and iou > best_iou:
                    best_iou = iou
                    best_gt = gt
            if best_gt is not None:
                matched_gt_ids.add(str(best_gt["id"]))
                tp_ids.append({"pred_id": pred["id"], "gt_id": best_gt["id"], "iou": round(best_iou, 6)})
            else:
                fp_ids.append(str(pred["id"]))

        fn_ids = [str(g["id"]) for g in cls_gts if str(g["id"]) not in matched_gt_ids]
        tp, fp, fn = len(tp_ids), len(fp_ids), len(fn_ids)
        precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
        recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
        f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) > 0 else 0.0
        per_class[cls_name] = {
            "tp": tp,
            "fp": fp,
            "fn": fn,
            "sample_size_gt": len(cls_gts),
            "sample_size_pred": len(cls_preds),
            "precision": round(precision, 6),
            "recall": round(recall, 6),
            "f1": round(f1, 6),
            "matches": tp_ids,
            "false_positive_ids": fp_ids,
            "false_negative_ids": fn_ids,
        }

    return {
        "schema_version": "1.0",
        "kind": "detection_evaluation",
        "accuracy_status": "EVALUATED",
        "candidate_count": len(detections),
        "ground_truth_count": len(ground_truth),
        "match_iou_threshold": match_iou_threshold,
        "score_threshold": score_threshold,
        "model_provenance": model_provenance or {},
        "per_class": per_class,
    }
