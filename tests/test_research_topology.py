import json
from pathlib import Path
import unittest
from collections import Counter
from itertools import combinations
from tools.research_topology import topology,render

class TopologyTest(unittest.TestCase):
    def setUp(self):
        self.rows=json.loads((Path(__file__).resolve().parents[1]/"research/gallery/catalog.json").read_text(encoding="utf-8"))
        self.data=topology(self.rows)
    def test_population(self):
        self.assertEqual(self.data["counts"]["dossiers"],80)
        self.assertEqual(Counter(i for ids in self.data["domains"].values() for i in ids),Counter(r["id"] for r in self.rows))
    def test_shared_label_exact(self):
        actual={(e["a"],e["b"],e["basis"]) for e in self.data["edges"] if e["kind"]=="shared_demo_label"}
        expected={(a["id"],b["id"],a["demo"]) for a,b in combinations(sorted(self.rows,key=lambda r:r["id"]),2) if a.get("demo") and a.get("demo")==b.get("demo")}
        self.assertEqual(actual,expected)
    def test_routes(self):
        ids={r["id"] for r in self.rows}
        self.assertEqual(len(self.data["paths"]),10)
        self.assertEqual({i for p in self.data["paths"] for i in p["nodes"]},ids)
        self.assertTrue(all(set(p["nodes"])<=ids for p in self.data["paths"]))
        self.assertTrue(all(e["kind"] in {"shared_demo_label","editorial_reading_order"} for e in self.data["edges"]))
    def test_invalid_catalog(self):
        with self.assertRaises(ValueError):topology(self.rows[:-1])
        with self.assertRaises(ValueError):topology(self.rows[:-1]+self.rows[:1])
    def test_render(self):
        page=render(self.data)
        for r in self.rows:self.assertIn('projects/'+r["id"]+'.html',page)
        self.assertIn("not verified implementation dependencies",page)
        self.assertIn("topology.json",page)
