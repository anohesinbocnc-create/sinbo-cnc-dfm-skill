"""Tests for scripts/sinbo_dfm.py — run with: python -m unittest discover -s tests"""

import io
import json
import os
import sys
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))

import sinbo_dfm as sdf  # noqa: E402


class TestISO2768(unittest.TestCase):
    def test_linear_m_mid_range(self):
        r = sdf.iso2768_linear(45.6, "m")
        self.assertEqual(r["deviation"], 0.3)
        self.assertAlmostEqual(r["low"], 45.3)
        self.assertAlmostEqual(r["high"], 45.9)

    def test_linear_boundary_upper_inclusive(self):
        self.assertEqual(sdf.iso2768_linear(120, "m")["deviation"], 0.3)
        self.assertEqual(sdf.iso2768_linear(120.1, "m")["deviation"], 0.5)

    def test_linear_class_f(self):
        self.assertEqual(sdf.iso2768_linear(45.6, "f")["deviation"], 0.15)

    def test_class_v_undefined_below_3mm(self):
        self.assertIsNone(sdf.iso2768_linear(2.0, "v"))

    def test_linear_out_of_range(self):
        self.assertIsNone(sdf.iso2768_linear(5000, "m"))

    def test_flatness(self):
        self.assertEqual(sdf.iso2768_flatness(50, "K")["deviation"], 0.40)
        self.assertEqual(sdf.iso2768_flatness(300, "H")["deviation"], 0.30)


class TestThreads(unittest.TestCase):
    def test_m4_engagement_8(self):
        r = sdf.thread_calc("M4", engage=8)
        self.assertEqual(r["tap_drill_mm"], 3.3)
        self.assertEqual(r["hole_depth_mm"], 9.5)
        self.assertEqual(r["min_plate_thickness_mm"], 11.5)
        self.assertEqual(r["warnings"], [])

    def test_recommended_engagement_by_material(self):
        self.assertEqual(sdf.thread_calc("M5", None, "al")["recommended_engagement_mm"], 10.0)
        self.assertEqual(sdf.thread_calc("M5", None, "steel")["recommended_engagement_mm"], 7.5)

    def test_plate_too_thin_warns(self):
        r = sdf.thread_calc("M6", engage=9, plate=8)
        self.assertTrue(any("plate" in w for w in r["warnings"]))

    def test_weak_engagement_warns(self):
        r = sdf.thread_calc("M6", engage=3)
        self.assertTrue(any("weak" in w for w in r["warnings"]))

    def test_through(self):
        r = sdf.thread_calc("M6", through=True)
        self.assertEqual(r["hole_depth_mm"], "through")


class TestHole(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(sdf.hole_calc(5, 20)["regime"], "standard")

    def test_caution(self):
        self.assertEqual(sdf.hole_calc(5, 25)["regime"], "caution")

    def test_special(self):
        self.assertEqual(sdf.hole_calc(5, 45)["regime"], "special")

    def test_redesign(self):
        self.assertEqual(sdf.hole_calc(5, 60)["regime"], "redesign")


class TestCornerPocketWall(unittest.TestCase):
    def test_corner_standardises(self):
        r = sdf.corner_calc(20)
        self.assertEqual(r["standard_cutter_dia_mm"], 6)
        self.assertEqual(r["min_corner_radius_mm"], 3.0)

    def test_corner_small_pocket(self):
        r = sdf.corner_calc(10)
        self.assertEqual(r["standard_cutter_dia_mm"], 3)
        self.assertEqual(r["min_corner_radius_mm"], 1.5)

    def test_corner_warns_when_radius_too_small(self):
        r = sdf.corner_calc(20, radius=1)
        self.assertTrue(r["warnings"])

    def test_pocket_caution_and_redesign(self):
        self.assertEqual(sdf.pocket_calc(4, 20)["regime"], "caution")
        self.assertEqual(sdf.pocket_calc(4, 30)["regime"], "redesign")

    def test_pocket_narrow_slot(self):
        r = sdf.pocket_calc(1.5, 5)
        self.assertTrue(any("narrow" in w for w in r["warnings"]))

    def test_wall(self):
        self.assertEqual(sdf.wall_calc(0.8, "al")["verdict"], "thin")
        self.assertEqual(sdf.wall_calc(2.0, "al")["verdict"], "ok")

    def test_tall_wall_warns(self):
        r = sdf.wall_calc(2.0, "al", height=15)
        self.assertTrue(any("height/thickness" in w for w in r["warnings"]))


class TestCLI(unittest.TestCase):
    def test_tol_json(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sdf.main(["tol", "--nominal", "45.6", "--class", "m", "--json"])
        self.assertEqual(rc, 0)
        self.assertEqual(json.loads(buf.getvalue())["deviation"], 0.3)

    def test_checklist(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sdf.main(["checklist"])
        self.assertEqual(rc, 0)
        self.assertIn("SP-01", buf.getvalue())


if __name__ == "__main__":
    unittest.main()