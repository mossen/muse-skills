---
name: git-destructive-command-guardrails
description: "Guard against destructive git commands like force push, hard reset and history rewrites with policy, hooks and safe alternatives."
license: MIT
---

# Git destructive-command guardrails

Stop an agent (or a tired human) from wiping work with one command. Guardrails reduce accidents; they never replace the user's own approval.

Try saying: "Stop my agent from running destructive git commands"

## Name what is forbidden by default

- `push --force` / `--force-with-lease` to shared branches, `reset --hard`, `clean -fd`.
- `branch -D`, `checkout -- .`, `restore .`, rebase/filter-branch history rewrites.
- Deleting tags, stashes or reflogs, and any `--no-verify` bypass of hooks.

## Enforce in layers

- Write the policy where the agent reads it: repo instructions plus a short allow/deny list.
- Add a pre-tool or shell hook that pattern-matches destructive commands and blocks them with an explanation.
- Protect shared branches server-side: no force pushes, required reviews, required checks.
- Test the hook with the exact forbidden commands and confirm each one is stopped.

## Offer the safe alternative every time

- Force push → push a new branch or open a PR; `--force-with-lease` only with approval.
- Hard reset → `git stash`, a backup branch, or `reset --soft` to keep changes.
- Clean → `clean -nd` dry run first, then delete named paths only.
- Before any approved destructive step, record the current HEAD so recovery is one command.

## Honesty and approval gates

- State plainly what guardrails cannot stop (direct shell access, admin rights).
- Every destructive command needs explicit, per-instance user approval — never blanket permission.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
