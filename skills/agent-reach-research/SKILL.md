---
name: agent-reach-research
description: "Search and read across web, social, video, code and feed sources by routing each platform to the best available Muse route."
license: MIT
---

# Agent reach research

## Route by platform

- Use `browser.search` and `browser.open` for web pages and `social.search` for public social posts.

- Use platform connectors for Instagram, Facebook and Threads links where available.

- Use the live browser for pages that need interaction, sign-in or current state.

## Read the primary source

- Open the original post, video page, repo or feed rather than trusting snippets.

- Capture author, date and link for every claim you will rely on.

- Say which platforms could not be read and why instead of filling gaps.

## Synthesise with receipts

- Group findings by theme and separate firsthand reports from commentary.

- Cite sources inline so the user can check each claim.

- Flag disagreement between sources instead of averaging it away.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Watch a topic with a scheduled check when the user wants new posts surfaced over time.
