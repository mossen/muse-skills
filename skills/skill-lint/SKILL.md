---
name: skill-lint
description: "Audit existing agent skills for frontmatter mismatches, trigger overlap, token bloat, stale counts and missing approval gates, with ranked fixes."
license: MIT
---

# Skill lint

Audit skills that already exist — do not create new ones here. Find why the wrong skill triggers, why none does, and what is quietly unsafe or stale.

Try saying: "Lint my installed skills for trigger conflicts"

## Check structure first

- Verify each folder, frontmatter name and manifest name match exactly, kebab-case throughout.
- Confirm description, title and category agree across files; flag drift between copies.
- Check required sections, licence line and footer are present and unaltered.

## Hunt trigger problems

- Compare descriptions pairwise; list confusion pairs that share keywords or scope.
- Flag vague descriptions ("helps with tasks") and over-broad ones that swallow neighbours.
- Test a few realistic prompts per skill and record which skill actually surfaces.
- Check counts, lists and indexes for stale numbers after additions or removals.

## Measure cost and safety

- Report token/byte size per skill; flag bloat that repeats generic advice.
- Flag unsafe instructions: silent posting, purchasing, deploying, deleting or connecting.
- Confirm every consequential action has an explicit approval gate before it runs.

## Report, then fix with approval

- Rank findings by impact: mis-triggering, then safety, then staleness, then bloat.
- Give the exact file, line and proposed replacement for each fix.
- Get explicit approval before editing, deleting or renaming any skill.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
