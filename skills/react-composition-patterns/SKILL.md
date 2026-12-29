---
name: react-composition-patterns
description: "Refactor React components toward compound components and children-based composition, replacing boolean-prop proliferation with scalable component APIs."
license: MIT
---

# React composition patterns

Use this when a component's API is collapsing under flags (`isCompact`, `hideHeader`, `showIcon`) and every request adds another boolean. This is API shape, not speed — for waterfalls and re-renders, use react-performance.

Try saying: "Refactor these React components to composition patterns"

## Spot the smell

- Count the boolean props. Three or more that toggle rendered regions usually means one component is secretly several.
- Look for mutually exclusive flags, props only used in one mode, and call sites passing long flag combinations nobody can predict.

## Refactor to composition

1. Split the monolith into named parts (`Card`, `Card.Header`, `Card.Body`, `Card.Actions`) sharing state through context when they must coordinate.
2. Accept `children` (or explicit slot props like `header`/`footer`) so callers pass markup instead of toggling it with flags.
3. Replace variant booleans with separate small components when behaviour truly differs; keep one component when only styling differs.
4. Move data fetching and business logic out of presentational parts; pass data in, emit events out.
5. Update call sites one screen at a time, deleting each boolean as its last use disappears.

## Honesty and safety

- Say plainly when composition is overkill: a component used once with two stable variants does not need a compound API.
- Preserve behaviour exactly — semantics, accessibility, keyboard handling, test selectors — unless a change is agreed.
- Run the existing tests and typecheck after each step; report failures rather than silently adjusting tests to pass.
- Get explicit approval before deleting components other teams may import, publishing a package, or deploying the refactor.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
