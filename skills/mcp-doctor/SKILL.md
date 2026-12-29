---
name: mcp-doctor
description: "Diagnose a broken MCP server or connection across config, transport, auth, tool listing and logs, without printing secret values or changing config unapproved."
license: MIT
---

# MCP doctor

Use this when an MCP server will not connect, tools do not appear, or calls fail. Work outside-in, one change at a time, secrets out of the transcript.

Try saying: "My MCP server stopped working, diagnose it"

## Triage in order

1. Confirm scope: which server and client, when it last worked, what changed since (config, update, machine, login).
2. Read config as data: name, command/URL, args, transport (stdio vs HTTP/SSE), env vars present — names only, never values.
3. Check basics: binary exists at the configured path, runtime version fits, URL reachable, port free, working directory right.
4. Check auth without exposing it: token present, not obviously expired, correct account/workspace, required scopes granted. A 401/403 points here; a connection refusal does not.
5. Check tool listing: tools returned, empty list, or handshake error? Each points at a different layer.
6. Read logs around the first failure, not the last retry; quote the decisive line with secrets redacted.

## Fix and verify

- Smallest fix first (path typo, stale lock, wrong transport, re-auth) before reinstalling. Then verify end to end: connects, tools list, one harmless read-only call succeeds.

## Honesty and safety

- Never print, paste or log secret values — API keys, tokens, passwords, session cookies. Refer to them by name and say present/absent/expired.
- Get explicit approval before spawning a configured server command, editing config files, reinstalling or updating packages, reconnecting an account, or deleting caches/logs.
- Never suggest disabling TLS verification, widening permissions or pasting credentials into chat; flag servers that ask for that.
- If the cause is unproven, say which layer is confirmed working and which is still suspect instead of declaring it fixed.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
