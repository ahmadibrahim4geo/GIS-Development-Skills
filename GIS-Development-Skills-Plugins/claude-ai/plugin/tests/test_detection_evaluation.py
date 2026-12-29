"""Offline tests for object detection tile deduplication & evaluation (Plan 0012 · G5)."""
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def _load(relative: str, name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class DetectionEvaluationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mod = _load("examples/remote-sensing/detection_evaluation.py", "detection_evaluation")

    def test_cross_tile_deduplication_and_exact_two_thirds_metrics(self):
        # 4 raw detections (d1 & d2 duplicate same building across tile boundary) -> 3 merged
        raw = [
            {"id": "d1", "tile_id": "T1", "class": "building", "score": 0.92, "bbox": [10, 10, 20, 20]},
            {"id": "d2", "tile_id": "T2", "class": "building", "score": 0.85, "bbox": [10.5, 10.5, 20.5, 20.5]},
            {"id": "d3", "tile_id": "T2", "class": "building", "score": 0.88, "bbox": [40, 40, 50, 50]},
            {"id": "d4", "tile_id": "T3", "class": "building", "score": 0.77, "bbox": [80, 80, 90, 90]},
        ]
        dedup = self.mod.deduplicate_tile_detections(raw, iou_threshold=0.5)
        self.assertEqual(dedup["raw_count"], 4)
        self.assertEqual(dedup["merged_count"], 3)
        self.assertEqual(dedup["suppressed_count"], 1)
        self.assertEqual(dedup["suppression_log"][0]["suppressed_id"], "d2")
        self.assertEqual(dedup["suppression_log"][0]["reason"], "cross_tile_overlap_duplicate")

        # 3 ground-truth buildings: 2 match (d1, d3), 1 FP (d4), 1 FN (gt3) -> P=R=F1=2/3
        gt = [
            {"id": "gt1", "class": "building", "bbox": [10, 10, 20, 20]},
            {"id": "gt2", "class": "building", "bbox": [40, 40, 50, 50]},
            {"id": "gt3", "class": "building", "bbox": [120, 120, 130, 130]},
        ]
        ev = self.mod.evaluate_detections(dedup["detections"], gt, match_iou_threshold=0.5)
        self.assertEqual(ev["accuracy_status"], "EVALUATED")
        b = ev["per_class"]["building"]
        self.assertEqual((b["tp"], b["fp"], b["fn"]), (2, 1, 1))
        self.assertAlmostEqual(b["precision"], 2.0 / 3.0, delta=1e-6)
        self.assertAlmostEqual(b["recall"], 2.0 / 3.0, delta=1e-6)
        self.assertAlmostEqual(b["f1"], 2.0 / 3.0, delta=1e-6)

    def test_missing_ground_truth_reports_unevaluated_and_split_leakage_detected(self):
        preds = [{"id": "d1", "class": "building", "score": 0.9, "bbox": [0, 0, 10, 10]}]
        ev = self.mod.evaluate_detections(preds, ground_truth=None)
        self.assertEqual(ev["accuracy_status"], "UNEVALUATED")
        self.assertTrue(ev["review_layer_required"])

        leak = self.mod.validate_geographic_splits(
            {"train": [[0, 0, 100, 100]], "val": [[90, 90, 150, 150]], "test": [[200, 200, 250, 250]]}
        )
        self.assertFalse(leak["leakage_free"])
        self.assertEqual(len(leak["overlaps"]), 1)

        feas = self.mod.assess_resolution_feasibility(target_min_size_m=3.0, image_gsd_m=10.0)
        self.assertFalse(feas["feasible"])


if __name__ == "__main__":
    unittest.main()
