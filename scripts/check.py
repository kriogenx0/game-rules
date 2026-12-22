#!/usr/bin/env python3
"""Checks the repo before it is published: every rule is listed in index.json
and every listed rule exists, slugs match file names, the manifest version
matches the newest CHANGELOG.md version, and every relative link between
rules points at a rule that exists. Exits 1 with a list of problems."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APPLIES = {"2d", "2d-realistic", "3d"}
problems = []

index = json.loads((ROOT / "index.json").read_text())
listed = {}
for rule in index["rules"]:
    for key in ("slug", "title", "description", "path", "applies"):
        if not rule.get(key):
            problems.append(f"index.json: {rule.get('slug', '?')} has no {key}")
    path = rule.get("path", "")
    if rule.get("slug") and Path(path).name != f"{rule['slug']}.md":
        problems.append(f"index.json: slug {rule['slug']} doesn't match {path}")
    if set(rule.get("applies", [])) - APPLIES:
        problems.append(f"index.json: {rule['slug']} has unknown applies values (known: {sorted(APPLIES)})")
    if path in listed:
        problems.append(f"index.json: {path} is listed twice")
    listed[path] = rule

files = {f"rules/{p.name}" for p in (ROOT / "rules").glob("*.md")}
for path in sorted(files - set(listed)):
    problems.append(f"{path} is not listed in index.json")
for path in sorted(set(listed) - files):
    problems.append(f"index.json lists {path}, which doesn't exist")

changelog = (ROOT / "CHANGELOG.md").read_text()
m = re.search(r"^## v(\d+\.\d+\.\d+) ", changelog, re.M)
if not m:
    problems.append("CHANGELOG.md has no released version (## vX.Y.Z (date))")
elif m.group(1) != index.get("version"):
    problems.append(f"index.json version {index.get('version')} doesn't match CHANGELOG.md v{m.group(1)}")

for path in sorted(files):
    text = (ROOT / path).read_text()
    if not text.startswith("# "):
        problems.append(f"{path} doesn't start with a # title")
    elif path in listed and text.splitlines()[0][2:] != listed[path]["title"]:
        problems.append(f"{path} title doesn't match its index.json title")
    for target in re.findall(r"\]\(([^)#:\s]+\.md)(?:#[^)]*)?\)", text):
        if f"rules/{target}" not in files:
            problems.append(f"{path} links to {target}, which doesn't exist")

if problems:
    print("\n".join(f"FAIL: {p}" for p in problems))
    sys.exit(1)
print(f"ok: {len(files)} rules, version {index['version']}")
