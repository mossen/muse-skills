---
name: domain-modeling
description: "Build and refine a project domain model, glossary and decision records so names in code and conversation match the business."
license: MIT
---

# Domain modeling

## Extract the language

- Collect the nouns and verbs the user and the codebase actually use.

- Flag terms that mean two things and different terms that mean the same thing.

- Ask which word the business uses with customers and prefer that word.

## Model the core

- Define each core entity with its identity, lifecycle and the rules that must always hold.

- Map relationships and ownership so it is clear which part of the system may change what.

- Walk through three real scenarios against the model and fix where it breaks.

## Write it down

- Save a glossary with one precise definition per term and an example.

- Record hard to reverse decisions with options considered and the reason for the choice.

- Update the model in the same turn a decision changes it so docs never drift.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Model one bounded area deeply first when the whole business is too large for one pass.
