import unittest

from airport_distance import distance_km, haversine_km


class TestDistance(unittest.TestCase):
    def test_hong_kong_to_madrid(self):
        # Published great-circle distance is about 10,506 km.
        self.assertAlmostEqual(distance_km("HKG", "MAD"), 10506, delta=30)

    def test_manchester_to_shanghai_pudong(self):
        # Published great-circle distance is about 9,185 km.
        self.assertAlmostEqual(distance_km("MAN", "PVG"), 9185, delta=30)

    def test_same_point_is_zero(self):
        self.assertEqual(haversine_km(22.308, 113.918, 22.308, 113.918), 0)

    def test_symmetric(self):
        self.assertAlmostEqual(distance_km("HKG", "MAD"),
                               distance_km("MAD", "HKG"))


if __name__ == "__main__":
    unittest.main()
