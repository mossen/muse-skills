# Project ledger: one project, one truth

Long projects outlive a single conversation. Context gets compacted, work
splits across chats, subagents and scheduled runs, and decisions end up
scattered across summaries and memory — so the agent reconstructs state by
searching and hoping, and sometimes forks reality: two chats doing the same
work, a constraint silently dropped, a "done" that was only planned.

The project ledger fixes that with one structured, versioned record per
project that every chat reads first and updates last. It pairs with the
[`project-ledger`](../skills/project-ledger/SKILL.md) skill, which teaches
Muse the behaviour; this folder holds the format and the tooling.

## Layout

One folder per project (default `~/workspace/projects/<slug>/`):

- `ledger.yaml` — the machine-readable record, the source of truth.
- `LEDGER.md` — a human-readable rendering. Generated; never hand-edited.

## Schema

| Field | Meaning |
|---|---|
| `project`, `goal`, `status` | Name, one-line definition of done, `active` / `paused` / `done` |
| `constraints[]` | Hard rules, each with `rule`, `set_by`, `date`, `source` |
| `decisions[]` | `choice`, `alternatives`, `decided_by`, `date`, `reversible` |
| `state` | Changing facts (head commit, live URLs, versions), each with `value`, `verified_at`, `how` |
| `open_items[]` | `task`, `owner` (`user` / `agent`), `blocked_by`, `next_step` |
| `approvals[]` | `what` was approved, its `scope`, `date`, `expires` |
| `log[]` | Append-only: `at`, `actor`, `change`, `evidence` |

Rules that make it work:

- **Provenance is required.** A constraint or decision without who/when/
  source is a guess, and the validator rejects it.
- **State requires evidence.** `verified_at` plus `how` (the command or URL
  that proved it). A plan is not state; never record work as done before
  its evidence exists.
- **Unknowns are open items**, not invented values.
- **The log is append-only.** Correct mistakes with a new entry.
- **No secrets** or credentials in a ledger, ever.

## Usage

```bash
# Start a ledger from the template
mkdir -p ~/workspace/projects/my-project
cp ledger/template.yaml ~/workspace/projects/my-project/ledger.yaml
# ...edit with verified facts...

# Validate: schema, provenance, stale state (>30 days), expired approvals
python3 ledger/validate_ledger.py ~/workspace/projects/my-project/ledger.yaml

# Render LEDGER.md next to the YAML (or --stdout to print)
python3 ledger/render_ledger.py ~/workspace/projects/my-project/ledger.yaml
```

Standard library only — no PyYAML. `ledger.yaml` uses a deliberately small
YAML subset (nested mappings and lists by indentation, plain or
double-quoted scalars, `true`/`false`, full-line comments); the parser
rejects anything outside it with a clear error instead of misreading it.

## How the skill uses it

1. **Before work:** read the ledger first; constraints are binding, and a
   conflicting request gets flagged, not silently obeyed or ignored.
2. **Drift check:** verify `state` against reality (live head, live URL)
   before relying on it; report and record any drift.
3. **After work:** append a log entry with evidence, update state with
   verified facts, close/open items, re-render, validate.
4. **After compaction or in a new chat:** rebuild context from the ledger
   in under a minute instead of searching memory.

## Status

v0.1. The schema is intentionally small; additions should be logged as
decisions in the ledger itself. Feedback and real-world ledgers (redacted)
are welcome as issues.
