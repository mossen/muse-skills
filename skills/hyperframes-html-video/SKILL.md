---
name: hyperframes-html-video
description: "Turn an HTML composition with timed scenes into a rendered MP4 video when the user wants a promo, explainer or motion graphic made from code."
license: MIT
---

# HyperFrames style HTML video

## Plan the composition

- Write a scene list with the words on screen, the visual for each scene and the seconds each scene holds.

- Keep one idea per scene and keep on-screen text short enough to read at the scene length.

- Pick the aspect ratio from where it will play and state it before building.

## Build with timed scenes

- Build one HTML file where each scene is a timed layer driven by a single clock value.

- Drive animation from elapsed time rather than frame counts so timing survives a frame rate change.

- Use local fonts and local images so the render does not depend on a network fetch.

- Preview the composition in the browser and fix overflow, contrast and timing before rendering.

## Render and verify

- Render frames or capture the composition and assemble the MP4 with ffmpeg, which is available on this machine.

- Check duration, resolution and file size with ffprobe after rendering.

- Extract a frame from the start, middle and end and look at each one before delivering.

- Deliver the MP4 as an attachment with its duration and aspect ratio stated.

## Stay honest about routes

- Say plainly when a request needs a paid video service or an account Muse does not have.

- Offer the Muse media generator for photographic or character video and this skill for typographic and diagram video.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Render a five second test clip first when the style is unproven, then commit to the full length.
