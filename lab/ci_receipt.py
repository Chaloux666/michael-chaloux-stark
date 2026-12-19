# SPDX-License-Identifier: MIT
"""Classify recorded CI evidence; never contact a runner or infer a root cause."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SCHEMA = "ci-receipt-input/1"
SHA = re.compile(r"(?:[a-f0-9]{40}|[a-f0-9]{64})\Z")
JOB_STATES = {
    "not_started", "skipped", "queued", "running", "success",
    "failure", "cancelled", "unknown",
}
COUNTS = ("passed", "failed", "skipped", "expected_failures", "unexpected_successes")
MAX_INPUT = 65536


def object_fields(value, name, keys):
    if not isinstance(value, dict) or value.keys() != set(keys):
        raise ValueError(f"{name} must contain exactly: {', '.join(keys)}")
    return value


def commit(value, name, optional=False):
    if optional and value is None:
        return value
    if type(value) is not str or SHA.fullmatch(value) is None:
        raise ValueError(f"{name} must be an exact lowercase Git object ID")
    return value


def environment(value, name, optional=False):
    if optional and value is None:
        return {}
    if not isinstance(value, dict) or (not optional and not value):
        raise ValueError(f"{name} must be an object of nonempty strings")
    if any(not k.strip() or type(v) is not str or not v.strip() for k, v in value.items()):
        raise ValueError(f"{name} must be an object of nonempty strings")
    return value


def classify(data):
    top = object_fields(data, "input", ("schema", "expected", "run"))
    if top["schema"] != SCHEMA:
        raise ValueError("unknown input schema")
    target = object_fields(top["expected"], "expected", ("commit", "environment"))
    run = object_fields(top["run"], "run", ("commit", "job", "environment", "tests"))
    a = commit(target["commit"], "expected.commit")
    b = commit(run["commit"], "run.commit", optional=True)
    revision = "UNKNOWN" if b is None else "MATCH" if a == b else "MISMATCH"
    baseline = environment(target["environment"], "expected.environment")
    recorded = environment(run["environment"], "run.environment", optional=True)
    missing = sorted(set(baseline) - set(recorded))
    differences = sorted(k for k in baseline.keys() & recorded.keys() if baseline[k] != recorded[k])
    env_status = "CHANGED" if differences else "UNKNOWN" if missing else "MATCH"

    job = run["job"]
    if type(job) is not str or job not in JOB_STATES:
        raise ValueError("invalid run.job")
    evidence = run["tests"]
    if evidence is None:
        execution = "NOT_RUN" if job in {"not_started", "skipped"} else "UNKNOWN"
        verdict = "NO_VERDICT"
    else:
        info = object_fields(evidence, "run.tests", ("complete", *COUNTS))
        if type(info["complete"]) is not bool or any(type(info[k]) is not int or info[k] < 0 for k in COUNTS):
            raise ValueError("test counts must be non-negative integers and complete must be boolean")
        if job in {"not_started", "skipped", "queued"}:
            raise ValueError("test receipt conflicts with job that has not run")
        if job == "running" and info["complete"]:
            raise ValueError("complete test receipt conflicts with a running job")
        execution = "RECORDED" if sum(info[k] for k in COUNTS) else "EMPTY"
        if info["failed"] or info["unexpected_successes"]:
            verdict = "TEST_FAILED"
        elif not info["complete"] or not info["passed"] or info["skipped"] or info["expected_failures"]:
            verdict = "INCOMPLETE"
        else:
            verdict = "TEST_PASSED"

    return {
        "schema": "ci-receipt/1",
        "identity": revision,
        "expected_commit": a,
        "run_commit": b,
        "environment": env_status,
        "environment_missing": missing,
        "environment_changed": differences,
        "job": job,
        "test_execution": execution,
        "test_verdict": verdict,
        "qualified": revision == env_status == "MATCH" and job == "success" and verdict == "TEST_PASSED",
    }


def no_duplicates(pairs):
    obj = {}
    for k, v in pairs:
        if k in obj:
            raise ValueError(f"duplicate JSON field: {k}")
        obj[k] = v
    return obj


def reject_constant(value):
    raise ValueError(f"not standard JSON: {value}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--require-qualified", action="store_true")
    args = parser.parse_args(argv)
    try:
        with args.input.open("rb") as source:
            raw = source.read(MAX_INPUT+1)
        if len(raw) > MAX_INPUT:
            raise ValueError("input exceeds 64 KiB")
        data = json.loads(raw.decode("utf-8"), object_pairs_hook=no_duplicates, parse_constant=reject_constant)
        summary = classify(data)
    except (OSError, ValueError, RecursionError) as exc:
        print(f"ci-receipt: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(summary, indent=2, sort_keys=True))
    return int(args.require_qualified and not summary["qualified"])


if __name__ == "__main__":
    raise SystemExit(main())
