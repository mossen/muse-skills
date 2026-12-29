---
name: motion-and-interaction-polish
description: "Polish UI animation and interaction with springs, easing, gestures, reduced-motion support and perceived-performance fixes."
license: MIT
---

# Motion and interaction polish

Make an interface feel responsive and alive through movement and touch. This is motion craft, not static layout or visual critique.

Try saying: "Polish the animations and interactions in this UI"

## Give motion a job

- Every animation should explain a change: where things came from, where they went.
- Keep durations short (roughly 150–350ms); long animations feel like waiting.
- Prefer springs for gesture-driven movement and easing curves for timed transitions.
- Animate transform and opacity; avoid animating layout properties that cause jank.

## Make interactions feel direct

- Respond on press, not release; show immediate feedback within a frame or two.
- Support interruption: a new gesture should catch a moving element, not queue behind it.
- Match gesture direction to content movement; add sensible thresholds and snap points.
- Eliminate layout shift: reserve space for loading content, images and async text.

## Respect people and performance

- Honour `prefers-reduced-motion`: replace travel and parallax with fades or instant changes.
- Test on a mid-range phone, not just a desktop; profile dropped frames.
- Use skeletons and optimistic updates to improve perceived speed, honestly labelled.
- Never use motion to hide slow work or fake progress that is not happening.

## Honesty and approval gates

- Show before/after at real speed; do not claim smoothness you have not measured.
- Get explicit approval before deploying changes or adding animation libraries.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
