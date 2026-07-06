#!/usr/bin/env python3
"""Validate and package skills into installable .skill files (zip archives).

Each .skill is a zip of the skill folder with SKILL.md at its root path
(skills/<name>/SKILL.md -> <name>/SKILL.md inside the archive).

Usage:
    python scripts/package.py storm-research       # package one skill
    python scripts/package.py --all                # package every skill
    python scripts/package.py --all --check        # validate only, don't write
"""
import argparse
import re
import sys
import zipfile
from pathlib import Path

from typing import Optional

REPO = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO / "skills"
DIST = REPO / "dist"

REQUIRED_FIELDS = ("name", "description")


def parse_frontmatter(text: str) -> dict:
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not m:
        return {}
    fm = {}
    for line in m.group(1).splitlines():
        mm = re.match(r"^([A-Za-z0-9_-]+)\s*:\s*(.*)$", line)
        if mm:
            fm[mm.group(1).strip()] = mm.group(2).strip()
    return fm


def validate(skill_dir: Path) -> list[str]:
    """Return a list of problems; empty means valid."""
    problems = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        return [f"missing SKILL.md in {skill_dir.name}"]
    fm = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
    for field in REQUIRED_FIELDS:
        if not fm.get(field):
            problems.append(f"{skill_dir.name}: missing required frontmatter '{field}'")
    if fm.get("name") and fm["name"] != skill_dir.name:
        problems.append(
            f"{skill_dir.name}: frontmatter name '{fm['name']}' != folder name '{skill_dir.name}'"
        )
    return problems


def package(skill_dir: Path) -> Path:
    DIST.mkdir(parents=True, exist_ok=True)
    out = DIST / f"{skill_dir.name}.skill"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(skill_dir.rglob("*")):
            if f.is_file():
                arc = Path(skill_dir.name) / f.relative_to(skill_dir)
                z.write(f, arc.as_posix())
    return out


def targets(name: Optional[str]) -> list[Path]:
    if name:
        if name.startswith("_"):
            sys.exit(f"'{name}' is a template/private folder and is not packageable.")
        d = SKILLS_DIR / name
        if not d.is_dir():
            sys.exit(f"No such skill: {name}")
        return [d]
    return [
        d for d in sorted(SKILLS_DIR.iterdir())
        if d.is_dir() and not d.name.startswith("_") and (d / "SKILL.md").exists()
    ]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("skill", nargs="?", help="skill folder name (omit with --all)")
    ap.add_argument("--all", action="store_true", help="package every skill")
    ap.add_argument("--check", action="store_true", help="validate only; do not write .skill files")
    args = ap.parse_args()

    if not args.skill and not args.all:
        ap.error("provide a skill name or --all")

    skills = targets(None if args.all else args.skill)

    all_problems = []
    for d in skills:
        all_problems += validate(d)
    if all_problems:
        print("Validation failed:")
        for p in all_problems:
            print(f"  - {p}")
        return 1
    print(f"Validated {len(skills)} skill(s): OK")

    if args.check:
        return 0

    for d in skills:
        out = package(d)
        print(f"Packaged {d.name} -> {out.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
