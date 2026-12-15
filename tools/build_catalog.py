#!/usr/bin/env python3
"""Generate a deterministic, searchable manifest from SKILL.md frontmatter."""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "catalog.json"

def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not match:
        raise ValueError(f"Missing YAML frontmatter: {path}")
    result = {}
    for line in match.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"Invalid metadata line: {path}: {line}")
        key, value = line.split(":", 1)
        result[key.strip()] = value.strip().strip('"').strip("'")
    return result

def build():
    items = []
    for kind in ("skills", "agents"):
        for path in sorted((ROOT / kind).glob("*/SKILL.md")):
            meta = frontmatter(path)
            items.append({"type": kind[:-1], "name": meta.get("name", ""),
                          "description": meta.get("description", ""),
                          "path": path.relative_to(ROOT).as_posix()})
    return {"schema_version": 1, "items": items}

if __name__ == "__main__":
    OUT.write_text(json.dumps(build(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUT}")
