---
name: conversation-handoff
description: "Compress a long conversation or project state into a handoff document another agent or person can continue from without re-asking."
license: MIT
---

# Conversation handoff

## Capture state, not transcript

- State the goal, what is done, what is in progress and what is blocked.

- Record decisions with the reason behind each one and who made the call.

- List exact file paths, links, identifiers and commands that the next agent needs.

- Separate verified facts from assumptions and label every assumption.

## Make it resumable

- Write the next three concrete steps in order with the first one ready to start.

- Name open questions and who can answer each one.

- Record limits the user set, such as approvals needed before sending, spending or deleting.

- Keep secrets, codes and card details out of the handoff entirely.

## Deliver and point to it

- Save the handoff beside the project work and link it in your reply.

- Keep it short enough to read in two minutes and link detail instead of pasting it.

- Update the same handoff file on the next handoff rather than creating competing copies.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Add a one paragraph version at the top when the handoff will be pasted into another chat.
