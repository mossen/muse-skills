---
name: ci-cd-quality-gates
description: "Build CI/CD pipelines with test, lint and security quality gates, plus deployment and rollback strategy."
license: MIT
---

# CI/CD quality gates

Build a pipeline that catches real problems fast, blocks bad releases, and makes deploying boring and reversible.

Try saying: "Set up CI quality gates for this repo"

## Map the current state

- Inventory existing tests, linters, type checks, build steps and deploy targets.
- Time each step; put fast checks first so failures surface in minutes, not half an hour.
- Note flaky tests explicitly — quarantine and fix them, never silently retry forever.

## Layer the gates

- On every push: format/lint, type check, unit tests, build.
- On pull request: integration tests, dependency and secret scanning, coverage floor.
- Before release: end-to-end smoke tests, artefact signing, changelog check.
- Make required checks actually required in branch protection; a gate anyone can bypass is decoration.

## Deploy and roll back safely

- Use staging that mirrors production, then progressive rollout (canary or percentage).
- Define automatic rollback triggers: error rate, latency, failed health checks.
- Keep migrations backward-compatible so old and new code can run side by side.
- Practise rollback once before you need it; document the exact commands.

## Honesty and approval gates

- Report gate results as they are; never weaken a threshold just to go green without saying so.
- Get explicit approval before changing pipeline configuration, branch protection, secrets, or deploying to production.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
