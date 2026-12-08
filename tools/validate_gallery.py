#!/usr/bin/env python3
from __future__ import annotations
import json, pathlib, re, sys
from urllib.parse import unquote

ROOT=pathlib.Path(__file__).resolve().parents[1]
GALLERY=ROOT/"research/gallery"
PROJECTS=GALLERY/"projects"
expected=[
    *(f"F{i:02}" for i in range(1,21)),
    *(f"Q{i:02}" for i in range(1,53)),
    *(f"N{i:02}" for i in range(1,9)),
]
errors=[]
for ident in expected:
    p=PROJECTS/f"{ident}.md"
    if not p.is_file():
        errors.append(f"missing dossier: {p.relative_to(ROOT)}")
actual=sorted(p.stem for p in PROJECTS.glob("*.md"))
unexpected=sorted(set(actual)-set(expected))
if unexpected:
    errors.append("unexpected dossier IDs: "+",".join(unexpected))

link_re=re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
checked=0
for p in [GALLERY/"README.md",*sorted(PROJECTS.glob("*.md"))]:
    text=p.read_text(encoding="utf-8")
    for raw in link_re.findall(text):
        target=raw.strip().split()[0].strip("<>").split("#",1)[0].split("?",1)[0]
        if (
            not target
            or target.startswith("#")
            or re.match(r"^[a-z][a-z0-9+.-]*://",target,re.I)
            or target.startswith("mailto:")
        ):
            continue
        checked+=1
        q=(p.parent/unquote(target)).resolve()
        try:
            q.relative_to(ROOT.resolve())
        except ValueError:
            errors.append(f"path escapes repository: {p.relative_to(ROOT)} -> {target}")
            continue
        if not q.exists():
            errors.append(f"broken local link: {p.relative_to(ROOT)} -> {target}")

if checked < 300:
    errors.append(f"too few local links checked: {checked}")

for rel in ["research/gallery/charts.json","research/gallery/frontier-results.json"]:
    try:
        json.loads((ROOT/rel).read_text(encoding="utf-8"))
    except Exception as e:
        errors.append(f"invalid JSON {rel}: {e}")

for ident in expected:
    g=GALLERY/"graphics"/f"{ident}.svg"
    if not g.is_file():
        errors.append(f"missing diagram: {g.relative_to(ROOT)}")

print(json.dumps({
    "expected_dossiers":80,
    "present_dossiers":sum((PROJECTS/f"{i}.md").is_file() for i in expected),
    "local_links_checked":checked,
    "errors":errors,
},indent=2,ensure_ascii=False))
if errors:
    sys.exit(1)
