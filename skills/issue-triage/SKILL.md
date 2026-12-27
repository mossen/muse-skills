---
name: issue-triage
description: "Move issues, bug reports and requests through clear triage states and turn them into agent ready briefs."
license: MIT
---

# Issue triage

## Sort into states

- Put each item into one state such as needs info, ready, in progress, blocked or wont fix.

- Merge duplicates and link them to the surviving item instead of deleting history.

- Separate bugs, feature requests and questions because they need different next steps.

## Make each item actionable

- Write the problem, who it affects, how to reproduce it and what done looks like.

- Add severity from user impact and frequency rather than from who shouted loudest.

- Ask for missing reproduction details once, in a single list.

## Produce agent ready briefs

- Turn ready items into briefs a subagent can execute without extra context.

- Include file paths, constraints, tests to run and what not to touch.

- Track the queue in the project tracker or a Muse tracked item so state survives the chat.

- Report counts by state and the top three items needing a human decision.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Triage only the newest batch first when the backlog is too large to clear in one pass.
