import unittest
from lab.repo_audit import strict_json
class StrictJSONTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(strict_json(b'{"a":[1,2],"b":null}'),{"a":[1,2],"b":None})
    def test_duplicates(self):
        for value in ('{"a":1,"a":2}','{"a":{"b":1,"b":2}}'):
            with self.assertRaises(ValueError):strict_json(value)
    def test_nonfinite(self):
        for value in ('NaN','Infinity','-Infinity','{"x":NaN}'):
            with self.assertRaises(ValueError):strict_json(value)
