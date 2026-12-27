---
name: ship-review-browser-qa
description: "Run a founder style review, real browser QA and ship checklist with evidence before a release or pull request."
license: MIT
---

# Ship review and browser QA

## Review like an owner

- Challenge whether the change solves the right problem and whether scope can shrink.

- Review architecture, data flow, edge cases and the test plan before code review detail.

- Rate design and user experience where the change touches an interface.

## QA in a real browser

- Exercise the main flows in `browser.browse` and capture what actually happens.

- Test empty, error and slow states, not only the happy path.

- Log each bug with steps, expected and observed behaviour and severity.

## Ship with evidence

- Run tests, review the diff and list residual risks before calling it ready.

- Prepare the pull request or release note with what changed and how it was verified.

- Get approval before pushing, merging or deploying anything.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Run QA only with a bug report and no fixes when the user wants a list before changes.
