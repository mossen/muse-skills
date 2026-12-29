---
name: postgres-schema-rls-performance
description: "Design and review vendor-neutral Postgres schemas, migrations, row-level security and indexes, and diagnose slow queries from EXPLAIN evidence before proposing changes."
license: MIT
---

# Postgres schema, RLS and performance

Design and tune Postgres with evidence: model the data, lock it down with row-level security, and prove query fixes with plans.

Try saying: "Review my Postgres schema and slow queries"

## Schema and migrations

- Model entities, relationships, and invariants first; use constraints, foreign keys, and unique indexes to enforce them in the database, not only in app code.
- Pick types deliberately: timestamptz for time, numeric for money, text over arbitrary varchar limits.
- Write reversible, idempotent migrations; expand-then-contract for renames and type changes on live tables.
- Plan backfills in batches so long locks and table bloat do not take production down.

## Row-level security

- Enable RLS on every table holding per-user or per-tenant data, and deny by default.
- Write policies against a trustworthy identity (for example a session setting set by the server), never client-supplied values alone.
- Test policies as each role: owner, other tenant, anonymous. Check UPDATE and DELETE paths, not just SELECT.
- Remember table owners and superusers can bypass RLS; verify which role the app connects as.

## Performance from evidence

- Reproduce slow queries and read `EXPLAIN (ANALYZE, BUFFERS)` before proposing indexes.
- Add indexes for real access patterns; check selectivity, column order, and write overhead.
- Watch for N+1 queries, missing statistics, and sequential scans on growing tables.

## Safety gates

- Never run destructive SQL (DROP, TRUNCATE, mass DELETE/UPDATE) without explicit approval and a confirmed, restorable backup.
- Prefer read-only diagnosis first; show the exact statement and expected row count before any write.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
