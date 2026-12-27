---
name: grill-me-plan-stress-test
description: "Interview the user relentlessly about a plan or design until every branch of the decision tree is resolved, when they ask to be grilled or stress tested."
license: MIT
---

# Grill me plan stress test

## Map the decision tree

- Write down the goal, the constraints and every open decision you can see before asking anything.

- Order decisions so earlier answers settle later ones instead of asking in random order.

- Check memory and the relevant files first so you never ask what the user already told you.

## Ask one sharp question at a time

- Ask one question per message and give your recommended answer with the reason behind it.

- Use `muse.create_options` when the answer is a small bounded choice.

- Push on the weakest assumption next, such as cost, demand, time, skill or who does the work.

- Name the consequence of each option in plain numbers where numbers exist.

## Close every branch

- Keep a running list of settled decisions and decisions still open.

- Stop when the remaining unknowns would not change the plan or can only be settled by trying.

- Play back the full plan as settled, with the risks that remain and the first concrete step.

- Save durable decisions to memory or the project file only after the user confirms them.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Run a lighter version with five questions when the user wants a sanity check rather than a full grilling.
