import unittest
from lab.experiments import SpatialIndex, scan, forecast, spatial_campaign, codec_campaign

class TestExperiments(unittest.TestCase):
    def test_spatial_edges_duplicates(self):
        points=[(0,0),(1,1),(0,0),(-1,1),(0,1)]
        index=SpatialIndex(points)
        for box in [(0,0,0,0),(-1,-1,1,1),(2,2,3,3),(0,0,0,1)]:
            result, count=index.query(box)
            self.assertEqual(result,scan(points,box))
            self.assertGreaterEqual(count,len(result))

    def test_invalid_spatial(self):
        with self.assertRaises(ValueError):
            SpatialIndex([(float("nan"),0)])
        with self.assertRaises(ValueError):
            SpatialIndex([(0,0)]).query((1,0,0,1))

    def test_spatial_campaign(self):
        r=spatial_campaign(n=256,q=20)
        self.assertEqual(r["exact_queries"],20)
        self.assertLessEqual(r["index_candidates"],r["scan_candidates"])

    def test_forecast_prefix_no_lookahead(self):
        series=[0,.1,1,2,3,-1,4,0,0]
        full=forecast(series)
        for end in range(3,len(series)+1):
            self.assertEqual(forecast(series[:end]),full[:end-2])
        # Changing the target must not change its previously recorded prediction.
        for t in range(2,len(series)):
            changed=series.copy();changed[t]+=100
            self.assertEqual(forecast(changed)[t-2],full[t-2])

    def test_codec_accounting(self):
        report=codec_campaign(count=4,size=256)["results"]
        for v in report.values():
            self.assertLessEqual(v["chosen_bytes"],v["baseline_bytes"])
            self.assertEqual(v["chosen_plus_separate_reference_bytes"],v["chosen_bytes"]+4*256)

if __name__=="__main__":
    unittest.main()
