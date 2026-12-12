"""Fail-closed minimum policy for tracked GitHub Actions files.

Textual audit only; not a full YAML parser, dependency scan or release approval.
"""
from __future__ import annotations
import json
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[1]
USES = re.compile(r"(?m)^\s*-\s*uses:\s*([^\s#]+)")
SHA_ACTION = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.\-/]+@[a-fA-F0-9]{40}$")
NEXT_STEP = re.compile(r"(?m)^\s*-\s*(?:uses|run|name):")

def check_text(name: str, data: str) -> list[str]:
    issues = []
    if not re.search(r"(?m)^permissions:\s*$", data):
        issues.append("missing explicit top-level permissions")
    if not re.search(r"(?m)^\s{2}contents:\s*read\s*(?:#.*)?$", data):
        issues.append("expected read-only contents permission")
    if re.search(r"(?m)^\s*permissions:\s*write-all\b", data) or re.search(r"(?m)^\s*[a-z_-]+:\s*write\s*(?:#.*)?$", data):
        issues.append("write permission requires separate release review")
    if re.search(r"\bpull_request_target\b", data):
        issues.append("unsafe pull_request_target trigger")
    for match in USES.finditer(data):
        reference = match.group(1)
        if not SHA_ACTION.fullmatch(reference):
            issues.append("mutable or unsupported action reference: " + reference)
        if reference.startswith("actions/checkout@"):
            tail = data[match.end():]
            next_step = NEXT_STEP.search(tail)
            scope = tail[:next_step.start()] if next_step else tail
            if not re.search(r"(?m)^\s+persist-credentials:\s*false\s*(?:#.*)?$", scope):
                issues.append("checkout must set persist-credentials: false")
    return issues

def audit(root: pathlib.Path = ROOT) -> dict:
    paths = subprocess.check_output(
        ["git", "ls-files", "-z", "--", ".github/workflows/*.yml", ".github/workflows/*.yaml"],
        cwd=root,
    ).decode().split("\0")
    entries = []
    for name in filter(None, paths):
        path = root / name
        issues = ["workflow is missing or symlinked"] if path.is_symlink() or not path.is_file() else check_text(name, path.read_text(encoding="utf-8"))
        entries.append({"path": name, "issues": issues})
    return {"schema":"CSU-WORKFLOW-POLICY/1", "count":len(entries), "workflows":entries, "ok":bool(entries) and not any(x["issues"] for x in entries), "scope":"tracked YAML Actions references and token policy only; does not parse shell or prove dependency safety"}

if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["ok"] else 1)
