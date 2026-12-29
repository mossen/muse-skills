---
name: merge-conflict-resolution
description: "Resolve in-progress merge and rebase conflicts semantically, preserving both sides' intent and verifying with tests."
license: MIT
---

# Merge conflict resolution

Resolve a merge or rebase already in progress by understanding what each side meant — never by blindly picking ours or theirs.

Try saying: "Resolve these merge conflicts properly"

## Understand before touching anything

- Check status: which operation is in progress, which files conflict, what is already staged.
- For each conflict, read both versions plus the common ancestor and the commits behind them.
- State each side's intent in one sentence; if you cannot, ask before resolving.

## Resolve semantically

- Combine intents: keep both features, reconcile renamed symbols, merge config keys.
- Watch for silent breakage: duplicated definitions, dropped imports, half-applied renames.
- In lockfiles and generated files, regenerate from the merged source instead of hand-merging.
- Keep the diff minimal; do not refactor unrelated code mid-merge.

## Verify the result

- Build, run the test suite, and run the specific tests covering both sides' changes.
- Grep for leftover conflict markers and for symbols each side introduced.
- Summarise per file what each side wanted and how the resolution preserves it.

## Honesty and approval gates

- Flag any conflict where intent is genuinely incompatible; present options, do not guess.
- Get explicit approval before aborting the merge, discarding a side, or force-pushing the result.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
