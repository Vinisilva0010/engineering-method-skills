#!/usr/bin/env python3
"""Structural check of every skill: frontmatter, required sections and trigger tests.

Usage: python3 scripts/check_skills.py
Exit code 0 when every skill passes, 1 on any problem or when no skill is found.
"""
import pathlib
import re
import sys

REQUIRED = [
    "Input needed",
    "Steps",
    "Hard rules",
    "Known errors and how to avoid them",
    "Stop criterion",
    "Generic example",
]
TESTS = ["Should trigger", "Should not trigger"]


def read(path):
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


def parse_frontmatter(text):
    """Return a dict of single-line keys, or None when the block is missing."""
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        return None
    fields = {}
    for line in text[4:end].split("\n"):
        if not line.strip():
            continue
        m = re.match(r"^([A-Za-z_][\w-]*):[ \t]*(.*)$", line)
        if not m:
            fields.setdefault("_bad", []).append(line)
            continue
        value = m.group(2).strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        fields[m.group(1)] = value
    return fields


def sections(text):
    """Map each '## Heading' (at line start) to the text under it."""
    found = {}
    parts = re.split(r"^## (.+?)[ \t]*$", text, flags=re.M)
    for i in range(1, len(parts), 2):
        found.setdefault(parts[i], parts[i + 1])
    return found


def check(skill_dir):
    name = skill_dir.name
    errors = []
    skill = skill_dir / "SKILL.md"
    tests = skill_dir / "TESTS.md"
    if not skill.is_file():
        return [f"{name}: SKILL.md missing"]
    text = read(skill)

    fm = parse_frontmatter(text)
    if fm is None:
        errors.append(f"{name}: frontmatter block missing")
    else:
        if "_bad" in fm:
            errors.append(f"{name}: frontmatter lines must be single-line 'key: value'")
        extra = set(fm) - {"name", "description", "_bad"}
        if extra:
            errors.append(f"{name}: frontmatter must hold only name and description, found {sorted(extra)}")
        if fm.get("name") != name:
            errors.append(f"{name}: name {fm.get('name')!r} differs from folder")
        desc = fm.get("description", "")
        if "Use " not in desc or "Not for" not in desc:
            errors.append(f"{name}: description must say when to use it ('Use ...') and when not ('Not for ...')")

    found = sections(text)
    for h in REQUIRED:
        if h not in found:
            errors.append(f"{name}: section '## {h}' missing")
        elif not found[h].strip():
            errors.append(f"{name}: section '## {h}' is empty")
    if found.get("Steps", "").strip() and not re.search(r"^1\. \S", found["Steps"], re.M):
        errors.append(f"{name}: steps must be numbered from '1. '")

    if not tests.is_file():
        errors.append(f"{name}: TESTS.md missing")
    else:
        tfound = sections(read(tests))
        for h in TESTS:
            if h not in tfound:
                errors.append(f"{name}: TESTS.md section '## {h}' missing")
            elif not tfound[h].strip():
                errors.append(f"{name}: TESTS.md section '## {h}' is empty")
    return errors


def main():
    root = pathlib.Path(__file__).resolve().parent.parent / "skills"
    if not root.is_dir():
        print(f"FAIL no skills folder at {root}")
        return 1
    dirs = sorted(p for p in root.iterdir() if p.is_dir())
    if not dirs:
        print(f"FAIL no skill folders in {root}")
        return 1
    errors = [e for d in dirs for e in check(d)]
    for e in errors:
        print("FAIL", e)
    print(f"{len(dirs)} skills checked, {len(errors)} problems")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
