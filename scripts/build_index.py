#!/usr/bin/env python3
"""Regenerate the root README skill catalog from each skill's SKILL.md frontmatter.

Reads every skills/*/SKILL.md, parses YAML frontmatter (name, description,
category, version, tags), and rewrites the catalog section of README.md.

Usage:
    python scripts/build_index.py            # rewrite README.md in place
    python scripts/build_index.py --check    # exit 1 if README is out of date (for CI)
"""
import argparse
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO / "skills"
README = REPO / "README.md"

START = "<!-- SKILLS:START -->"
END = "<!-- SKILLS:END -->"


def parse_frontmatter(text: str) -> dict:
    """Minimal YAML frontmatter parser (no external deps)."""
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not m:
        return {}
    fm, block = {}, m.group(1)
    key, buf = None, []
    for line in block.splitlines():
        if re.match(r"^[A-Za-z0-9_-]+\s*:", line):
            if key:
                fm[key] = " ".join(buf).strip()
            key, _, rest = line.partition(":")
            key, buf = key.strip(), [rest.strip()]
        else:
            buf.append(line.strip())
    if key:
        fm[key] = " ".join(buf).strip()

    # Normalize list-style tags: [a, b, c]
    if "tags" in fm:
        t = fm["tags"].strip().strip("[]")
        fm["tags"] = [x.strip() for x in t.split(",") if x.strip()]
    return fm


def collect_skills() -> list[dict]:
    skills = []
    if not SKILLS_DIR.exists():
        return skills
    for d in sorted(SKILLS_DIR.iterdir()):
        skill_md = d / "SKILL.md"
        if not d.is_dir() or d.name.startswith("_") or not skill_md.exists():
            continue
        fm = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        skills.append({
            "folder": d.name,
            "name": fm.get("name", d.name),
            "description": fm.get("description", "").strip(),
            "category": fm.get("category", "uncategorized"),
            "version": fm.get("version", ""),
            "tags": fm.get("tags", []),
        })
    return skills


def short(desc: str, limit: int = 160) -> str:
    """First sentence-ish, trimmed, single line for the table."""
    desc = " ".join(desc.split())
    # Prefer text before the first "Use this" / "Use when" trigger clause.
    for marker in [". Use ", " Use this ", " Use when "]:
        if marker in desc:
            desc = desc.split(marker)[0].rstrip(".") + "."
            break
    if len(desc) > limit:
        desc = desc[:limit].rsplit(" ", 1)[0] + "…"
    return desc.replace("|", "\\|")


def render(skills: list[dict]) -> str:
    if not skills:
        return "_No skills yet._"
    by_cat: dict[str, list[dict]] = {}
    for s in skills:
        by_cat.setdefault(s["category"], []).append(s)

    lines = [f"**{len(skills)} skill{'s' if len(skills) != 1 else ''}**", ""]
    for cat in sorted(by_cat):
        lines.append(f"### {cat.title()}")
        lines.append("")
        lines.append("| Skill | Description | Version |")
        lines.append("| --- | --- | --- |")
        for s in sorted(by_cat[cat], key=lambda x: x["name"]):
            link = f"[`{s['name']}`](skills/{s['folder']}/)"
            lines.append(f"| {link} | {short(s['description'])} | {s['version']} |")
        lines.append("")
    return "\n".join(lines).rstrip()


def build_readme(current: str, catalog: str) -> str:
    block = f"{START}\n{catalog}\n{END}"
    if START in current and END in current:
        return re.sub(
            re.escape(START) + r".*?" + re.escape(END),
            block.replace("\\", "\\\\"),
            current,
            flags=re.DOTALL,
        )
    # No markers yet: append a catalog section.
    return current.rstrip() + "\n\n## Skills\n\n" + block + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="fail if README is stale")
    args = ap.parse_args()

    catalog = render(collect_skills())
    current = README.read_text(encoding="utf-8") if README.exists() else "# Claude Skills\n"
    updated = build_readme(current, catalog)

    if args.check:
        if updated.strip() != current.strip():
            print("README catalog is out of date. Run: python scripts/build_index.py")
            return 1
        print("README catalog is up to date.")
        return 0

    README.write_text(updated, encoding="utf-8")
    n = len(collect_skills())
    print(f"Wrote catalog for {n} skill{'s' if n != 1 else ''} to README.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
