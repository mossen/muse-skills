# Codebase knowledge graph

## Inventory the sources

- List code, docs, schemas and config that define how the system works.

- Exclude generated files, vendored code and secrets from the map.

- Note entry points and the main data flows before mapping detail.

## Build the graph

Save the graph as `docs/codebase-graph.json` in the project and tell the user where it is.

```json
{
  "commit": "<output of git rev-parse HEAD>",
  "nodes": [
    {"id": "api/orders", "type": "module", "file": "src/api/orders.ts"},
    {"id": "db/orders", "type": "datastore", "file": "db/schema.sql"}
  ],
  "edges": [
    {"from": "api/orders", "to": "db/orders", "type": "writes", "evidence": "src/api/orders.ts:42"}
  ]
}
```

- Node types are module, function, datastore, service and concept.

- Edge types are imports, calls, reads, writes and documents. `from` is always the side that depends on `to`.

- Start from import lines with `git grep -nE "^[[:space:]]*(import|from|use|#include)[[:space:]]|require\("`, then open files to confirm the calls, reads and writes that imports miss.

- Give every edge a `file:line` as evidence and leave out edges you cannot point to.

- Link concepts from docs to code with `documents` edges and flag where docs and code disagree.

## Query the graph

To answer what a change would touch, run this with the node id as the last argument. It also rejects edges that point at missing nodes.

```bash
python3 -I - docs/codebase-graph.json db/orders <<'PY'
import json, sys
graph = json.load(open(sys.argv[1]))
target = sys.argv[2]
ids = {n["id"] for n in graph["nodes"]}
broken = [e for e in graph["edges"] if e["from"] not in ids or e["to"] not in ids]
if broken:
    sys.exit(f"edges with unknown nodes: {broken}")
if target not in ids:
    sys.exit(f"unknown node: {target}")
seen, queue = {target}, [target]
while queue:
    current = queue.pop(0)
    for e in graph["edges"]:
        if e["to"] == current and e["from"] not in seen:
            seen.add(e["from"])
            queue.append(e["from"])
            print(f'{e["from"]} {e["type"]} {current}  ({e["evidence"]})')
PY
```

## Answer and keep it current

- Before answering from a saved graph, run `git diff --name-only <commit>` and re-check the edges for changed files.

- Show the relevant subgraph as a diagram or widget rather than dumping the whole map.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Map one subsystem deeply first when the whole codebase is too large for a first pass.
