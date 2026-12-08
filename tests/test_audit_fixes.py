import unittest
from lab.reference import ORSet
from lab.flagship import evolve,verify_lineage
from lab.frontiers import campaign
class TestAuditFixes(unittest.TestCase):
    def test_invalid_state(self):
        for a,r in [(frozenset({("x","a"),("y","a")}),frozenset()),(frozenset(),frozenset({"a"})),(set(),frozenset()),(frozenset({("x",1)}),frozenset())]:
            with self.assertRaises(ValueError):ORSet(a,r)
    def test_boolean_loss(self):
        x=evolve(0,0,1);x["lineage"][0]["loss"]=False
        self.assertFalse(verify_lineage(x))
    def test_frontier_checks(self):
        self.assertEqual(len(campaign()),8)
if __name__=="__main__":unittest.main()
