# SPDX-License-Identifier: MIT
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from lab.ci_receipt_unittest import collect, render

SHA = "a" * 40
ENV = {"runner_system": "Linux", "python_major": "3"}


class ReceiptPilotTests(unittest.TestCase):
    def test_missing_is_not_a_test_failure(self):
        self.assertEqual(render(None, SHA, "failure")["test_verdict"], "NO_VERDICT")
        self.assertEqual(render(None, SHA, "failure")["test_execution"], "UNKNOWN")
        self.assertEqual(render(None, SHA, "skipped")["test_execution"], "NOT_RUN")

    def test_checkout_and_environment_are_compared(self):
        record = {"commit": SHA, "environment": ENV, "tests": {
            "complete": True, "passed": 1, "failed": 0, "skipped": 0,
            "expected_failures": 0, "unexpected_successes": 0}}
        self.assertTrue(render(record, SHA, "success")["qualified"])
        self.assertFalse(render(record, "b"*40, "success")["qualified"])
        changed = dict(record, environment=dict(ENV, runner_system="Darwin"))
        self.assertEqual(render(changed, SHA, "success")["environment"], "CHANGED")

    def test_collect_counts_real_test_events(self):
        class Probe(unittest.TestCase):
            def test_good(self):
                pass

            def test_bad(self):
                self.fail("synthetic failure")

            @unittest.skip("synthetic skip")
            def test_skip(self):
                pass

        suite = unittest.defaultTestLoader.loadTestsFromTestCase(Probe)
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "record.json"
            with patch("lab.ci_receipt_unittest.unittest.defaultTestLoader.discover", return_value=suite), \
                 patch("lab.ci_receipt_unittest.subprocess.check_output", return_value=SHA+"\n"), \
                 patch("sys.stderr", new_callable=__import__("io").StringIO):
                self.assertEqual(collect("unused", output), 1)
            import json
            record = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual([record["tests"][k] for k in ("passed", "failed", "skipped")], [1, 1, 1])
            self.assertEqual(render(record, SHA, "failure")["test_verdict"], "TEST_FAILED")
