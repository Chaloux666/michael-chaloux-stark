import unittest
from copy import deepcopy
from fractions import Fraction
from lab.flagship import (compile_geometry,run_graph,decompile_geometry,demo_nodes,
    legacy_gate,monotone_gate,evolve,verify_lineage,campaign)

class Flagship(unittest.TestCase):
    def test_geometry_canonical(self):
        nodes=demo_nodes()
        ir=compile_geometry(nodes,8)
        self.assertEqual(compile_geometry(nodes[::-1],8),ir)
        self.assertEqual(compile_geometry(decompile_geometry(ir),8),ir)
        self.assertEqual(run_graph(ir,{"a":2,"b":3})["values"]["q"],25)
    def test_geometry_rejections(self):
        with self.assertRaises(ValueError): compile_geometry(demo_nodes(),7)
        for edit in ("cycle","collision","arity","unknown"):
            nodes=demo_nodes()
            if edit=="cycle": nodes[2]["parents"][0]="q"
            if edit=="collision": nodes[1]["x"]=-1
            if edit=="arity": nodes[2]["parents"]=[]
            if edit=="unknown": nodes[2]["parents"][0]="z"
            with self.assertRaises(ValueError): compile_geometry(nodes,8)
    def test_ir_tamper(self):
        ir=compile_geometry(demo_nodes(),8);ir["cost"]=7
        with self.assertRaises(ValueError): run_graph(ir,{"a":2,"b":3})
    def test_gate(self):
        self.assertEqual(legacy_gate([0,0,0]),0)
        self.assertEqual(legacy_gate([0,0,-3]),Fraction(5,3))
        self.assertEqual(monotone_gate([0,0,-3]),0)
        result=campaign()["report"]["meta_verification"]
        self.assertEqual(result["max_violations"],0)
        self.assertGreater(result["legacy_violations"],0)
    def test_lineage(self):
        r=evolve(-8,3,32)
        self.assertTrue(verify_lineage(r))
        self.assertEqual(r["lineage"][-1]["loss"],0)
        for key,value in (("loss",1),("candidate",{"weight":3,"generation":1,"parent":"a"*64})):
            bad=deepcopy(r);bad["lineage"][-1][key]=value
            self.assertFalse(verify_lineage(bad))
    def test_replay(self):
        self.assertEqual(campaign(),campaign())

if __name__=="__main__": unittest.main()
