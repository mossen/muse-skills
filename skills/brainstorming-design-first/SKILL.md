---
name: brainstorming-design-first
description: "Explore intent, alternatives and tradeoffs and agree a design before building anything creative or complex."
license: MIT
---

# Brainstorming design first

## Understand before proposing

- Ask what outcome matters, who it is for and what constraints are fixed.

- Check memory and existing project work so settled choices are not reopened.

- Name the real problem behind the requested solution.

## Explore alternatives

- Present two or three genuinely different approaches with tradeoffs in cost, time and risk.

- Recommend one approach and say why in plain terms.

- Use `muse.create_options` when the user must pick a direction.

## Agree the design

- Play back the chosen design in sections and let the user correct each one.

- Record decisions, open questions and the first build step.

- Start building only after the design is agreed or the user says to proceed.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Run a ten minute version with one alternative when the task is small but the direction is unclear.
