---
name: web-interface-audit
description: "Audit a web interface against spacing, typography, interaction and accessibility guidelines and fix the highest impact issues."
license: MIT
---

# Web interface audit

## Inspect the real interface

- Open the page or build and view it at phone and desktop widths.

- Walk the main flow with keyboard only and note where focus disappears.

- Check text contrast, tap target size and whether errors explain how to fix them.

## Score the basics

- Check spacing rhythm, type hierarchy, alignment and consistent component states.

- Check forms for labels, helpful errors and forgiving input formats.

- Check loading, empty and error states exist and say something useful.

## Fix by impact

- Fix blockers first such as unreadable text, unusable forms and broken layout.

- Group small polish items into one pass so the page is not churned repeatedly.

- Re-check the same screens after fixes and show before and after where helpful.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Audit the single most used screen first when time is short and apply its fixes as the pattern.
