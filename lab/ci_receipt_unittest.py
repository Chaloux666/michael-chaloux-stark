# SPDX-License-Identifier: MIT
"""Collect evidence for the reference workflow's standard unittest step."""
import argparse
import json
import os
import platform
import subprocess
import sys
import unittest
from pathlib import Path

from lab.ci_receipt import SCHEMA, classify


def write_json(path, data):
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def collect(start, output):
    output.unlink(missing_ok=True)
    suite = unittest.defaultTestLoader.discover(start)
    result = unittest.TextTestRunner(verbosity=2, resultclass=CountingResult).run(suite)
    counts = {
        "failed": len(result.failures) + len(result.errors),
        "skipped": len(result.skipped),
        "expected_failures": len(result.expectedFailures),
        "unexpected_successes": len(result.unexpectedSuccesses),
    }
    # Fixture errors and subtest events need not correspond one-for-one to
    # testsRun. Store actual successes rather than subtracting event counts.
    counts["passed"] = result.passed
    record = {
        "commit": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
        "environment": {"runner_system": platform.system(), "python_major": str(sys.version_info.major)},
        "tests": {"complete": not result.shouldStop, **counts},
    }
    write_json(output, record)
    return int(not result.wasSuccessful() or not result.testsRun)


class CountingResult(unittest.TextTestResult):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.passed = 0

    def addSuccess(self, test):
        super().addSuccess(test)
        self.passed += 1


def render(record, expected, outcome):
    state = {"success": "success", "failure": "failure", "cancelled": "cancelled",
             "skipped": "skipped"}.get(outcome, "unknown")
    run = record if record is not None else {"commit": None, "environment": None, "tests": None}
    return classify({
        "schema": SCHEMA,
        "expected": {"commit": expected, "environment": {"runner_system": "Linux", "python_major": "3"}},
        "run": {**run, "job": state},
    })


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("collect", "render"))
    parser.add_argument("record", type=Path)
    parser.add_argument("--start", default="tests")
    args = parser.parse_args()
    if args.mode == "collect":
        return collect(args.start, args.record)
    data = json.loads(args.record.read_text(encoding="utf-8")) if args.record.is_file() else None
    receipt = render(data, os.environ["GITHUB_SHA"], os.environ.get("UNITTEST_OUTCOME"))
    print(json.dumps(receipt, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
