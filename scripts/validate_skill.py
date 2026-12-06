#!/usr/bin/env python3
"""Validate a skill folder's SKILL.md frontmatter and basic structure.

Usage: python scripts/validate_skill.py <path-to-skill-folder> [<path-to-skill-folder> ...]
With no arguments, validates every SKILL.md found under the repo root.
"""
import re
import sys
from pathlib import Path

REQUIRED_FIELDS = ("name", "description")
MAX_BODY_LINES = 500
NAME_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def parse_frontmatter(text: str):
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end == -1:
        return None, text
    raw = text[4:end]
    body = text[end + 4:]
    fields = {}
    current_key = None
    for line in raw.splitlines():
        if line.startswith((" ", "\t")) and current_key:
            fields[current_key] += " " + line.strip()
            continue
        if ":" in line:
            key, _, value = line.partition(":")
            current_key = key.strip()
            fields[current_key] = value.strip()
    return fields, body


def validate_skill(skill_dir: Path) -> list[str]:
    errors = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        return [f"{skill_dir}: missing SKILL.md"]

    text = skill_md.read_text(encoding="utf-8")
    fields, body = parse_frontmatter(text)

    if fields is None:
        return [f"{skill_md}: no valid YAML frontmatter block (must start with '---')"]

    for field in REQUIRED_FIELDS:
        if not fields.get(field):
            errors.append(f"{skill_md}: missing required frontmatter field '{field}'")

    name = fields.get("name", "")
    if name and not NAME_PATTERN.match(name):
        errors.append(
            f"{skill_md}: name '{name}' should be lowercase kebab-case (e.g. 'test-case-generator')"
        )
    if name and name != skill_dir.name:
        errors.append(
            f"{skill_md}: frontmatter name '{name}' does not match folder name '{skill_dir.name}'"
        )

    description = fields.get("description", "")
    if description and len(description) < 40:
        errors.append(
            f"{skill_md}: description is only {len(description)} chars — too short to convey "
            "both what the skill does and when to trigger it"
        )

    body_lines = [l for l in body.splitlines() if l.strip()]
    if len(body_lines) > MAX_BODY_LINES:
        errors.append(
            f"{skill_md}: body is {len(body_lines)} non-blank lines, over the {MAX_BODY_LINES} "
            "guideline — push detail into references/ instead"
        )

    return errors


def find_skill_dirs(root: Path) -> list[Path]:
    return sorted({p.parent for p in root.rglob("SKILL.md") if ".git" not in p.parts})


def main() -> int:
    args = sys.argv[1:]
    if args:
        skill_dirs = [Path(a) for a in args]
    else:
        skill_dirs = find_skill_dirs(Path(__file__).resolve().parent.parent)

    all_errors = []
    for skill_dir in skill_dirs:
        all_errors.extend(validate_skill(skill_dir))

    if all_errors:
        print(f"Found {len(all_errors)} issue(s):\n")
        for err in all_errors:
            print(f"  - {err}")
        return 1

    print(f"All {len(skill_dirs)} skill(s) passed validation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
