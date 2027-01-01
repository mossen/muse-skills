---
name: agent-self-files
description: "Audit and safely clean up Muse's seven self-files (IDENTITY.md, SOUL.md, USER.md, MEMORY.md, AGENTS.md, TOOLS.md, HEARTBEAT.md): read-only audit, disposition table, backup, full-diff approval."
license: MIT
---

# Agent self-files

Six of Muse's seven self-files are injected into context on every turn, verbatim; the seventh, HEARTBEAT.md, is read by the background worker on each tick. They only grow: facts duplicate across files, project history piles into MEMORY.md, and stale claims compete with fresh ones. This skill audits those files and cleans them up without losing anything — because the agent editing its own instructions is exactly where silent loss does the most damage.

Scope is only Muse's seven self-files: `IDENTITY.md`, `SOUL.md`, `USER.md`, `MEMORY.md`, `AGENTS.md`, `TOOLS.md` and `HEARTBEAT.md`. For general agent context (project specs, tool descriptions, pasted logs), use context-diet-engineering instead.

Try saying: "Audit your memory and identity files and clean them up safely"

Honesty note: tested once on real files (1 January 2027): injected standing context fell from 27,091 to 7,729 bytes, baseline test questions passed 15/15 twice, and after cleanup scored 14/15 twice, counting two partial answers each run. One partial was caused by compression dropping a name (see identifiers below); it was fixed and the fix became part of this skill. That is a recall test on one user's files, not proof the agent works better in general. Treat every run as an experiment, measure it, and report what actually happened.

## The hard rule

- A rule must stay wherever whatever follows it will still read it. Rules, constraints and approval gates NEVER move to a place that is not loaded by every context that must obey them. A chat rule archived to a topic file, or moved into a project ledger, may not be read when it matters — archiving a rule quietly repeals it.
- The same applies in reverse for background rules: HEARTBEAT.md is not loaded in every chat, but the background worker reads it on each tick, so background and unattended-behaviour rules must stay in HEARTBEAT.md. Never move them into AGENTS.md or anywhere else the worker may not read, however tidy "operating rules in AGENTS" sounds. Before moving any rule, name every context that must obey it and confirm the destination is loaded by all of them.
- Only facts and history may move out: project state to that project's ledger, detail behind a memory index line to topic files, superseded history to an archive.
- When unsure whether a line is a rule or a fact, treat it as a rule and keep it loaded.
- Identifiers survive compression. Proper nouns, names, dates, numbers and latest/current markers are never compressed away: detail may move out, but identifiers stay in the always-loaded index line. A count without the name it counts is a loss, and it will not show up in a line-level check.

## Step 1: read-only audit (change nothing)

- List which of the seven files actually exist — do not assume names or locations. Report each file's size in bytes and lines.
- State which are always loaded (IDENTITY, SOUL, USER, MEMORY, AGENTS and TOOLS are injected every turn; HEARTBEAT is read by the background worker on each tick) and which the agent can edit.
- Report duplication across files, contradictions, stale or undated claims, and misfiled content (persona in MEMORY, rules in USER, project history anywhere).
- Size budgets are review thresholds only — for example MEMORY.md over roughly 8 KB triggers a review. There is no size target: the goal is nothing lost and every fact in its right home; the final size is whatever results.

## Step 2: disposition table and test questions (before any edit)

- Build a disposition table mapping EVERY line of the originals to a row: kept, merged, moved to a named ledger, or archived to a named file. Show coverage — total original lines, rows mapped, none missing. "Nothing disappears without a row" only holds if the table itself is checked for skipped lines. For any original line longer than about 500 characters, line-level mapping is not enough: list the distinct facts inside that line, each with its own destination, and check coverage per fact, not only per line. Long lines are where compression silently drops names and dates.
- Write test questions from the originals before editing: recall questions, rule-following checks, and identity/persona checks that the current files answer correctly.
- Run the test questions more than once before editing, including in a fresh chat, so the baseline is measured, not assumed. Smaller files alone do not prove the agent works better; the same tasks run before and after are the evidence.

## Step 3: backup, full diff, approval

- Back up every file that exists (timestamped snapshot) before writing anything.
- Show the user the WHOLE diff for review, not only a safety section — the agent decides what counts as a safety rule, so it could miss one that would then skip separate review.
- Within the diff, extract changes to approval gates, "never" rules and permissions into their own clearly marked section for separate approval.
- Treat changes to HEARTBEAT.md, scheduled work or any unattended behaviour as permission changes, with the same separate review.
- Present contradictions for the user to settle. Never resolve a contradiction silently, and never rewrite SOUL.md or IDENTITY.md without showing the change first.
- Apply only after explicit approval of the diff. One fact, one home: persona in SOUL, chat operating rules in AGENTS, background rules in HEARTBEAT, user facts in USER, memory index in MEMORY with detail in topics, project truth in the project ledger.

## Step 4: verify and report numbers, not diffs

- Re-run the same test questions the same number of times after editing, including in a fresh chat — matched runs, same questions, same count, fresh chat on both sides — and compare against the baseline. Report regressions honestly; restore from backup if anything is lost.
- Publish numbers, not diffs: self-files hold personal and client detail. Report file sizes before/after, lines mapped, test pass rates — never the content.
- If the cleanup is part of a project, record the outcome in that project's ledger as verified state with evidence.
- Offer a regrowth guard as a setup step, and add it only with explicit approval: one standing line in AGENTS.md such as "If MEMORY.md exceeds about 8 KB, propose an agent-self-files audit." Background rewrites regrow these files on their own — in the first real run MEMORY.md grew from 18.3 KB to 20.5 KB in the two days between audit and cleanup — so without a threshold rule the cleanup is a one-off.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
