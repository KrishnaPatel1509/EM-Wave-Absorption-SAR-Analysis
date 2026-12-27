import sys
from pathlib import Path
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from em_models import penetration_depth_m, local_sar_W_per_kg, local_sar_from_peak_field_W_per_kg

class TestEMModels(unittest.TestCase):
    def test_penetration_depth_positive(self):
        d = penetration_depth_m(900e6, 55.0, 0.94)
        self.assertGreater(float(d), 0.0)

    def test_report_sar_example(self):
        sar = local_sar_W_per_kg(0.94, 60.0, 1040.0)
        self.assertAlmostEqual(float(sar), 3.25, places=2)

    def test_peak_field_factor_half(self):
        rms = local_sar_W_per_kg(1.0, 10.0, 1000.0)
        peak = local_sar_from_peak_field_W_per_kg(1.0, 10.0, 1000.0)
        self.assertAlmostEqual(float(peak), 0.5*float(rms), places=12)

    def test_invalid_frequency(self):
        with self.assertRaises(ValueError):
            penetration_depth_m(0, 10, 1)

if __name__ == "__main__":
    unittest.main()
