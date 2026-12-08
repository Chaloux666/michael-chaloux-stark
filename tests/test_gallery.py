import json,re,unittest
from pathlib import Path
from xml.etree import ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
G=ROOT/"research/gallery"
class TestGallery(unittest.TestCase):
    def test_catalog(self):
        rows=json.loads((G/"catalog.json").read_text())
        self.assertEqual(len(rows),80)
        self.assertEqual(len({r["id"] for r in rows}),80)
        self.assertEqual({g:sum(r["group"]==g for r in rows) for g in ["Flagship","Expansion","New research"]},{"Flagship":20,"Expansion":52,"New research":8})
        for r in rows:
            self.assertTrue((G/r["page"]).is_file())
            self.assertTrue((G/r["graph"]).is_file())
            self.assertEqual(len(r["flow"]),3)
            self.assertTrue(r["limit"])
            self.assertIn(r["name"],(G/r["page"]).read_text())
            ET.parse(G/r["graph"])
    def test_html_matches(self):
        html=(ROOT/"docs/gallery.html").read_text()
        embedded=json.loads(re.search(r"const rows=(.*?);\nconst \$=",html).group(1))
        self.assertEqual(embedded,json.loads((G/"catalog.json").read_text()))
    def test_numeric_charts_and_frozen_results(self):
        from lab.frontiers import campaign
        frozen=json.loads((G/"frontier-results.json").read_text())
        self.assertEqual(frozen["results"],json.loads(json.dumps(campaign(),sort_keys=True,allow_nan=False)))
        charts=json.loads((G/"charts.json").read_text())
        self.assertEqual(len(charts),24)
        html=(ROOT/"docs/gallery.html").read_text()
        embedded=json.loads(re.search(r"const charts=(.*?);\n",html).group(1))
        self.assertEqual(embedded,charts)
        for key,c in charts.items():
            self.assertEqual(len(c[2]),len(c[3]))
            self.assertTrue((G/"graphics"/(key+".svg")).is_file())
    def test_links(self):
        for p in G.rglob("*.md"):
            for target in re.findall(r"\]\(([^)\n]+)\)",p.read_text()):
                if "://" in target or target.startswith("#"):continue
                self.assertTrue((p.parent/target.split("#")[0]).exists(),str(p)+":"+target)
if __name__=="__main__":unittest.main()
