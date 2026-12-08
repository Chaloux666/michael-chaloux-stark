import unittest
from lab.frontiers import DEMOS,campaign,validate_atlas,gate_twin,guard,evidence_status
class TestFrontiers(unittest.TestCase):
    def test_all_and_replay(self):
        self.assertEqual(len(DEMOS),8)
        self.assertEqual(campaign(),campaign())
    def test_signed(self):
        self.assertEqual(DEMOS["signed"](),{"signed_bound":1,"absolute_path_bound":5})
    def test_atlas(self):
        for n,e in [(["a"],[("a","b")]),(["a","b"],[("a","b"),("b","a")]),(["a","a"],[])]:
            with self.assertRaises(ValueError):validate_atlas(n,e)
    def test_twin(self):
        self.assertEqual(gate_twin([2],[1],False),"SHADOW")
        self.assertEqual(gate_twin([2],[1],True),"LOCAL_GATE")
        self.assertEqual(gate_twin([2],[3],True),"SHADOW")
        with self.assertRaises(ValueError):gate_twin([],[],True)
    def test_gate(self):
        self.assertFalse(guard(0,0,1))
        self.assertFalse(guard(1,1,float("inf")))
        self.assertFalse(guard(1,1,True))
        self.assertEqual(evidence_status(True,False),"LOCAL_OBSERVATION")
    def test_other(self):
        self.assertEqual(DEMOS["capital"]()["domain_points"],8)
        self.assertTrue(DEMOS["seed"]()["same_seed"])
        self.assertEqual(len(DEMOS["interaction"]()["missing"]),3)
if __name__=="__main__":unittest.main()
