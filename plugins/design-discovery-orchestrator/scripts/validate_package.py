#!/usr/bin/env python3
"""Validate the skills-only plugin package without third-party dependencies."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


COMMON_KEYS = (
    "name",
    "version",
    "description",
    "author",
    "homepage",
    "repository",
    "license",
    "keywords",
    "skills",
)


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def load_json(path: Path) -> dict:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        fail(f"cannot read valid JSON from {path}: {exc}")
    if not isinstance(value, dict):
        fail(f"manifest must contain an object: {path}")
    return value


def frontmatter(path: Path) -> tuple[str, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail(f"missing YAML frontmatter: {path}")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        fail(f"unterminated YAML frontmatter: {path}")
    block = match.group(1)
    name = re.search(r"^name:\s*([^\n]+)$", block, re.MULTILINE)
    description = re.search(r"^description:\s*(.+)$", block, re.MULTILINE)
    if not name or not description:
        fail(f"frontmatter requires name and description: {path}")
    if "TODO" in text:
        fail(f"unfinished placeholder found: {path}")
    return name.group(1).strip(), description.group(1).strip()


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    portable = load_json(root / "plugin.json")
    codex = load_json(root / ".codex-plugin" / "plugin.json")

    if not portable.get("$schema"):
        fail("portable plugin.json must declare the Agent Plugins schema")
    for key in COMMON_KEYS:
        if portable.get(key) != codex.get(key):
            fail(f"manifest drift for '{key}' between plugin.json and .codex-plugin/plugin.json")

    skills = sorted((root / "skills").glob("*/SKILL.md"))
    if not skills:
        fail("no skills/<name>/SKILL.md found")
    for skill in skills:
        skill_name, description = frontmatter(skill)
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", skill_name):
            fail(f"invalid skill name '{skill_name}' in {skill}")
        if not description:
            fail(f"empty skill description: {skill}")

    print(f"Package valid: {len(skills)} skill(s), manifests synchronized")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
