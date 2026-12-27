---
name: code-review-two-axis
description: "Review a diff on two axes in parallel, standards compliance and spec adherence, with findings ranked by severity."
license: MIT
---

# Code review two axis

## Read the change in context

- Read the diff plus the spec, issue or plan it claims to implement.

- Check the surrounding code so findings fit existing patterns rather than personal taste.

- Note test changes separately from behaviour changes.

## Review on two axes

- Check standards such as correctness, security, error handling, naming and test quality.

- Check spec adherence such as missing requirements, extra scope and changed behaviour nobody asked for.

- Run the two checks in parallel with subagents on large diffs and merge the findings yourself.

## Report usefully

- Rank findings by severity and give file, line, problem and a concrete fix for each.

- Separate blocking issues from suggestions and say plainly when the change is good to merge.

- Verify claims by running tests or reading the code rather than asserting from the diff alone.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Review only the riskiest files first when the diff is too large for one pass and say what was skipped.
