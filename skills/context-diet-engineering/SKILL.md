---
name: context-diet-engineering
description: "Curate what an AI agent sees — rules, specs, files and errors — to cut token bloat and prevent drift, measuring context size and behaviour before and after."
license: MIT
---

# Context diet engineering

An agent that sees everything remembers nothing well. Curate its context so the right facts are present and the noise is gone.

Try saying: "Put my agent context on a diet, it keeps drifting"

For Muse's own seven self-files (IDENTITY.md, SOUL.md, USER.md, MEMORY.md, AGENTS.md, TOOLS.md, HEARTBEAT.md), use agent-self-files instead — it has stricter rules for an agent editing its own instructions.

## Audit what the agent sees

- Inventory every input: system rules, project specs, memory files, tool descriptions, pasted logs, retrieved documents.
- Measure size in tokens or bytes per source, and how often each is actually used.
- Flag contradictions between sources; conflicting rules are a common cause of drift.
- Note stale facts: old decisions, dead paths, superseded instructions still being loaded.

## Cut and restructure

- Keep always-on context to identity, hard constraints, and pointers. Move detail behind on-demand loading.
- Replace prose repetition with one canonical statement and links to it.
- Summarise long histories into decisions and open items; archive the raw transcript.
- Trim tool output and error logs to the lines that change the next action.
- Give files clear names and one job each, so retrieval pulls the right one.

## Prevent drift

- Pin non-negotiables where they cannot be summarised away, and restate them at task start.
- Date-stamp decisions and mark superseded ones, so old guidance stops competing.
- Add a short "current state" note the agent updates instead of re-deriving it.

## Measure before and after

- Record context size and run the same few representative tasks before and after the diet.
- Compare correctness, drift incidents, and tokens used; report regressions honestly.
- Get approval before deleting memory files or rewriting shared rules; archive rather than destroy.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
