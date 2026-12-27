---
name: improve-codebase-architecture
description: "Scan a codebase for deepening opportunities and present them as a visual report before refactoring, when the user wants architecture improved."
license: MIT
---

# Improve codebase architecture

## Read before judging

- Map the modules, entry points and dependency direction with `muse.exec` search before forming opinions.

- Read the project glossary and decision records so settled choices are not relitigated.

- Note where tests exist and where behaviour has no safety net.

## Find shallow modules

- Look for modules whose interface is nearly as complex as their implementation.

- Apply the deletion test and ask whether removing a module concentrates complexity or only moves it.

- Flag tangled dependencies, duplicated logic and places where one change forces edits in many files.

- Rank candidates by payoff, risk and how often that code changes.

## Present a visual report

- Build an HTML report or widget showing each candidate, the current shape and the deeper shape.

- Give each candidate a plain name, the files involved and the expected benefit.

- Ask the user to pick one candidate before any refactor starts.

## Refactor one slice safely

- Refactor the chosen slice behind existing tests and add tests first where none cover it.

- Keep behaviour identical and verify with the test suite before claiming success.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Start with the most changed files from git history when the codebase is too large to scan whole.
