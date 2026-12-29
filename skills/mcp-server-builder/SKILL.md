---
name: mcp-server-builder
description: "Design, build and test a Model Context Protocol (MCP) server that wraps an external API, covering tool design, authentication, error handling and local verification."
license: MIT
---

# MCP server builder

Wrap an external API as a small, safe MCP server whose tools an agent can use correctly the first time.

Try saying: "Build an MCP server for this API"

## Design the tool surface

- Read the API docs first: endpoints, auth model, rate limits, pagination, and error shapes.
- Expose few, task-shaped tools rather than mirroring every endpoint. Name them by verb and object.
- Write descriptions that say when to use the tool, what inputs mean, and what comes back.
- Validate inputs with a schema; reject ambiguous requests instead of guessing IDs or defaults.
- Mark read-only versus write tools clearly, and gate destructive operations behind confirmation.

## Build it safely

- Keep credentials in environment variables or a secret store, never in code, logs, or tool output.
- Map API errors to short, actionable messages; never leak tokens or raw stack traces to the model.
- Handle timeouts, retries with backoff, and rate limits; cap page sizes and response length.
- Return structured, trimmed results — the fields the agent needs, not the whole payload.

## Test locally

- Run the server locally and exercise every tool against a sandbox or read-only account.
- Test failure paths: bad input, expired auth, rate limit, empty results.
- Verify tool discovery and descriptions render correctly in the target client.

## Approval gates

- Get explicit approval before connecting the server to a live account, deploying it, or granting write access.
- Explain exactly what data it can read or change before the user approves.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
