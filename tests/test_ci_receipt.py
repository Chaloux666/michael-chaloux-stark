# SPDX-License-Identifier: MIT
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

from lab.ci_receipt import classify, no_duplicates

ROOT = pathlib.Path(__file__).resolve().parents[1]

def fixture(job="success", evidence=None, actual="a" * 40, environment=None):
    if environment is None:
        environment = {"python": "3.12"}
    return {
        "schema": "ci-receipt-input/1",
        "expected": {"commit": "a" * 40, "environment": {"python": "3.12"}},
        "run": {"commit": actual, "job": job, "environment": environment, "tests": evidence},
    }

def _counts(passed=2, failed=0, skipped=0, expected_failures=0, unexpected_successes=0, complete=True):
    return dict(passed=passed, failed=failed, skipped=skipped,
                expected_failures=expected_failures, unexpected_successes=unexpected_successes, complete=complete)

class CIReceiptTests(unittest.TestCase):
    def test_raw_job_failure_is_not_a_test_failure(self):
        r = classify(fixture("failure"))
        self.assertEqual((r["test_execution"], r["test_verdict"]), ("UNKNOWN", "NO_VERDICT"))
        self.assertFalse(r["qualified"])

    def test_explicit_no_run_is_not_failure(self):
        for job in ("not_started", "skipped"):
            with self.subTest(job=job):
                self.assertEqual(classify(fixture(job))["test_execution"], "NOT_RUN")

    def test_recorded_failure_survives_environment_drift(self):
        r = classify(fixture("failure", _counts(failed=1), environment={"python": "3.13"}))
        self.assertEqual((r["environment"], r["test_verdict"]), ("CHANGED", "TEST_FAILED"))
        self.assertEqual(r["environment_changed"], ["python"])
        self.assertFalse(r["qualified"])

    def test_missing_environment_is_not_matching(self):
        r = classify(fixture(evidence=_counts(), environment={"os": "linux"}))
        self.assertEqual(r["environment"], "UNKNOWN")
        self.assertFalse(r["qualified"])

    def test_commit_mismatch_never_qualifies(self):
        r = classify(fixture(evidence=_counts(), actual="b" * 40))
        self.assertEqual(r["identity"], "MISMATCH")
        self.assertFalse(r["qualified"])

    def test_complete_matching_result_qualifies(self):
        self.assertTrue(classify(fixture(evidence=_counts()))["qualified"])

    def test_empty_partial_skipped_and_expected_failure_incomplete(self):
        for evidence in (_counts(passed=0), _counts(skipped=1), _counts(expected_failures=1), _counts(complete=False)):
            with self.subTest(evidence=evidence):
                r = classify(fixture(evidence=evidence))
                self.assertEqual(r["test_verdict"], "INCOMPLETE")
                self.assertFalse(r["qualified"])

    def test_unexpected_success_does_not_qualify(self):
        r = classify(fixture(evidence=_counts(unexpected_successes=1)))
        self.assertEqual(r["test_verdict"], "TEST_FAILED")
        self.assertFalse(r["qualified"])

    def test_empty_receipt_not_counted_as_executed(self):
        r = classify(fixture(evidence=_counts(passed=0)))
        self.assertEqual((r["test_execution"], r["test_verdict"]), ("EMPTY", "INCOMPLETE"))

    def test_job_failure_does_not_erase_test_pass_or_qualify_job(self):
        r = classify(fixture("failure", _counts()))
        self.assertEqual(r["test_verdict"], "TEST_PASSED")
        self.assertFalse(r["qualified"])

    def test_invalid_and_contradictory_evidence_refused(self):
        for x in (fixture("not_started", _counts()), fixture("running", _counts()),
                  fixture(evidence=_counts(passed=True)), fixture(evidence=_counts(failed=-1)),
                  fixture(actual="main")):
            with self.subTest(x=x), self.assertRaises(ValueError):
                classify(x)

    def test_duplicate_keys_rejected(self):
        with self.assertRaises(ValueError):
            json.loads('{"job":"success","job":"failure"}', object_pairs_hook=no_duplicates)

    def test_cli_separates_unqualified_from_invalid(self):
        cmd = [sys.executable, "-B", "-m", "lab.ci_receipt"]
        sample = str(ROOT / "research/examples/ci-receipt.json")
        r = subprocess.run(cmd + ["--require-qualified", sample], cwd=ROOT, capture_output=True, text=True, timeout=15)
        self.assertEqual(r.returncode, 1)
        self.assertEqual(json.loads(r.stdout)["test_verdict"], "NO_VERDICT")
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / "input.json"
            p.write_text('{"schema": NaN}', encoding="utf-8")
            r = subprocess.run(cmd + [str(p)], cwd=ROOT, capture_output=True, text=True, timeout=15)
        self.assertEqual(r.returncode, 2)
        self.assertIn("not standard JSON", r.stderr)
