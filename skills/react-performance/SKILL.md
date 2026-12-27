---
name: react-performance
description: "Apply prioritised React and Next.js performance rules covering waterfalls, bundle size, re-renders and data fetching."
license: MIT
---

# React performance

## Measure before optimising

- Profile or time the slow path first and name the bottleneck in numbers.

- Check for request waterfalls where independent fetches wait on each other.

- Check bundle size and large dependencies shipped to the browser.

## Fix in priority order

- Parallelise independent data fetching and move fetching closer to where data is used.

- Split heavy code so it loads only on the routes and interactions that need it.

- Cut needless re-renders by narrowing state, memoising expensive work and stabilising props.

- Prefer server rendering for static content and client components only where interaction needs them.

## Verify the gain

- Re-measure the same path after the change and report before and after numbers.

- Run the test suite and check the page still behaves identically for users.

- Keep a short note of what changed so the next optimisation starts from facts.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Audit one route end to end first when the whole app feels slow and use it as the pattern.
