---
name: karpathy-coding-principles
description: "Apply four coding principles that prevent common agent mistakes, covering assumptions, simplicity, surgical changes and verifiable goals."
license: MIT
---

# Karpathy coding principles

## Think before coding

- State assumptions explicitly and ask when an assumption could change the result.

- Surface simpler interpretations and tradeoffs instead of silently picking one.

- Read the relevant code before writing new code.

## Keep it simple and surgical

- Write the minimum code that solves the stated problem and nothing speculative.

- Touch only what the task requires and match the existing style.

- Remove only the dead code your own change created.

## Work to verifiable goals

- Turn each task into a check that can pass or fail, such as a test or a measured result.

- Loop until the check passes and report the evidence.

- Say plainly when a goal cannot be verified and what remains uncertain.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Apply the same four principles to writing and business plans by naming assumptions and success checks first.
