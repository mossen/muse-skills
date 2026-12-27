---
name: codebase-knowledge-graph
description: "Turn a codebase with its docs and schemas into a queryable map of modules, dependencies and concepts."
license: MIT
---

# Codebase knowledge graph

## Inventory the sources

- List code, docs, schemas and config that define how the system works.

- Exclude generated files, vendored code and secrets from the map.

- Note entry points and the main data flows before mapping detail.

## Build the graph

- Extract modules, key functions, data stores and external services as nodes.

- Record dependencies and calls between them with file references as evidence.

- Link concepts from docs to the code that implements them and flag where docs and code disagree.

## Answer from the map

- Use the graph to answer where a behaviour lives and what a change would touch.

- Show the relevant subgraph as a diagram or widget rather than dumping the whole map.

- Update the map after large changes so answers stay trustworthy.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Map one subsystem deeply first when the whole codebase is too large for a first pass.
