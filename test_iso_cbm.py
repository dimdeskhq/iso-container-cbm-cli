import unittest
from iso_cbm import compute_stowage


class TestIsoCbm(unittest.TestCase):
    def test_standard_carton(self):
        res = compute_stowage(500, 280, 510, 6.0)
        self.assertAlmostEqual(res["carton_cbm"], 0.0714, places=4)
        self.assertGreater(res["containers"]["40HQ"]["max_upright_units"], res["containers"]["20GP"]["max_upright_units"])


if __name__ == "__main__":
    unittest.main()
