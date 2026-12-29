---
name: accessibility-wcag-audit
description: "Audit a website or app specifically for WCAG 2.2 AA disability access — keyboard, screen reader, contrast, focus and labels — with evidence and remediation steps."
license: MIT
---

# Accessibility WCAG audit

Check whether people using keyboards, screen readers, magnification, or voice control can actually complete the task — against WCAG 2.2 AA, with evidence.

Try saying: "Audit this site for WCAG accessibility"

## Scope the audit

- Agree the pages and user journeys that matter: sign-up, checkout, forms, navigation.
- Note tools available (automated checker, keyboard, screen reader) and their limits; automation catches only part of WCAG.

## Test the barriers that matter

- Keyboard: every action reachable and operable, logical tab order, visible focus, no keyboard traps, skip links where needed.
- Screen reader: semantic headings and landmarks, alt text that conveys purpose, labelled controls, announced errors and status changes.
- Visual: text contrast at least 4.5:1 (3:1 for large text), focus indicators not obscured, content usable at 200% zoom and 320px width.
- Forms and interaction: instructions before input, error identification in text (not colour alone), target sizes, no timing traps.
- Motion and media: captions or transcripts, pause for auto-playing content, respect reduced-motion settings.

## Report with evidence

- For each issue: WCAG criterion, page and element, who is blocked and how, severity, and a concrete fix.
- Separate confirmed barriers from things needing testing with assistive-technology users.
- Prioritise blockers on core journeys over cosmetic issues; give a retest checklist.

## Honesty rules

- Never claim full WCAG compliance from an automated scan or a partial review; state scope and method.
- Get explicit approval before publishing audit results or changing a live site.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
