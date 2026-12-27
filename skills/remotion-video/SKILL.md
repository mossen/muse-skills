---
name: remotion-video
description: "Build programmatic videos with Remotion React compositions, captions and CLI rendering when the user wants data driven or templated video."
license: MIT
---

# Remotion video

## Check the setup first

- Confirm Node is available and check whether Remotion is already installed in the project.

- Ask before installing packages or creating a new project folder.

- State the composition size, frame rate and duration before writing components.

## Compose by frames

- Drive every animation from the current frame so previews and renders match.

- Split scenes into components and keep timing constants in one place.

- Use real text and data passed as props so the same composition can render variants.

- Style captions with safe margins and test them against the longest line.

## Render and verify

- Render a still frame first and inspect it before a full render.

- Render the MP4, then check duration and size and extract frames to inspect.

- Deliver the file with its duration, resolution and how to re-render a variant.

## Choose the right tool

- Use this skill for templated, data driven or caption heavy video.

- Use the Muse media generator for photographic scenes and the HTML video skill for typographic pieces.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Render three still frames as a storyboard first when the user wants to approve the look cheaply.
