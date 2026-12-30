---
name: project-ledger
description: "For any project that spans more than one chat, keep a ledger as the single source of truth: read constraints, decisions, verified state and open items before starting, detect drift, and log finished work."
license: MIT
---

# Project ledger: one project, one truth

Long projects outlive a single conversation. Context gets compacted, work
splits across chats, subagents and scheduled runs, and decisions end up
scattered across summaries and memory. This skill keeps one structured,
versioned ledger per project so every chat reads the same truth instead of
reconstructing state from memory and hoping.

Try saying: "Start a project ledger for this and keep it updated across
chats."

## When to use a ledger

- Use one for any project that spans more than one chat. Read it before
  starting work and update it when you finish.
- If such a project has no ledger, offer to create one.
- Do not create one for a one-off question or a single draft.

## The ledger

One folder per project, by default `~/workspace/projects/<slug>/`, holding:

- `ledger.yaml` — the machine-readable record (the source of truth).
- `LEDGER.md` — a human-readable rendering of the same record.

The schema has seven parts:

- `project`, `goal`, `status` (`active`, `paused` or `done`).
- `constraints` — hard rules. Each carries `rule`, `set_by`, `date` and
  `source` (the user's words or a message reference). Provenance is
  required; a constraint without a source is a guess.
- `decisions` — `choice`, `alternatives` considered, `decided_by`, `date`,
  and whether the decision is `reversible`.
- `state` — current facts that change: head commit, live URLs, versions,
  counts. Every entry carries `value`, `verified_at` and `how` (the command
  or URL that proved it). State without evidence does not go in.
- `open_items` — `task`, `owner` (`user` or `agent`), `blocked_by` and
  `next_step`.
- `approvals` — `what` was approved, its `scope`, `date` and `expires`.
  An approval covers exactly its scope and nothing wider.
- `log` — append-only entries: `at`, `actor` (which chat, agent or the
  user), `change`, and `evidence` (commit, URL or file).

Tooling for the format — template, renderer and validator, standard
library only — lives in the `ledger/` folder of the muse-skills repository:
https://github.com/mossen/muse-skills/tree/main/ledger

The tools are optional, and installing this skill does not copy them. The
skill works without them: write and check `ledger.yaml` and `LEDGER.md`
yourself, following the schema above. If the user wants automatic checks,
ask before copying the `ledger/` folder to `~/workspace/ledger/`, and read
the files first. When that folder exists, run these after each update:

- `python3 ~/workspace/ledger/validate_ledger.py <path to ledger.yaml>`
- `python3 ~/workspace/ledger/render_ledger.py <path to ledger.yaml>`

## Before starting work on a known project

1. Find the project's ledger and read it first, before searching memory or
   chat history. If the user names a project and no ledger exists, offer to
   create one; do not silently start a second record of the same project.
2. Treat constraints as binding. If the current request conflicts with a
   recorded constraint, flag the conflict and ask — never silently violate
   the constraint, and never silently ignore the new request. If the user
   overrides a constraint, record the override as a new decision and update
   the constraint with its new provenance.
3. Check `state` for drift before relying on it: if the ledger says the
   repo head is commit X, verify the live head. If reality has moved,
   report the drift, update the ledger with the verified value, and log who
   or what changed it if known. Never assume the ledger is current, and
   never assume it is wrong — verify.
4. Respect open items and approvals: do not redo finished work, do not
   start blocked work without naming the blocker, and do not treat an old
   approval as covering new scope.

## After finishing a unit of work

1. Append a log entry: timestamp, actor, what changed, evidence. The log
   is append-only; correct mistakes with a new entry, never by rewriting
   history.
2. Update `state` with verified facts only, each with `verified_at` and
   `how`. A plan, an intention or a queued task is not state. Never record
   work as done before its evidence exists — a commit hash, a live URL
   returning 200, a test run's output.
3. Close open items that finished, open new ones the work created, and
   record any new decision or constraint with provenance.
4. Re-render `LEDGER.md` from `ledger.yaml` so the two never disagree, and
   run the validator if it is available. Fix schema errors before
   finishing; report stale-state warnings instead of hiding them.
5. Keep the update small. The agent does the writing; the user only
   approves. If updating the ledger takes longer than the work, the schema
   is being misused — record decisions, constraints and verified state, not
   a diary.

## After compaction or in a new chat

Rebuild context from the ledger first: goal, constraints, latest state,
open items, last log entries. That should take under a minute and replaces
memory archaeology. Use memory search only to fill gaps the ledger does
not cover, and when memory and the ledger disagree, say so and verify
against reality rather than picking the more convenient one.

## Creating a ledger

- Seed it only with verified facts. Unknowns become open items, not
  invented values. Mark anything unconfirmed as such in `how`.
- Ask the user to confirm the constraints and decisions you extracted;
  they are the authority on what they actually decided.
- One ledger per project. If two ledgers for the same project appear,
  merge them explicitly and log the merge.

## Honesty rules

- Never backdate, never invent provenance, never record an approval the
  user did not give.
- Stale state is labelled stale, not quietly trusted.
- The ledger is the user's record: show it, export it or delete it on
  request, and never put secrets or credentials in it.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
