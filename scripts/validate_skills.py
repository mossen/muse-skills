#!/usr/bin/env python3
"""Validate Muse skill folders without third-party dependencies."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
README = ROOT / "README.md"
errors = []

if not SKILLS.is_dir():
    errors.append("Missing skills/ directory")
    skill_dirs = []
else:
    skill_dirs = sorted(p for p in SKILLS.iterdir() if p.is_dir())

readme = README.read_text(encoding="utf-8") if README.exists() else ""
seen_names = set()
seen_descriptions = {}

for skill in skill_dirs:
    files = sorted(p.name for p in skill.iterdir())
    if files != ["SKILL.md", "skill.yaml"]:
        errors.append(f"{skill.name}: expected only SKILL.md and skill.yaml, found {files}")
        continue
    for path in skill.iterdir():
        if path.is_symlink():
            errors.append(f"{skill.name}: symlinks are not allowed")
        if path.stat().st_mode & 0o111:
            errors.append(f"{skill.name}: executable files are not allowed")

    yaml_text = (skill / "skill.yaml").read_text(encoding="utf-8")
    fields = {}
    for line in yaml_text.splitlines():
        match = re.match(r"^([a-z_]+):\s*(.*)$", line)
        if match:
            fields[match.group(1)] = match.group(2).strip().strip('"')

    for field in ("name", "title", "description", "category", "include_in_prompt"):
        if not fields.get(field):
            errors.append(f"{skill.name}: missing {field} in skill.yaml")
    if fields.get("name") != skill.name:
        errors.append(f"{skill.name}: skill.yaml name does not match folder")
    if fields.get("include_in_prompt") != "false":
        errors.append(f"{skill.name}: include_in_prompt must be false")
    if len(fields.get("description", "")) < 40:
        errors.append(f"{skill.name}: description is too short to trigger reliably")
    if skill.name in seen_names:
        errors.append(f"{skill.name}: duplicate skill name")
    seen_names.add(skill.name)

    description_key = re.sub(r"\W+", " ", fields.get("description", "").lower()).strip()
    if description_key in seen_descriptions:
        errors.append(f"{skill.name}: duplicate description also used by {seen_descriptions[description_key]}")
    seen_descriptions[description_key] = skill.name

    skill_md = (skill / "SKILL.md").read_text(encoding="utf-8")
    frontmatter = re.match(r"^---\n(.*?)\n---\n", skill_md, re.S)
    if not frontmatter:
        errors.append(f"{skill.name}: SKILL.md must start with YAML frontmatter for npx skills discovery")
    else:
        fm = dict(re.findall(r"^([a-z_]+):\s*(.*)$", frontmatter.group(1), re.M))
        if fm.get("name") != skill.name.replace("_", "-"):
            errors.append(f"{skill.name}: SKILL.md frontmatter name must be the kebab-case folder name")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", fm.get("name", "")):
            errors.append(f"{skill.name}: frontmatter name must be kebab-case")
        if not fm.get("description", "").strip('\"'):
            errors.append(f"{skill.name}: SKILL.md frontmatter missing description")
        if len(fm.get("description", "")) > 1024:
            errors.append(f"{skill.name}: SKILL.md frontmatter description over 1024 chars")
    if len(skill_md.strip()) < 300:
        errors.append(f"{skill.name}: SKILL.md is too short")
    if f"`{skill.name}`" not in readme:
        errors.append(f"{skill.name}: missing from README")

# Check local Markdown links in README.
for target in re.findall(r"\]\(([^)]+)\)", readme):
    if target.startswith(("http://", "https://", "#", "mailto:")):
        continue
    local = target.split("#", 1)[0]
    if local and not (ROOT / local).exists():
        errors.append(f"README: broken local link {target}")

if errors:
    print("Skill validation failed:")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print(f"Validated {len(skill_dirs)} Muse skills successfully.")
