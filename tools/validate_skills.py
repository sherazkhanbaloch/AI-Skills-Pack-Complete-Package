#!/usr/bin/env python3
"""Check skill metadata, naming and local Markdown links. No execution of skill code."""
import pathlib
import re
import sys
from build_catalog import ROOT, build

def main():
    errors = []
    seen = set()
    for item in build()["items"]:
        path = ROOT / item["path"]
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", path.parent.name):
            errors.append(f"Invalid directory name: {path}")
        if item["name"] != path.parent.name:
            errors.append(f"Name does not match directory: {path}")
        if not item["description"]:
            errors.append(f"Missing description: {path}")
        if (item["type"], item["name"]) in seen:
            errors.append(f"Duplicate name: {path}")
        seen.add((item["type"], item["name"]))
        text = path.read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^)]+)\)", text):
            if "://" in target or target.startswith("#") or target.startswith("mailto:"):
                continue
            if not (path.parent / target.split("#", 1)[0]).exists():
                errors.append(f"Broken local link: {path}: {target}")
    for error in errors:
        print(error, file=sys.stderr)
    print(f"Checked {len(seen)} entries: {len(errors)} issue(s)")
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
