---
name: skill-creator-evals
description: "Create or improve a Muse skill and test whether it triggers and performs better than working without it."
license: MIT
---

# Skill creator with evals

## Define the job

- Name the repeated job, the trigger phrases and the outcome that counts as success.

- Search existing Muse skills first and improve the closest one instead of duplicating it.

- Write the description so skill search can find it from how users actually ask.

## Write the skill

- Save `SKILL.md` and `skill.yaml` under `~/workspace/custom-skills/<name>/` following the Muse template.

- Teach choices, checks and failure modes rather than restating general rules.

- Keep secrets and personal facts out of the skill entirely.

## Test it honestly

- Run trigger checks with `muse.skill_search` using natural phrasings.

- Try the skill on a harmless real task and compare against the result without it.

- Fix the description when it fails to trigger and fix the method when output quality slips.

- Report what was tested and what remains untested.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Turn a workflow you just did well into a skill while the steps are still fresh.
