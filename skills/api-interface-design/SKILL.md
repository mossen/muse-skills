---
name: api-interface-design
description: "Design stable public API contracts for REST, GraphQL and service interfaces, covering boundaries, versioning, error shapes and deprecation."
license: MIT
---

# API and interface design

Design the contract other people build against, so it can evolve without breaking them. This is about public surfaces — REST, GraphQL, SDKs, module exports — not internal code structure.

Try saying: "Design a stable API for this feature"

## Start from consumers

- List real callers and the jobs they do; design for those, not for your data model.
- Write example requests and responses first, including the awkward cases.
- Draw the boundary: what is public, what stays private, and who owns each side.

## Make the contract explicit

- Use consistent naming, pagination, filtering, sorting and idempotency keys.
- Define one error shape: stable machine-readable code, human message, retry guidance.
- Specify nullability, optional vs required, units, time zones and limits in writing.
- Prefer additive change: new optional fields over renamed or repurposed ones.

## Version and deprecate deliberately

- State the compatibility promise and versioning scheme before the first release.
- Mark deprecations with a removal date, a migration path and usage telemetry.
- Never silently change semantics; a behaviour change is a breaking change.
- Provide a changelog and contract tests consumers can run against.

## Honesty and approval gates

- Flag guesses about consumer needs; validate with a real caller where possible.
- Get explicit approval before publishing, deploying or breaking an existing contract, and before connecting or installing anything new.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
