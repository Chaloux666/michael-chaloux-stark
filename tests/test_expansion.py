import unittest
from fractions import Fraction as Q
from lab.expansion import (DEMOS, campaign, load_registry, intersect, stack_run,
    apply_local, allowed, consent)

class Expansion(unittest.TestCase):
    def test_each_reference(self):
        for name,fn in DEMOS.items():
            with self.subTest(demo=name):
                self.assertIsInstance(fn(),dict)
    def test_registry(self):
        rows=load_registry()
        self.assertEqual(len(rows),52)
        self.assertEqual(len({r["name"] for r in rows}),52)
        self.assertEqual(len(DEMOS),32)
        self.assertEqual(set(DEMOS),{r["demo"] for r in rows if r["demo"] is not None})
        self.assertTrue(all(r["source_release"]=="withheld_pending_review" for r in rows))
        self.assertEqual(sum(r["demo"] is None for r in rows),2)
    def test_exact_arithmetic(self):
        self.assertEqual(DEMOS["adjoint"]()["weight_X"],31)
        self.assertEqual(DEMOS["schur"]()["exact_cases"],375)
        self.assertEqual(DEMOS["algebra"]()["exact_cases"],625)
        self.assertEqual(DEMOS["sat"]()["solutions"],4)
    def test_negative_inputs(self):
        for a,b in [((0,1),(2,3)),((2,1),(0,4))]:
            with self.assertRaises(ValueError): intersect(a,b)
        for p,b in [([("add",None)],1),([("push",1)],0),([("unknown",None)],1)]:
            with self.assertRaises(ValueError): stack_run(p,b)
        r={}
        self.assertEqual(apply_local(r,"key",7),7)
        with self.assertRaises(ValueError):apply_local(r,"key",8)
        self.assertFalse(allowed("unknown","read"))
        self.assertFalse(consent(1,"synthetic_evaluation"))
    def test_canonical_replay(self):
        self.assertEqual(campaign(),campaign())
    def test_limitations(self):
        self.assertFalse(DEMOS["surrogate"]()["IAAFT"])
        self.assertFalse(DEMOS["photon"]()["hardware"])
        self.assertFalse(DEMOS["calibration"]()["consciousness_claim"])
        self.assertFalse(DEMOS["orbit"]()["ephemerides"])
        self.assertFalse(DEMOS["effects"]()["external_effects"])

if __name__=="__main__":unittest.main()
