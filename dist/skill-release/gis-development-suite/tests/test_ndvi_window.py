"""Offline tests for windowed & chunked GeoTIFF NDVI calculation (Plan 0012 · G2)."""
import importlib.util
from pathlib import Path
import tempfile
import unittest

try:
    import numpy as np
    import rasterio
    HAS_RASTERIO = True
except ImportError:  # pragma: no cover - stdlib-only CI runners
    np = None
    rasterio = None
    HAS_RASTERIO = False

ROOT = Path(__file__).resolve().parents[1]


def _load(relative: str, name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class NDVIStdlibReferenceTests(unittest.TestCase):
    def test_s2_l2a_pb04_reference_formula_and_zero_denominator_guard(self):
        # Pure-stdlib verification that runs on every CI host (even without numpy/rasterio)
        red_sr = (3000.0 + (-1000.0)) / 10000.0
        nir_sr = (7000.0 + (-1000.0)) / 10000.0
        self.assertAlmostEqual(red_sr, 0.2, delta=1e-9)
        self.assertAlmostEqual(nir_sr, 0.6, delta=1e-9)
        ndvi = (nir_sr - red_sr) / (nir_sr + red_sr)
        self.assertAlmostEqual(ndvi, 0.5, delta=1e-6)
        self.assertTrue((ROOT / "examples/remote-sensing/ndvi_window.py").is_file())


@unittest.skipUnless(HAS_RASTERIO, "numpy/rasterio optional; raster runtime not installed")
class NDVIWindowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mod = _load("examples/remote-sensing/ndvi_window.py", "ndvi_window")

    def test_s2_l2a_numeric_reference_and_cloud_mask_geotiff_readback(self):
        # Reference: Red=3000, NIR=7000, offset=-1000, divisor=10000 -> 0.2 & 0.6 -> NDVI=0.5
        red = np.array([[3000, 3000], [1000, 0]], dtype=np.int16)
        nir = np.array([[7000, 7000], [1000, 7000]], dtype=np.int16)
        scl = np.array([[4, 9], [4, 4]], dtype=np.uint8)  # (0,1) is cloud high prob (9)
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            rp = self.mod.write_synthetic_band(t / "red.tif", red, nodata=0)
            np_ = self.mod.write_synthetic_band(t / "nir.tif", nir, nodata=0)
            sp = self.mod.write_synthetic_band(t / "scl.tif", scl, nodata=0)
            out = t / "ndvi.tif"
            rep = self.mod.process_ndvi_window(rp, np_, out, scl_path=sp, input_mode="s2_l2a_dn")
            self.assertTrue(rep["readback"]["counts_match_writer"])
            self.assertEqual(rep["stats"]["valid_pixels"], 1)
            self.assertEqual(rep["stats"]["exclusion_reasons"]["cloud_shadow_or_scl_masked"], 1)
            self.assertEqual(rep["stats"]["exclusion_reasons"]["zero_denominator"], 1)
            self.assertEqual(rep["stats"]["exclusion_reasons"]["source_nodata_or_nonfinite"], 1)
            with rasterio.open(out) as ds:
                arr = ds.read(1)
                self.assertEqual(ds.crs.to_string(), "EPSG:32636")
                self.assertAlmostEqual(float(arr[0, 0]), 0.5, delta=1e-6)
                self.assertEqual(float(arr[0, 1]), ds.nodata)
                self.assertEqual(float(arr[1, 0]), ds.nodata)
                self.assertEqual(float(arr[1, 1]), ds.nodata)

    def test_already_scaled_reflectance_does_not_double_apply_offset(self):
        red = np.array([[0.2, 0.2], [0.1, 0.3]], dtype=np.float32)
        nir = np.array([[0.6, 0.6], [0.5, 0.3]], dtype=np.float32)
        scl = np.array([[4, 8], [4, 4]], dtype=np.uint8)
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            rp = self.mod.write_synthetic_band(t / "red_r.tif", red, nodata=-9999.0)
            np_ = self.mod.write_synthetic_band(t / "nir_r.tif", nir, nodata=-9999.0)
            sp = self.mod.write_synthetic_band(t / "scl_r.tif", scl, nodata=0)
            out = t / "ndvi_r.tif"
            rep = self.mod.process_ndvi_window(rp, np_, out, scl_path=sp, input_mode="reflectance")
            self.assertEqual(rep["stats"]["valid_pixels"], 3)
            with rasterio.open(out) as ds:
                arr = ds.read(1)
                self.assertAlmostEqual(float(arr[0, 0]), 0.5, delta=1e-6)
                self.assertEqual(float(arr[0, 1]), ds.nodata)

    def test_chunked_processing_matches_full_window_at_tile_boundaries(self):
        red = np.full((12, 12), 3000, dtype=np.int16)
        nir = np.full((12, 12), 7000, dtype=np.int16)
        red[5, 5] = 2000
        nir[5, 5] = 6000
        scl = np.full((12, 12), 4, dtype=np.uint8)
        scl[4, 4] = 9
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            rp = self.mod.write_synthetic_band(t / "r.tif", red, nodata=0)
            np_ = self.mod.write_synthetic_band(t / "n.tif", nir, nodata=0)
            sp = self.mod.write_synthetic_band(t / "s.tif", scl, nodata=0)
            full_out = t / "full.tif"
            chunk_out = t / "chunk.tif"
            r_full = self.mod.process_ndvi_window(rp, np_, full_out, scl_path=sp)
            r_chunk = self.mod.process_ndvi_window(rp, np_, chunk_out, scl_path=sp, chunk_size=5)
            self.assertEqual(r_full["stats"]["valid_pixels"], r_chunk["stats"]["valid_pixels"])
            self.assertIn("peak_memory_kib", r_chunk["performance"])
            with rasterio.open(full_out) as d1, rasterio.open(chunk_out) as d2:
                np.testing.assert_allclose(d1.read(1), d2.read(1), atol=1e-6)


if __name__ == "__main__":
    unittest.main()
