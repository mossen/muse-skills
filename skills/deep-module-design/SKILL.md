---
name: deep-module-design
description: "Design modules with small interfaces hiding significant complexity so code stays testable and easy to change."
license: MIT
---

# Deep module design

## Design the interface first

- Write the smallest interface that serves real callers and hide everything else.

- Name the module after the capability it offers rather than the technology inside.

- List what callers must know and cut anything they should not need to know.

## Check depth

- Ask whether the interface is much simpler than the implementation behind it.

- Apply the deletion test and redesign when removing the module only moves complexity around.

- Keep dependencies pointing one way and pass collaborators in rather than reaching out.

## Make it testable

- Test through the public interface so internals can change freely.

- Provide a fake or in memory version where callers need one for tests.

- Write one usage example that shows the intended path and one that shows a misuse to avoid.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Sketch two interface options and compare caller code when the right boundary is unclear.
