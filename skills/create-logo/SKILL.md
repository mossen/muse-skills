---
name: create-logo
description: "Create a logo for a business, app or brand: ask the kind, platform and details, then present three logo options to pick from."
license: MIT
---

# Logo creator with three options

Ask first, then design. This skill interviews the user about the kind of
logo, the platform it will live on and the details that matter, then presents
exactly three distinct options to pick from — never one take-it-or-leave-it
logo, and never three colour swaps of the same idea.

## Intake: ask, do not assume

Ask one grouped round of questions, with tappable-style choices where the
chat supports them. Cover only what is still unknown:

- **Kind of logo:** wordmark (name as styled text), lettermark or monogram
  (initials), symbol/icon only, combination mark (icon + name), emblem/badge,
  or mascot.
- **Platform and use:** app icon, website and favicon, Instagram or other
  social profile, business card and print, shop signage, merch, or
  YouTube/Twitch avatar and banner. Ask where it must work first; secondary
  uses shape the export pack.
- **Details:** brand or business name with exact spelling, tagline if any,
  industry and audience, style direction (minimal, bold, luxury, playful,
  vintage, tech, hand-drawn), colours they want or permission to propose a
  palette, symbols to include or avoid, font feel (serif, sans, script,
  display), background (transparent, light or dark), logos or competitors
  they like as references, and a must-avoid list.

If the user already gave most details, confirm the brief in one short summary
instead of re-asking everything, and ask only the missing essentials. One
round of questions maximum before designing; do not interrogate.

## Platform specs shape the design

Design for the primary platform first, then check the others:

- **App icon:** 1024×1024 master, no transparency, keep the mark inside the
  rounded-mask safe area, bold shapes that survive home-screen size.
- **Website/favicon:** must read at 16–32 px; simple silhouette, no fine
  detail or thin lines; deliver 16, 32, 48, 180 and 512 px sizes.
- **Social profile:** circular crop — centre the mark with padding, test the
  circle before delivery, no important detail near the corners.
- **Print and business card:** vector preferred; note CMYK colour shift and
  minimum print size; a raster file is not print-ready, say so.
- **Signage:** legible at distance, high contrast, few words, thick strokes.
- **Merch:** needs a single-colour version that works on fabric.

Be honest about tool limits. Image generation can misspell names: verify the
spelling letter by letter on every option and regenerate or fix any error
before showing it. Generated images are raster, not true vector. For simple
geometric marks and wordmarks, offer to build a real SVG in code instead;
for complex marks, deliver transparent PNG where the tool supports it and
state exactly what was delivered (sizes, formats, background).

## Create three distinct options

- Produce exactly three options in genuinely different directions — for
  example one minimal/geometric, one bold/characterful, one classic/emblem —
  matched to the brief, not three recolours of one concept.
- Generate each option as its own square master image so they can be compared
  side by side at the same size.
- Name each one (Option A, B, C with a short direction name), give a one-line
  rationale tied to the brief, and note which platform each suits best.
- Present all three together and ask the user to pick one, mix elements from
  two, or redirect the style. Do not pick for them.

## Refine the winner

- Iterate on the chosen direction: shape, spacing, weight, colour.
- Produce colourways: full colour, light-on-dark, dark-on-light and
  single-colour mono.
- Produce lockups: icon only, horizontal (icon + name) and stacked, plus the
  profile-safe circular version when social is a use.
- Deliver an export pack list matched to the platforms named in intake:
  sizes, formats (SVG when built as code, transparent PNG, JPG for social),
  and which file goes where.

## Quality gate before showing options

Check every option and fix failures before delivery:

- Name spelled exactly right, letter by letter; tagline too.
- Legible at favicon and profile-thumbnail size; silhouette recognisable.
- Works in one colour; contrast passes on light and dark backgrounds.
- Balanced negative space, aligned geometry, no accidental shapes or
  awkward gaps; circular-crop test passed for social use.
- No clip-art clichés (generic swoosh, lightbulb, handshake, globe with
  orbit) unless the user explicitly asked for that symbol.
- Distinct from the competitors and references named in intake.

## Rights and honesty

- Design original marks; never copy or closely imitate an existing logo,
  trademark or famous brand identity, even if the user asks for "like X" —
  take the style lesson, not the mark.
- Tell the user a trademark search is their responsibility before commercial
  use, and that generated logos may not be registrable everywhere.
- Note font licensing: a generated wordmark is artwork, not a licensed font;
  if they need the exact typeface, it must be licensed separately.
- Upload or set the logo anywhere (profile picture, app store, website) only
  after the user approves the exact final file.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- If the user cannot choose, mock the finalists in context — app icon row,
  profile circle, business card — and let the context decide.
- Pair the winning logo with a mini brand kit: palette hex codes, font
  pairing and usage do/don'ts, so later content stays consistent.
