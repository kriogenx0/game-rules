#!/usr/bin/env python3
"""Checks the repo before it is published: every rule and guide is listed in
index.json and every listed one exists, slugs match file names, the versions in
index.json and package.json match the newest CHANGELOG.md version, and every
relative link points at a file that exists in the same folder. Exits 1 with a
list of problems."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APPLIES = {"2d", "2d-realistic", "3d"}
KINDS = {"requirements", "ideas", "how-to"}
problems = []

index = json.loads((ROOT / "index.json").read_text())
listed = {}
for rule in index["rules"] + index["guides"]:
    for key in ("slug", "title", "description", "path", "applies"):
        if not rule.get(key):
            problems.append(f"index.json: {rule.get('slug', '?')} has no {key}")
    path = rule.get("path", "")
    if rule.get("slug") and Path(path).name != f"{rule['slug']}.md":
        problems.append(f"index.json: slug {rule['slug']} doesn't match {path}")
    if set(rule.get("applies", [])) - APPLIES:
        problems.append(f"index.json: {rule['slug']} has unknown applies values (known: {sorted(APPLIES)})")
    folder = "guides" if rule in index["guides"] else "rules"
    if Path(path).parent.as_posix() != folder:
        problems.append(f"index.json: {path} is listed under {folder}")
    if folder == "guides" and rule.get("kind") not in KINDS:
        problems.append(f"index.json: {rule.get('slug', '?')} has an unknown kind (known: {sorted(KINDS)})")
    if path in listed:
        problems.append(f"index.json: {path} is listed twice")
    listed[path] = rule

files = {f"{d}/{p.name}" for d in ("rules", "guides") for p in (ROOT / d).glob("*.md")}
for path in sorted(files - set(listed)):
    problems.append(f"{path} is not listed in index.json")
for path in sorted(set(listed) - files):
    problems.append(f"index.json lists {path}, which doesn't exist")

changelog = (ROOT / "CHANGELOG.md").read_text()
m = re.search(r"^## v(\d+\.\d+\.\d+) ", changelog, re.M)
if not m:
    problems.append("CHANGELOG.md has no released version (## vX.Y.Z (date))")
else:
    for name, version in (("index.json", index.get("version")),
                          ("package.json", json.loads((ROOT / "package.json").read_text()).get("version"))):
        if m.group(1) != version:
            problems.append(f"{name} version {version} doesn't match CHANGELOG.md v{m.group(1)}")

for path in sorted(files):
    text = (ROOT / path).read_text()
    if not text.startswith("# "):
        problems.append(f"{path} doesn't start with a # title")
    elif path in listed and path.startswith("rules/") and text.splitlines()[0][2:] != listed[path]["title"]:
        problems.append(f"{path} title doesn't match its index.json title")
    for target in re.findall(r"\]\(([^)#:\s]+\.md)(?:#[^)]*)?\)", text):
        if f"{Path(path).parent.as_posix()}/{target}" not in files:
            problems.append(f"{path} links to {target}, which doesn't exist")

if problems:
    print("\n".join(f"FAIL: {p}" for p in problems))
    sys.exit(1)
print(f"ok: {len(index['rules'])} rules, {len(index['guides'])} guides, version {index['version']}")
