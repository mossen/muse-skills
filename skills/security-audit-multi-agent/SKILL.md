---
name: security-audit-multi-agent
description: "Audit code and configuration for security flaws in phases with independently checked findings ranked by severity."
license: MIT
---

# Security audit multi agent

## Scope the audit

- Name the assets, entry points, trust boundaries and data that matter most.

- Read configuration and dependency lists alongside application code.

- Keep the audit read only unless the user approves fixes.

## Hunt by category

- Check authentication, authorisation, injection, secrets handling and unsafe defaults.

- Check dependencies for known vulnerable versions and unused risky packages.

- Use subagents in parallel for separate areas on large codebases and merge findings yourself.

## Verify and report

- Confirm each finding in code or configuration before reporting it as real.

- Rank by exploitability and impact with file, line and a concrete fix.

- Separate confirmed flaws from hardening suggestions and false positives you ruled out.

- Never print secret values found during the audit.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Audit only the changed diff before a release when a full audit is too large for the moment.
