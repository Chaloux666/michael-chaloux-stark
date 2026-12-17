import unittest
from random import Random
from lab.experiments import scan
from lab.spatial_replay import DualAxis


class DualAxisTests(unittest.TestCase):
    def test_random_and_boundaries(self):
        rng = Random(62)
        for n in (0, 1, 200):
            points = [(rng.randrange(6), rng.randrange(6)) for _ in range(n)]
            index = DualAxis(points)
            for _ in range(100):
                x, y = sorted(rng.choices(range(6), k=2))
                a, b = sorted(rng.choices(range(6), k=2))
                box = x, a, y, b
                self.assertEqual(index.query(box)[0], scan(points, box))

    def test_vertical_duplicates_and_snapshot(self):
        points = [[.5, n] for n in range(100)] + [[.5, 4]]
        index = DualAxis(points)
        points[4][1] = 999
        self.assertEqual(index.query((.5, 4, .5, 4)), ([4, 100], 2))

    def test_invalid(self):
        with self.assertRaises(ValueError):
            DualAxis([(0, float("nan"))])
        for box in [(1, 0, 0, 0), (1, 0, float("inf"), 1)]:
            with self.assertRaises(ValueError):
                DualAxis([]).query(box)
