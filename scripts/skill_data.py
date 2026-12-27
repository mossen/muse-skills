#!/usr/bin/env python3
"""Shared, dependency-free loading of skill folders for tests and benchmarks.

Only the small YAML subset used by this repository is parsed: flat
``key: value`` lines, optionally double-quoted. That is deliberate — the
skill format is intentionally simple, and tests assert it stays that way.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
README = ROOT / "README.md"

_FIELD = re.compile(r"^([a-z_]+):\s*(.*)$")
_FRONTMATTER = re.compile(r"^---\n(.*?)\n---\n", re.S)


def parse_flat_yaml(text: str) -> dict[str, str]:
    """Parse flat ``key: value`` lines; strip one layer of double quotes."""
    fields: dict[str, str] = {}
    for line in text.splitlines():
        match = _FIELD.match(line)
        if match:
            fields[match.group(1)] = match.group(2).strip().strip('"')
    return fields


@dataclass
class Skill:
    folder: Path
    name: str  # folder name (kebab-case, matches skill.yaml and frontmatter)
    yaml: dict[str, str]
    frontmatter: dict[str, str]
    skill_md: str
    skill_yaml_text: str

    @property
    def description(self) -> str:
        return self.yaml.get("description", "")

    @property
    def title(self) -> str:
        return self.yaml.get("title", "")


def load_skill(folder: Path) -> Skill:
    skill_md = (folder / "SKILL.md").read_text(encoding="utf-8")
    skill_yaml_text = (folder / "skill.yaml").read_text(encoding="utf-8")
    match = _FRONTMATTER.match(skill_md)
    frontmatter = parse_flat_yaml(match.group(1)) if match else {}
    return Skill(
        folder=folder,
        name=folder.name,
        yaml=parse_flat_yaml(skill_yaml_text),
        frontmatter=frontmatter,
        skill_md=skill_md,
        skill_yaml_text=skill_yaml_text,
    )


def skill_folders() -> list[Path]:
    if not SKILLS_DIR.is_dir():
        return []
    return sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())


def load_skills() -> list[Skill]:
    return [load_skill(folder) for folder in skill_folders()]


def readme_text() -> str:
    return README.read_text(encoding="utf-8") if README.exists() else ""


def readme_examples() -> dict[str, str]:
    """Map skill name -> "try saying" example from the README tables."""
    examples: dict[str, str] = {}
    row = re.compile(r"\|\s*\[`([a-z0-9-]+)`\]\([^)]*\)\s*\|\s*“([^”]+)”")
    for name, example in row.findall(readme_text()):
        examples[name] = example
    return examples
