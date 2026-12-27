---
name: interactive-prototype
description: "Build a throwaway interactive prototype to validate a UI design or state logic before full implementation."
license: MIT
---

# Interactive prototype

## Name the question

- Write the one question the prototype must answer, such as whether a flow feels clear or a state model holds.

- Cut every feature that does not help answer that question.

- Use fake data that looks real enough to judge the design.

## Build the smallest real thing

- Build it as a Muse space or HTML widget so the user can click it immediately.

- Make the main interaction genuinely work rather than showing static screens.

- Keep the code disposable and say so, so nobody mistakes it for production code.

## Learn and decide

- Ask the user to try the main flow and say where it felt wrong.

- Record what was learned, what changed and whether to build it properly, revise or drop it.

- Save the decision and the prototype link together in the project notes.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Prototype the riskiest interaction alone when the rest of the design is already settled.
