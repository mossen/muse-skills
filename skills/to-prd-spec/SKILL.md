---
name: to-prd-spec
description: "Turn the current conversation and project context into a clear product requirements document ready to build from."
license: MIT
---

# To PRD spec

## Synthesise, do not re-interview

- Read the conversation, memory and project files first and extract what is already decided.

- Ask only about gaps that would change the build, in one short list.

- Separate settled decisions from assumptions and label every assumption.

## Write the PRD

- State the problem, the user and the outcome in plain language at the top.

- Write user stories as observable behaviour rather than implementation detail.

- Record scope, out of scope, constraints, risks and how success will be measured.

- Name the modules or areas touched and the testing approach for each.

## Make it buildable

- Break the work into vertical slices that each deliver visible value.

- Save the PRD beside the project and link it in your reply.

- Offer to turn the slices into tracked tasks or issues next.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Write a one page PRD first when the idea is still small and expand only the sections that earn it.
