#!/usr/bin/env python3
"""Structural check of every skill: frontmatter, required sections and trigger tests.

Usage: python3 scripts/check_skills.py   (exit code 1 on any problem)
"""
import pathlib
import re
import sys

REQUIRED = [
    "## Input needed",
    "## Steps",
    "## Hard rules",
    "## Known errors and how to avoid them",
    "## Stop criterion",
    "## Generic example",
]
TESTS = ["## Should trigger", "## Should not trigger"]


def check(skill_dir: pathlib.Path) -> list[str]:
    errors = []
    skill = skill_dir / "SKILL.md"
    tests = skill_dir / "TESTS.md"
    if not skill.is_file():
        return [f"{skill_dir.name}: SKILL.md missing"]
    text = skill.read_text(encoding="utf-8")
    m = re.match(r"^---\nname: (.+)\ndescription: (.+)\n---\n", text)
    if not m:
        errors.append(f"{skill_dir.name}: frontmatter must be name and description only")
    else:
        if m.group(1).strip() != skill_dir.name:
            errors.append(f"{skill_dir.name}: name '{m.group(1)}' differs from folder")
        desc = m.group(2)
        if "Use " not in desc or "Not for" not in desc:
            errors.append(f"{skill_dir.name}: description must say when to use and when not")
    for h in REQUIRED:
        if h not in text:
            errors.append(f"{skill_dir.name}: section '{h}' missing")
    steps = text.split("## Steps", 1)[-1].split("\n## ", 1)[0]
    if not re.search(r"^1\. ", steps, re.M):
        errors.append(f"{skill_dir.name}: steps must be numbered")
    if not tests.is_file():
        errors.append(f"{skill_dir.name}: TESTS.md missing")
    else:
        t = tests.read_text(encoding="utf-8")
        for h in TESTS:
            if h not in t:
                errors.append(f"{skill_dir.name}: TESTS.md section '{h}' missing")
    return errors


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent / "skills"
    dirs = sorted(p for p in root.iterdir() if p.is_dir())
    errors = [e for d in dirs for e in check(d)]
    for e in errors:
        print("FAIL", e)
    print(f"{len(dirs)} skills checked, {len(errors)} problems")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
