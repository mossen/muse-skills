---
name: understand-unfamiliar-codebase
description: "Build a guided map of an unfamiliar codebase so a new developer can explore, search and ask questions about it."
license: MIT
---

# Understand unfamiliar codebase

## Orient first

- Find entry points, build and run commands, and the main user flows.

- Identify the layers, key modules and where data is stored.

- Note conventions for tests, errors and configuration from real examples.

## Create the guided map

- Write a tour that follows one request or feature end to end through the code.

- Link each stop to exact files and functions with a plain explanation.

- Flag risky, fragile or poorly tested areas a newcomer should treat carefully.

## Answer and deepen

- Answer questions from the map and verify against code before asserting.

- Add newly explored areas to the map so knowledge compounds.

- Suggest a safe first change that teaches the codebase without high risk.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Trace one bug or feature through the code as the tour when the user has a concrete task.
