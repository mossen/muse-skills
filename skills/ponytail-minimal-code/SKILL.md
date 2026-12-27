---
name: ponytail-minimal-code
description: "Write only the code a task needs by preferring deletion, the standard library and existing features over new abstractions."
license: MIT
---

# Ponytail minimal code

## Climb the ladder of less

- Ask whether the feature needs to exist at all before building it.

- Prefer the standard library, then platform features, then an installed dependency, then new code.

- Reuse code already in the project before adding a parallel implementation.

## Protect the non-negotiables

- Never cut validation, security, error handling for real failure modes or tests to save lines.

- Keep accessibility and data safety intact while removing bloat.

- Flag any shortcut that trades safety for brevity and let the user decide.

## Prove it is enough

- Run the tests and show the smaller change still meets the requirement.

- Report lines removed or avoided only when you actually measured them.

- Review the diff for abstractions with one caller and inline them.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Audit a finished change for deletable code when a first version came out larger than expected.
