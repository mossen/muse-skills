# Muse Skills

### Not thousands of random skills. Curated agent skills, rebuilt as native, installable Muse skills.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Skills](https://img.shields.io/badge/skills-curated-blue.svg)](#the-skills)
[![Native Muse](https://img.shields.io/badge/format-native%20Muse-purple.svg)](#why-native-matters)
[![Validate skills](https://github.com/mossen/muse-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/mossen/muse-skills/actions/workflows/validate.yml)
[![GitHub stars](https://img.shields.io/github/stars/mossen/muse-skills?style=social)](https://github.com/mossen/muse-skills/stargazers)

**The most popular Claude and AI-agent skills, rebuilt specifically for [Muse](https://muse.ai/), Meta’s personal AI agent.**

Every skill is an original Muse-native rewrite with a `SKILL.md` and `skill.yaml`. Each `SKILL.md` also carries standard Agent Skills frontmatter with a kebab-case name, so the same collection installs natively in Muse with one prompt and into Claude Code, Cursor, Codex and other agents with the `skills` CLI. Skills load on demand through Muse’s skill search, so they add capability without bloating every prompt. There are no copied imports, scripts or binaries inside the skill folders.

> **Safety, in numbers:** 0 scripts, 0 binaries and 0 copied imports in skill folders · approval gates in every skill before posting, deploying, connecting services or installing anything · 46 automated tests and offline benchmarks run in CI on every push · trigger matching 93.4% top-1 / 100% top-3 on the benchmark prompts. Read any skill before installing it — a skill is instructions your agent will follow. See [SECURITY.md](SECURITY.md) and [benchmarks](benchmarks/results/RESULTS.md).

![Install Muse Skills](assets/demo.svg)

**Browse the searchable catalogue:** https://muse-skills.netlify.app/ — search every skill, filter by category, and copy a single-skill install prompt or npx command.

**Machine-readable index:** [`skills.json`](skills.json) lists every skill with its category, example prompt, upstream credit and install commands, for tools and catalogues that want to ingest the collection.

## Install the collection

Two ways to install — pick the one for your agent. Both install the same skills.

### Muse: copy-paste prompt (recommended)

Paste this into a Muse chat:

```text
Install the Muse skills from this GitHub repository: https://github.com/mossen/muse-skills

Read each SKILL.md and skill.yaml first, check them for anything unsafe, then copy each folder from skills/ into ~/workspace/custom-skills/ without deleting my existing skills. Verify Muse can find the installed skills with skill search and tell me what was installed.
```

### Claude Code, Cursor, Codex and other agents: npx

Install with the [skills CLI](https://skills.sh):

```bash
npx skills add mossen/muse-skills
```

Or install a single skill by its kebab-case name:

```bash
npx skills add mossen/muse-skills --skill frontend-design
```

List what is available without installing:

```bash
npx skills add mossen/muse-skills --list
```

That’s it. Then ask naturally—for example:

- “Grill me on this business plan.”
- “Run a security audit on this project.”
- “What are people saying about this in the last 30 days?”
- “Make a 15-second promo video from this script.”
- “Humanize this text, keep my voice.”

## Compatibility — honest labels

| Agent / tool | Status | How to use |
|---|---|---|
| Meta Muse | **Native (primary)** | One copy-paste prompt installs every skill as a real Muse custom skill (`SKILL.md` + `skill.yaml` in `~/workspace/custom-skills/`), loaded on demand via skill search — no pasting instructions into chat and hoping they are remembered |
| Claude Code, Cursor, Codex and other Agent Skills tools | **Format-compatible** | `npx skills add mossen/muse-skills` (standard kebab-case `SKILL.md` frontmatter) |
| Other `SKILL.md` agents | **Manual copy** | Copy a folder from [`skills/`](skills/) where your tool expects skills |
| Anything else | **Not yet tested** | Read first; adapt trigger wording and tool names |

"Format-compatible" means the open Agent Skills format installs there — it is not a guarantee every workflow fits every agent. Skills that use Muse-only tools say so in their instructions.

## Start here

| If you are… | Try first |
|---|---|
| A developer | `diagnosing-bugs`, `code-review-two-axis`, `security-audit-multi-agent`, `test-driven-development` |
| A creator | `ig-post`, `create-logo`, `hyperframes-html-video`, `frontend-design`, `humanizer-writing` |
| A founder/product builder | `grill-me-plan-stress-test`, `to-prd-spec`, `brainstorming-design-first`, `last30days-research` |
| A Muse power user | `project-ledger`, `find-and-vet-skills`, `skill-creator-evals`, `conversation-handoff`, `continuous-learning-instincts` |

## Why native matters

Generic `SKILL.md` catalogues often ask you to paste instructions into chat and hope the assistant remembers them. These skills use Muse’s custom-skill format:

- `SKILL.md` contains the workflow, with standard Agent Skills frontmatter (`name`, `description`, `license`) so `npx skills add mossen/muse-skills` works in other agents too.
- `skill.yaml` contains the name, trigger description and loading behaviour.
- `include_in_prompt: false` keeps the skill out of every prompt until it is relevant.
- Muse finds it through skill search when your request matches.
- Approval gates remain in place before posting, deploying, connecting services or installing packages.

## Quality rules

Every skill in this repository must:

1. Be an original Muse-native rewrite—not copied upstream text.
2. Fill a real gap rather than duplicate a native Muse capability.
3. Contain only `SKILL.md` and `skill.yaml`.
4. Include a clear trigger description and example prompt.
5. Pass the automated format and safety validation in GitHub Actions.
6. Credit the upstream skill or repository that inspired it.
7. Be MIT licensed.

## The skills

### Developer & engineering

| Skill | Try saying | Inspired by |
|---|---|---|
| [`find-and-vet-skills`](skills/find-and-vet-skills/SKILL.md) | “Find a skill for X and check it is safe” | vercel-labs/skills find-skills |
| [`diagnosing-bugs`](skills/diagnosing-bugs/SKILL.md) | “Diagnose this bug properly before fixing” | mattpocock/skills diagnosing-bugs |
| [`test-driven-development`](skills/test-driven-development/SKILL.md) | “Build this feature test first” | mattpocock/skills tdd |
| [`code-review-two-axis`](skills/code-review-two-axis/SKILL.md) | “Review this diff against the spec and standards” | mattpocock/skills code-review |
| [`improve-codebase-architecture`](skills/improve-codebase-architecture/SKILL.md) | “Scan this codebase for architecture improvements” | mattpocock/skills improve-codebase-architecture |
| [`deep-module-design`](skills/deep-module-design/SKILL.md) | “Design a clean interface for this module” | mattpocock/skills codebase-design |
| [`domain-modeling`](skills/domain-modeling/SKILL.md) | “Build a glossary and domain model for this project” | mattpocock/skills domain-modeling |
| [`karpathy-coding-principles`](skills/karpathy-coding-principles/SKILL.md) | “Use Karpathy principles for this code change” | multica-ai/andrej-karpathy-skills |
| [`ponytail-minimal-code`](skills/ponytail-minimal-code/SKILL.md) | “Ponytail mode, smallest working solution” | DietrichGebert/ponytail |
| [`react-performance`](skills/react-performance/SKILL.md) | “Make this React page faster and prove it” | vercel-labs/agent-skills vercel-react-best-practices |
| [`codebase-knowledge-graph`](skills/codebase-knowledge-graph/SKILL.md) | “Map this codebase so I can ask questions about it” | Graphify-Labs/graphify |
| [`understand-unfamiliar-codebase`](skills/understand-unfamiliar-codebase/SKILL.md) | “Help me understand this codebase” | KnowifyLab/Understand-Anything |
| [`security-audit-multi-agent`](skills/security-audit-multi-agent/SKILL.md) | “Run a security audit on this project” | cloudflare/security-audit-skill |
| [`ship-review-browser-qa`](skills/ship-review-browser-qa/SKILL.md) | “Review, QA in the browser, then prepare to ship” | garrytan/gstack |
| [`spec-to-ship-lifecycle`](skills/spec-to-ship-lifecycle/SKILL.md) | “Take this feature from spec to ship” | addyosmani/agent-skills |
| [`issue-triage`](skills/issue-triage/SKILL.md) | “Triage these bug reports into ready briefs” | mattpocock/skills triage |
| [`skill-creator-evals`](skills/skill-creator-evals/SKILL.md) | “Create a skill for this workflow and test it” | anthropics/skills skill-creator |
| [`mcp-server-builder`](skills/mcp-server-builder/SKILL.md) | “Build an MCP server for this API” | anthropics/skills mcp-builder |
| [`mcp-doctor`](skills/mcp-doctor/SKILL.md) | “My MCP server stopped working, diagnose it” | Original to this collection |
| [`skill-lint`](skills/skill-lint/SKILL.md) | “Lint my installed skills for trigger conflicts” | Original to this collection |
| [`context-diet-engineering`](skills/context-diet-engineering/SKILL.md) | “Put my agent context on a diet, it keeps drifting” | addyosmani/agent-skills context-engineering |
| [`api-interface-design`](skills/api-interface-design/SKILL.md) | “Design a stable API for this feature” | addyosmani/agent-skills api-and-interface-design |
| [`ci-cd-quality-gates`](skills/ci-cd-quality-gates/SKILL.md) | “Set up CI quality gates for this repo” | addyosmani/agent-skills ci-cd-and-automation |
| [`postgres-schema-rls-performance`](skills/postgres-schema-rls-performance/SKILL.md) | “Review my Postgres schema and slow queries” | supabase/agent-skills supabase-postgres-best-practices |
| [`accessibility-wcag-audit`](skills/accessibility-wcag-audit/SKILL.md) | “Audit this site for WCAG accessibility” | addyosmani/agent-skills accessibility-engineering |
| [`git-destructive-command-guardrails`](skills/git-destructive-command-guardrails/SKILL.md) | “Stop my agent from running destructive git commands” | mattpocock/skills git-guardrails-claude-code |
| [`merge-conflict-resolution`](skills/merge-conflict-resolution/SKILL.md) | “Resolve these merge conflicts properly” | mattpocock/skills resolving-merge-conflicts |
| [`react-composition-patterns`](skills/react-composition-patterns/SKILL.md) | “Refactor these React components to composition patterns” | vercel-labs/agent-skills vercel-composition-patterns |

### Design & creator

| Skill | Try saying | Inspired by |
|---|---|---|
| [`mobile-app-design`](skills/mobile-app-design/SKILL.md) | “Design my app idea as tappable screens” | designed-by-ai/skills design-mobile-apps |
| [`frontend-design`](skills/frontend-design/SKILL.md) | “Redesign this landing page so it does not look generic” | anthropics/skills frontend-design |
| [`interactive-prototype`](skills/interactive-prototype/SKILL.md) | “Prototype this flow so I can click it” | mattpocock/skills prototype |
| [`ui-ux-design-system`](skills/ui-ux-design-system/SKILL.md) | “Create a design system for my app” | nextlevelbuilder/ui-ux-pro-max-skill |
| [`design-taste-art-direction`](skills/design-taste-art-direction/SKILL.md) | “Give this page real art direction” | Leonxlnx/taste-skill |
| [`design-critique-polish`](skills/design-critique-polish/SKILL.md) | “Critique and polish this design” | pbakaus/impeccable |
| [`web-interface-audit`](skills/web-interface-audit/SKILL.md) | “Audit this interface for usability and accessibility” | vercel-labs/agent-skills web-design-guidelines |
| [`hyperframes-html-video`](skills/hyperframes-html-video/SKILL.md) | “Make a 15 second promo video from this script” | heygen-com/hyperframes hyperframes |
| [`remotion-video`](skills/remotion-video/SKILL.md) | “Make a templated video with captions in Remotion” | remotion-dev/skills remotion-best-practices |
| [`interactive-architecture-diagrams`](skills/interactive-architecture-diagrams/SKILL.md) | “Turn this system into an interactive diagram” | tt-a1i/archify |
| [`humanizer-writing`](skills/humanizer-writing/SKILL.md) | “Humanize this text, keep my voice” | blader/humanizer |
| [`ig-post`](skills/ig-post/SKILL.md) | “Make me an Instagram post with caption and hashtags” | Original to this collection |
| [`create-logo`](skills/create-logo/SKILL.md) | “Create a logo for my business and give me three options” | Original to this collection |
| [`motion-and-interaction-polish`](skills/motion-and-interaction-polish/SKILL.md) | “Polish the animations and interactions in this UI” | emilkowalski/skills emil-design-eng |

### Product, research & growth

| Skill | Try saying | Inspired by |
|---|---|---|
| [`grill-me-plan-stress-test`](skills/grill-me-plan-stress-test/SKILL.md) | “Grill me on this business plan” | mattpocock/skills grill-me |
| [`grill-with-docs`](skills/grill-with-docs/SKILL.md) | “Grill this design against our project docs” | mattpocock/skills grill-with-docs |
| [`brainstorming-design-first`](skills/brainstorming-design-first/SKILL.md) | “Brainstorm this with me before building” | obra/superpowers brainstorming |
| [`to-prd-spec`](skills/to-prd-spec/SKILL.md) | “Turn this conversation into a PRD” | mattpocock/skills to-prd |
| [`agent-reach-research`](skills/agent-reach-research/SKILL.md) | “Research this across Reddit, X, YouTube and GitHub” | Panniantong/Agent-Reach |
| [`last30days-research`](skills/last30days-research/SKILL.md) | “What are people saying about this in the last 30 days” | mvanhorn/last30days-skill |
| [`reddit-community-outreach`](skills/reddit-community-outreach/SKILL.md) | “Find Reddit threads asking for this and draft replies” | flowkit-labs/skills reddit-automation |
| [`seo-audit-and-fix-plan`](skills/seo-audit-and-fix-plan/SKILL.md) | “Audit my website SEO and give me a fix plan” | coreyhaines31/marketingskills seo-audit |
| [`conversion-copywriting`](skills/conversion-copywriting/SKILL.md) | “Write landing page copy that converts for my product” | coreyhaines31/marketingskills copywriting |
| [`pricing-and-packaging`](skills/pricing-and-packaging/SKILL.md) | “Help me price and package my product” | coreyhaines31/marketingskills pricing |
| [`ab-test-design-and-readout`](skills/ab-test-design-and-readout/SKILL.md) | “Design an A/B experiment and tell me how long to run it” | coreyhaines31/marketingskills ab-testing |

### Productivity & everyday

| Skill | Try saying | Inspired by |
|---|---|---|
| [`project-ledger`](skills/project-ledger/SKILL.md) | “Start a project ledger for this and keep it updated across chats” | Original to this collection |
| [`agent-self-files`](skills/agent-self-files/SKILL.md) | “Audit your memory and identity files and clean them up safely” | Original to this collection |
| [`conversation-handoff`](skills/conversation-handoff/SKILL.md) | “Write a handoff so another agent can continue” | mattpocock/skills handoff |
| [`continuous-learning-instincts`](skills/continuous-learning-instincts/SKILL.md) | “Learn from this session and save the lesson” | affaan-m/ECC continuous-learning-v2 |
| [`teach-me-workspace`](skills/teach-me-workspace/SKILL.md) | “Teach me this step by step with practice” | mattpocock/skills teach |
| [`career-ops-job-search`](skills/career-ops-job-search/SKILL.md) | “Score this job against my CV” | career-ops-hq/career-ops |
| [`caveman-terse-mode`](skills/caveman-terse-mode/SKILL.md) | “Caveman mode, be brief” | JuliusBrussee/caveman |
| [`action-first-answers`](skills/action-first-answers/SKILL.md) | “Action-first mode: just tell me the next step” | ayghri/i-have-adhd |

## Project ledger

Long projects outlive one conversation: context compacts, work splits across
chats, and decisions scatter. The [`project-ledger`](skills/project-ledger/SKILL.md)
skill keeps one structured record per project — binding constraints with
provenance, decisions, verified state, open items, approvals and an
append-only log — that every chat reads first and updates last, with drift
checks against reality. The format, template, renderer and validator
(standard library only) live in [`ledger/`](ledger/README.md).

## How skills are selected

The founding collection was ranked by skills.sh installs and selected from the most-starred Claude/agent-skill repositories on GitHub. Popularity was checked on 26 December 2026 for the founding collection and 28–29 December 2026 for the expansion toward 60, and the collection will grow as new skills pass the same quality bar.

Installs and stars measure attention, not quality, so lookalikes, bundle-inflated entries, near-duplicates and capabilities Muse already provides were excluded. Each selected workflow was then rewritten for Muse’s tools, memory, browser, artifacts and approval model.

## Install one skill manually

Copy any folder from [`skills/`](skills/) into `~/workspace/custom-skills/` in Muse. Keep `SKILL.md` and `skill.yaml` together and keep the folder name unchanged.

## Tests & benchmarks

The collection is checked by an automated test suite and measured by offline
benchmarks — standard library only, no network, no LLM calls:

```bash
python3 -m unittest discover -s tests -v   # format, frontmatter, README, catalogue, safety
python3 scripts/validate_skills.py         # the validator CI runs
python3 benchmarks/run_benchmarks.py       # sizes, trigger proxy, timings
```

Tests cover skill-folder shape (exactly `SKILL.md` + `skill.yaml`, no
symlinks or executables), kebab-case naming across folder, `skill.yaml` and
frontmatter, README coverage and links, that the
[searchable catalogue](https://muse-skills.netlify.app/) in `docs/`
stays in sync with `skills/` (per-skill pages, sitemap, `llms.txt`, and a
byte-for-byte rebuild via `scripts/build_site.py`), and a safety scan for
dangerous instructions or embedded secrets. Benchmarks report per-skill size
and estimated token cost, a deterministic keyword-overlap proxy for trigger
discoverability against the "try saying" prompts above (plus negative
prompts no skill should claim), and validation/index/install timings. The
trigger numbers are a lexical proxy, not a measure of LLM routing. See
[benchmarks/README.md](benchmarks/README.md) for methodology and the
committed [baseline results](benchmarks/results/RESULTS.md).

## Contributors

Built and maintained by [Mohsen (@mossen)](https://github.com/mossen), with Muse. Upstream projects that inspired each skill are credited in the tables above and in [`skills.json`](skills.json).

Contributions are welcome and credited here and in the release notes. The fastest way in: request a skill, report a trigger that misfires, or open a pull request following the quality rules below.

## Contributing

Skill requests, trigger fixes and new native skills are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. The goal is a trusted collection, not the biggest catalogue.

## Roadmap

See [ROADMAP.md](ROADMAP.md) for the plan to reach 100 curated skills in installable packs, add a searchable catalogue and publish trigger-test results.

## Licence

MIT. See [LICENSE](LICENSE).

If these skills help your Muse, please star the repository so other Muse users can find it.
