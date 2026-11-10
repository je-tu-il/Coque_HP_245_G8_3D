# -*- coding: utf-8 -*-
import unittest
import cad_engine

class TestCadEngine(unittest.TestCase):
    def test_adjusted_dimensions(self):
        res = cad_engine.calculate_adjusted_dimensions("PETG", 2.2)
        self.assertGreater(res["adjusted_mm"]["width"], 324.0)
        self.assertGreater(res["adjusted_mm"]["depth"], 225.0)
        self.assertEqual(res["material"], "PETG")
        self.assertIn("Excellente", res["suitability"])

    def test_ventilation_cooling(self):
        v = cad_engine.calculate_ventilation_surface(holes_count=55, hole_radius_mm=2.5)
        self.assertTrue(v["meets_thermal_specs"])
        self.assertGreater(v["total_intake_area_mm2"], 1000.0)

    def test_slicer_profile(self):
        prof = cad_engine.generate_slicer_profile("PETG")
        self.assertEqual(prof["infill_pattern"], "gyroid")
        self.assertGreaterEqual(prof["perimeters_count"], 4)
        self.assertEqual(prof["nozzle_temp_celsius"], 235)

    def test_insert_specs(self):
        ins = cad_engine.INSERT_SPECS["M2.5"]
        self.assertEqual(ins["hole_dia"], 3.6)
        self.assertGreater(ins["boss_dia"], ins["hole_dia"])

if __name__ == "__main__":
    unittest.main()
