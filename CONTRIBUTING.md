# Contributing to Muse Skills

Thanks for helping build a trusted collection of native Muse skills.

## The bar

This is not a catalogue of copied skills. Every contribution must be:

- An original Muse-native rewrite.
- Useful enough to justify adding another skill.
- Different from capabilities Muse already provides natively.
- Safe by default, with approval gates before external or irreversible actions.
- Easy to trigger with natural language.
- MIT licensed, with upstream inspiration credited.

## Skill format

Each skill lives in `skills/<skill-name>/` and contains exactly:

```text
SKILL.md
skill.yaml
```

`skill.yaml` must include:

```yaml
name: skill-name
title: "Human readable title"
description: "When Muse should use this skill, written as a trigger description."
category: "Category"
include_in_prompt: false
```

The folder name, the `skill.yaml` `name` and the `SKILL.md` frontmatter `name` must all match, in lowercase kebab-case (hyphens, not underscores — the Agent Skills standard, so `npx skills add mossen/muse-skills` can discover it). Frontmatter must also contain `description` and `license: MIT`. Do not add scripts, binaries, symlinks or supporting files to a skill folder.

## Before opening a pull request

1. Search existing skills and Muse’s native capabilities for overlap.
2. Write the workflow for Muse’s tools—not Claude Code or another agent.
3. Add the skill to the correct README category with a “try saying” example and upstream credit.
4. Regenerate the catalogue site and run the validator, tests and benchmarks:

   ```bash
   python3 scripts/build_site.py
   python3 scripts/validate_skills.py
   python3 -m unittest discover -s tests -v
   python3 benchmarks/run_benchmarks.py
   ```

   Add your skill's "try saying" example to `benchmarks/cases.json` (the
   tests fail without it) and commit the refreshed `docs/` catalogue and
   `benchmarks/results/` baseline. See
   [benchmarks/README.md](benchmarks/README.md) for what the numbers mean —
   trigger accuracy there is a keyword proxy, not LLM routing.

5. Test at least three prompts that should trigger the skill and two that should not.
6. Explain the safety boundaries and approval gates in the pull request.

## Skill requests

Open a skill-request issue describing the task, why Muse needs a dedicated workflow, example prompts and any upstream inspiration. Popularity helps, but usefulness and testability decide.

## Review outcomes

Maintainers may accept, request changes or reject a contribution. Rejection usually means overlap, weak triggering, copied text, unsafe defaults or a workflow Muse already handles well.
