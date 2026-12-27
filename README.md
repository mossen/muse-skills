# Muse Skills

### Not thousands of random skills. The best agent skills, rebuilt as native, tested, installable Muse skills.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Skills](https://img.shields.io/badge/skills-curated-blue.svg)](#the-skills)
[![Native Muse](https://img.shields.io/badge/format-native%20Muse-purple.svg)](#why-native-matters)
[![Validate skills](https://github.com/mossen/muse-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/mossen/muse-skills/actions/workflows/validate.yml)
[![GitHub stars](https://img.shields.io/github/stars/mossen/muse-skills?style=social)](https://github.com/mossen/muse-skills/stargazers)

**The most popular Claude and AI-agent skills, rebuilt specifically for [Muse](https://muse.ai/), Meta’s personal AI agent.**

Every skill is an original Muse-native rewrite with a `SKILL.md` and `skill.yaml`. Each `SKILL.md` also carries standard Agent Skills frontmatter with a kebab-case name, so the same collection installs natively in Muse with one prompt and into Claude Code, Cursor, Codex and other agents with the `skills` CLI. Skills load on demand through Muse’s skill search, so they add capability without bloating every prompt. There are no copied imports, scripts or binaries inside the skill folders.

![Install Muse Skills](assets/demo.svg)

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

## Start here

| If you are… | Try first |
|---|---|
| A developer | `diagnosing_bugs`, `code_review_two_axis`, `security_audit_multi_agent`, `test_driven_development` |
| A creator | `hyperframes_html_video`, `frontend_design`, `design_taste_art_direction`, `humanizer_writing` |
| A founder/product builder | `grill_me_plan_stress_test`, `to_prd_spec`, `brainstorming_design_first`, `last30days_research` |
| A Muse power user | `find_and_vet_skills`, `skill_creator_evals`, `conversation_handoff`, `continuous_learning_instincts` |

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
| [`find_and_vet_skills`](skills/find_and_vet_skills/SKILL.md) | “Find a skill for X and check it is safe” | vercel-labs/skills find-skills |
| [`diagnosing_bugs`](skills/diagnosing_bugs/SKILL.md) | “Diagnose this bug properly before fixing” | mattpocock/skills diagnosing-bugs |
| [`test_driven_development`](skills/test_driven_development/SKILL.md) | “Build this feature test first” | mattpocock/skills tdd |
| [`code_review_two_axis`](skills/code_review_two_axis/SKILL.md) | “Review this diff against the spec and standards” | mattpocock/skills code-review |
| [`improve_codebase_architecture`](skills/improve_codebase_architecture/SKILL.md) | “Scan this codebase for architecture improvements” | mattpocock/skills improve-codebase-architecture |
| [`deep_module_design`](skills/deep_module_design/SKILL.md) | “Design a clean interface for this module” | mattpocock/skills codebase-design |
| [`domain_modeling`](skills/domain_modeling/SKILL.md) | “Build a glossary and domain model for this project” | mattpocock/skills domain-modeling |
| [`karpathy_coding_principles`](skills/karpathy_coding_principles/SKILL.md) | “Use Karpathy principles for this code change” | multica-ai/andrej-karpathy-skills |
| [`ponytail_minimal_code`](skills/ponytail_minimal_code/SKILL.md) | “Ponytail mode, smallest working solution” | DietrichGebert/ponytail |
| [`react_performance`](skills/react_performance/SKILL.md) | “Make this React page faster and prove it” | vercel-labs/agent-skills vercel-react-best-practices |
| [`codebase_knowledge_graph`](skills/codebase_knowledge_graph/SKILL.md) | “Map this codebase so I can ask questions about it” | Graphify-Labs/graphify |
| [`understand_unfamiliar_codebase`](skills/understand_unfamiliar_codebase/SKILL.md) | “Help me understand this codebase” | KnowifyLab/Understand-Anything |
| [`security_audit_multi_agent`](skills/security_audit_multi_agent/SKILL.md) | “Run a security audit on this project” | cloudflare/security-audit-skill |
| [`ship_review_browser_qa`](skills/ship_review_browser_qa/SKILL.md) | “Review, QA in the browser, then prepare to ship” | garrytan/gstack |
| [`spec_to_ship_lifecycle`](skills/spec_to_ship_lifecycle/SKILL.md) | “Take this feature from spec to ship” | addyosmani/agent-skills |
| [`issue_triage`](skills/issue_triage/SKILL.md) | “Triage these bug reports into ready briefs” | mattpocock/skills triage |
| [`skill_creator_evals`](skills/skill_creator_evals/SKILL.md) | “Create a skill for this workflow and test it” | anthropics/skills skill-creator |

### Design & creator

| Skill | Try saying | Inspired by |
|---|---|---|
| [`mobile_app_design`](skills/mobile_app_design/SKILL.md) | “Design my app idea as tappable screens” | designed-by-ai/skills design-mobile-apps |
| [`frontend_design`](skills/frontend_design/SKILL.md) | “Redesign this landing page so it does not look generic” | anthropics/skills frontend-design |
| [`interactive_prototype`](skills/interactive_prototype/SKILL.md) | “Prototype this flow so I can click it” | mattpocock/skills prototype |
| [`ui_ux_design_system`](skills/ui_ux_design_system/SKILL.md) | “Create a design system for my app” | nextlevelbuilder/ui-ux-pro-max-skill |
| [`design_taste_art_direction`](skills/design_taste_art_direction/SKILL.md) | “Give this page real art direction” | Leonxlnx/taste-skill |
| [`design_critique_polish`](skills/design_critique_polish/SKILL.md) | “Critique and polish this design” | pbakaus/impeccable |
| [`web_interface_audit`](skills/web_interface_audit/SKILL.md) | “Audit this interface for usability and accessibility” | vercel-labs/agent-skills web-design-guidelines |
| [`hyperframes_html_video`](skills/hyperframes_html_video/SKILL.md) | “Make a 15 second promo video from this script” | heygen-com/hyperframes hyperframes |
| [`remotion_video`](skills/remotion_video/SKILL.md) | “Make a templated video with captions in Remotion” | remotion-dev/skills remotion-best-practices |
| [`interactive_architecture_diagrams`](skills/interactive_architecture_diagrams/SKILL.md) | “Turn this system into an interactive diagram” | tt-a1i/archify |
| [`humanizer_writing`](skills/humanizer_writing/SKILL.md) | “Humanize this text, keep my voice” | blader/humanizer |

### Product, research & growth

| Skill | Try saying | Inspired by |
|---|---|---|
| [`grill_me_plan_stress_test`](skills/grill_me_plan_stress_test/SKILL.md) | “Grill me on this business plan” | mattpocock/skills grill-me |
| [`grill_with_docs`](skills/grill_with_docs/SKILL.md) | “Grill this design against our project docs” | mattpocock/skills grill-with-docs |
| [`brainstorming_design_first`](skills/brainstorming_design_first/SKILL.md) | “Brainstorm this with me before building” | obra/superpowers brainstorming |
| [`to_prd_spec`](skills/to_prd_spec/SKILL.md) | “Turn this conversation into a PRD” | mattpocock/skills to-prd |
| [`agent_reach_research`](skills/agent_reach_research/SKILL.md) | “Research this across Reddit, X, YouTube and GitHub” | Panniantong/Agent-Reach |
| [`last30days_research`](skills/last30days_research/SKILL.md) | “What are people saying about this in the last 30 days” | mvanhorn/last30days-skill |
| [`reddit_community_outreach`](skills/reddit_community_outreach/SKILL.md) | “Find Reddit threads asking for this and draft replies” | flowkit-labs/skills reddit-automation |

### Productivity & everyday

| Skill | Try saying | Inspired by |
|---|---|---|
| [`conversation_handoff`](skills/conversation_handoff/SKILL.md) | “Write a handoff so another agent can continue” | mattpocock/skills handoff |
| [`continuous_learning_instincts`](skills/continuous_learning_instincts/SKILL.md) | “Learn from this session and save the lesson” | affaan-m/ECC continuous-learning-v2 |
| [`teach_me_workspace`](skills/teach_me_workspace/SKILL.md) | “Teach me this step by step with practice” | mattpocock/skills teach |
| [`career_ops_job_search`](skills/career_ops_job_search/SKILL.md) | “Score this job against my CV” | career-ops-hq/career-ops |
| [`caveman_terse_mode`](skills/caveman_terse_mode/SKILL.md) | “Caveman mode, be brief” | JuliusBrussee/caveman |

## How skills are selected

The founding collection was ranked by skills.sh installs and selected from the most-starred Claude/agent-skill repositories on GitHub. Popularity was checked on 26 December 2026, and the collection will grow as new skills pass the same quality bar.

Installs and stars measure attention, not quality, so lookalikes, bundle-inflated entries, near-duplicates and capabilities Muse already provides were excluded. Each selected workflow was then rewritten for Muse’s tools, memory, browser, artifacts and approval model.

## Install one skill manually

Copy any folder from [`skills/`](skills/) into `~/workspace/custom-skills/` in Muse. Keep `SKILL.md` and `skill.yaml` together and keep the folder name unchanged.

## Contributing

Skill requests, trigger fixes and new native skills are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. The goal is a trusted collection, not the biggest catalogue.

## Roadmap

See [ROADMAP.md](ROADMAP.md) for the plan to reach 100 curated skills in installable packs, add a searchable catalogue and publish trigger-test results.

## Licence

MIT. See [LICENSE](LICENSE).

If these skills help your Muse, please star the repository so other Muse users can find it.
