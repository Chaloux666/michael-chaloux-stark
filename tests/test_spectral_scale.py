"""Regression checks for finite-amplitude IAAFT normalization."""
import unittest
from math import isfinite
from lab.research_v2 import iaaft, surrogate_campaign

class TestSpectralScale(unittest.TestCase):
    def test_extremes(self):
        for x in ([1e308,-1e308,5e307,-5e307]*2,
                  [1e-300,-2e-300,3e-300,0.0]*2,
                  [0.0]*8,[1e308]*8,[5e-324,0.0,-5e-324,0.0]*2):
            with self.subTest(x=x):
                y,a,b=iaaft(x,42,5)
                self.assertEqual(sorted(x),sorted(y))
                self.assertTrue(isfinite(a) and isfinite(b))
                self.assertLessEqual(b,a)

    def test_scale(self):
        x=[-4,-3,2,1,0,5,-2,3]
        _,a,b=iaaft(x,42,10)
        for s in (1e-300,1e300):
            y,aa,bb=iaaft([v*s for v in x],42,10)
            self.assertAlmostEqual(a,aa,places=12)
            self.assertAlmostEqual(b,bb,places=12)
            self.assertEqual(sorted(y),sorted(v*s for v in x))

    def test_historical_campaign(self):
        r=surrogate_campaign()
        self.assertEqual(r["series"],32)
        self.assertEqual(r["strict_improvement"],32)
        self.assertAlmostEqual(r["mean_shuffle"],0.9178397233,places=8)
        self.assertAlmostEqual(r["mean_iaaft"],0.0745171090,places=8)
        self.assertTrue(all(row["rank_exact"] for row in r["rows"]))

if __name__=="__main__":
    unittest.main()
