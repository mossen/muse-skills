---
name: test-driven-development
description: "Build features and fix bugs test first with a red green refactor loop in vertical slices, when the user wants TDD or a regression test."
license: MIT
---

# Test driven development

## Pick one vertical slice

- Choose the smallest behaviour that proves value end to end rather than a whole layer.

- Write the behaviour in one sentence from the user point of view before writing any test.

- Check how the project already runs tests and reuse that runner and style.

## Red then green

- Write one failing test for that behaviour and run it to watch it fail for the right reason.

- Write the least code that makes it pass and resist adding untested behaviour.

- Run the new test plus the nearby suite so the fix does not break neighbours.

## Refactor with a net

- Refactor only while tests are green and rerun them after each meaningful change.

- Add the next slice as a new failing test and repeat the loop.

- For a bug, reproduce it as a failing test first so the fix is proven and stays proven.

## Report honestly

- State which tests were added, which pass and any behaviour left untested.

- Never claim a test passed without running it in this session.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Write a characterisation test around current behaviour first when legacy code has no tests at all.
