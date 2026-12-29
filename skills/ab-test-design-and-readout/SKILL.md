---
name: ab-test-design-and-readout
description: "Design an A/B experiment with hypothesis, sample size, runtime and guardrail metrics, then judge significance and ship, stop or extend."
license: MIT
---

# A/B test design and readout

Design an experiment that can answer its question, and read it without fooling yourself. Fix the plan before launch; follow it at readout.

Try saying: "Design an A/B experiment and tell me how long to run it"

## Design before launch

1. Hypothesis as a falsifiable sentence: changing X for audience Y moves metric Z by at least M, because R.
2. One primary metric plus guardrails (revenue, errors, latency, unsubscribes) with stated degradation limits.
3. Baseline rate and daily traffic from real data; if unknown, say so and estimate a range — never invent them.
4. Sample size from baseline, minimum detectable effect, 80% power, 5% significance; divide by daily traffic for duration. Show inputs.
5. Run at least one full weekly cycle, avoid holidays/campaigns that distort traffic, and randomise consistently at the right unit (user, account, session).
6. Pre-commit the decision rule: ship only if the metric clears the threshold with guardrails intact.

## Read out honestly

- Report effect size with confidence interval, not just a p-value.
- Never peek-and-stop: ending at the first significant check inflates false positives. Interim checks are for guardrail harm only.
- Check sample ratio mismatch and instrumentation gaps before trusting any result. A non-significant result still rules out some effect sizes — state which.
- "Extend" needs a new pre-committed end date; extending until significant is peeking by another name.

## Honesty and safety

- Flag underpowered tests plainly — redesign or do not run. No cherry-picking segments, metrics or windows after results; label exploration as exploration.
- Get explicit approval before launching a test on real users, changing traffic allocation, shipping the variant, or purchasing an experimentation tool.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server. Check who publishes it, read its code or docs, and note what access it needs and where it sends data.

- Tell the user what you found and wait for their explicit approval before installing, connecting or building anything. Only then set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
