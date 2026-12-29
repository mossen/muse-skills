---
name: pricing-and-packaging
description: "Decide what to charge: pricing tiers, the value metric, trials versus freemium, price rises, grandfathering and customer migration messages, with the maths shown."
license: MIT
---

# Pricing and packaging

Decide what to charge and how to package it — tiers, the unit customers pay for, trial or freemium, price rises — with the arithmetic visible.

Try saying: "Help me price and package my product"

## Start from value and costs

1. Name the measurable outcome customers get; the value metric (seats, usage, locations, transactions) should grow as that outcome grows.
2. List real costs per customer: infrastructure, support, payment fees, onboarding. A tier below its serving cost needs an explicit reason.
3. Segment buyers by need, not features you happen to have. Two or three tiers, each with one obvious buyer, is usually enough.

## Design the package

- Gate tiers on the value metric and on genuinely costly or advanced capability, not on basics customers expect everywhere.
- Trial suits fast proof of value; freemium suits network effects and low serving cost. State the conversion assumption either way.
- Show the maths: price × customers minus serving costs at pessimistic, likely and optimistic conversion, assumptions labelled.

## Raising prices

- Decide grandfathering up front (forever, fixed period, or move with notice) and cost each option first.
- Give real notice (30–90 days), explain what improved, offer an annual lock-in, and state old price, new price, date and what stays the same — never bury the change.

## Honesty and safety

- Never invent market data, competitor prices or willingness-to-pay figures. If a number is a guess or needs research, say so and mark it unverified.
- Do not use dark patterns: fake countdowns, hidden fees, or tiers designed to trick rather than sort buyers.
- Get explicit approval before publishing prices, changing a live billing system, emailing customers about a rise, or purchasing pricing research/tools.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
