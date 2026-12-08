import unittest
from lab.research_v2 import dag_campaign,modular_campaign,surrogate_campaign,iaaft,grid,full,make_graph
class ResearchV2(unittest.TestCase):
    def test_dag(self):
        r=dag_campaign()
        self.assertEqual(r["corner_checks"],4096)
        self.assertEqual(r["updates"],192)
        self.assertGreater(r["strictly_tighter"],0)
        self.assertLessEqual(r["signed_total"],r["absolute_total"])
        self.assertTrue(all(x<=r["full_per_density"] for x in r["recomputed_by_density"]))
    def test_grid(self):
        r=modular_campaign()
        self.assertEqual(r["active_grid"],364)
        self.assertEqual(r["triangular_off_diagonal_checks"],66066)
        self.assertEqual(r["realizable_binary_basis"],364)
    def test_iaaft(self):
        r=surrogate_campaign()
        self.assertEqual(r["series"],32)
        self.assertGreater(r["strict_improvement"],0)
        self.assertTrue(all(x["rank_exact"] and x["iaaft_error"]<=x["shuffle_error"] for x in r["rows"]))
    def test_invalid(self):
        for x in ([1,2,3],[0,0,0,float("nan")]):
            with self.assertRaises(ValueError):iaaft(x,1)
        with self.assertRaises(ValueError):grid(0,3,12)
        with self.assertRaises(ValueError):full(make_graph(1),[1])
    def test_constant(self):
        y,a,b=iaaft([2]*8,3,2)
        self.assertEqual(y,[2]*8)
        self.assertAlmostEqual(a,0)
        self.assertAlmostEqual(b,0)
if __name__=="__main__":unittest.main()
