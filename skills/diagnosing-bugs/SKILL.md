---
name: diagnosing-bugs
description: "Run a disciplined diagnosis loop for hard bugs and performance regressions with tight feedback loops."
license: MIT
---

# Diagnosing bugs

## Reproduce first

- Get a reliable reproduction or the closest failing signal before changing code.

- Record exact steps, inputs, environment and the observed versus expected result.

- Shrink the reproduction to the smallest case that still fails.

## Hypothesise and instrument

- Write two or three competing explanations and what evidence would separate them.

- Add targeted logging or a failing test that distinguishes the hypotheses.

- Change one variable at a time and keep notes on what each test ruled out.

## Fix and lock it in

- Fix the root cause rather than the symptom and explain the mechanism in plain words.

- Add a regression test that fails without the fix and passes with it.

- Run the nearby test suite and report what was verified and what remains uncertain.

## When stuck

- Bisect recent changes or compare against a known good version.

- Ask the user for the one missing fact that blocks progress instead of guessing in circles.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Timebox the first loop and report findings when a bug cannot be reproduced on demand.
