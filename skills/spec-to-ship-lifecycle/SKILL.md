---
name: spec-to-ship-lifecycle
description: "Run software work through spec, plan, build, test, review and ship stages with a gate at each stage."
license: MIT
---

# Spec to ship lifecycle

## Spec and plan

- Write the spec as observable behaviour with scope and out of scope.

- Break the plan into small tasks with files, steps and verification for each.

- Agree the plan before building when the work is more than a small fix.

## Build and test

- Implement in vertical slices and test each slice as it lands.

- Keep changes small enough to review and revert safely.

- Track progress against the plan and flag drift early.

## Review and ship

- Review the diff against the spec and standards before shipping.

- Run the full relevant test suite and record evidence.

- Ship with a clear summary, risks and rollback path, after approval where needed.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Use only the spec and review gates for small changes so process does not outweigh the work.
