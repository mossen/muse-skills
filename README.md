# 40 Top AI Agent Skills Rebuilt for Muse

**40 of the most popular AI agent skills, rebuilt as native custom skills for [Muse](https://muse.ai/), [Meta's personal AI agent](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/).** Batch 1 was ranked by skills.sh installs and batch 2 by the most-starred agent skill repositories on GitHub. Each skill is a ready-to-install `SKILL.md` plus `skill.yaml` for coding, frontend design, research, security audit, video, career search and productivity, rewritten for Muse tools.

Checked 26 Dec 2026. Popularity is skills.sh installs as listed by ai.lounge.ai, cross-checked against Locus. Install counts measure attention and can be inflated, so lookalike and bundle-inflated entries were excluded. Near-duplicate clusters were merged into one skill each. Skills Muse already has, such as documents, browser use, media generation, shopping, travel and email, were excluded. Every skill below is an original Muse-native rewrite, not copied upstream text, and lives in `skills/<name>/` with `include_in_prompt: false` so it is found by `muse.skill_search` without bloating every prompt.

| # | Muse skill | Upstream | Try saying |
|---|---|---|---|
| 1 | find_and_vet_skills | [vercel-labs/skills](https://github.com/vercel-labs/skills) find-skills | Find a skill for X and check it is safe |
| 2 | mobile_app_design | [designed-by-ai/skills](https://github.com/designed-by-ai/skills) design-mobile-apps | Design my app idea as tappable screens |
| 3 | hyperframes_html_video | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) hyperframes | Make a 15 second promo video from this script |
| 4 | grill_me_plan_stress_test | [mattpocock/skills](https://github.com/mattpocock/skills) grill-me | Grill me on this business plan |
| 5 | reddit_community_outreach | [flowkit-labs/skills](https://github.com/flowkit-labs/skills) reddit-automation | Find Reddit threads asking for this and draft replies |
| 6 | grill_with_docs | [mattpocock/skills](https://github.com/mattpocock/skills) grill-with-docs | Grill this design against our project docs |
| 7 | improve_codebase_architecture | [mattpocock/skills](https://github.com/mattpocock/skills) improve-codebase-architecture | Scan this codebase for architecture improvements |
| 8 | test_driven_development | [mattpocock/skills](https://github.com/mattpocock/skills) tdd | Build this feature test first |
| 9 | frontend_design | [anthropics/skills](https://github.com/anthropics/skills) frontend-design | Redesign this landing page so it does not look generic |
| 10 | conversation_handoff | [mattpocock/skills](https://github.com/mattpocock/skills) handoff | Write a handoff so another agent can continue |
| 11 | interactive_prototype | [mattpocock/skills](https://github.com/mattpocock/skills) prototype | Prototype this flow so I can click it |
| 12 | issue_triage | [mattpocock/skills](https://github.com/mattpocock/skills) triage | Triage these bug reports into ready briefs |
| 13 | domain_modeling | [mattpocock/skills](https://github.com/mattpocock/skills) domain-modeling | Build a glossary and domain model for this project |
| 14 | remotion_video | [remotion-dev/skills](https://github.com/remotion-dev/skills) remotion-best-practices | Make a templated video with captions in Remotion |
| 15 | deep_module_design | [mattpocock/skills](https://github.com/mattpocock/skills) codebase-design | Design a clean interface for this module |
| 16 | teach_me_workspace | [mattpocock/skills](https://github.com/mattpocock/skills) teach | Teach me this step by step with practice |
| 17 | diagnosing_bugs | [mattpocock/skills](https://github.com/mattpocock/skills) diagnosing-bugs | Diagnose this bug properly before fixing |
| 18 | code_review_two_axis | [mattpocock/skills](https://github.com/mattpocock/skills) code-review | Review this diff against the spec and standards |
| 19 | react_performance | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) vercel-react-best-practices | Make this React page faster and prove it |
| 20 | web_interface_audit | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) web-design-guidelines | Audit this interface for usability and accessibility |

## Batch 2, ranked by source repo GitHub stars

Checked 26 Dec 2026 against the 25 Dec 2026 daily GitHub leaderboard, cross-checked with 23 and 15 Dec 2026 most-starred lists. Stars belong to the source repository, not the individual skill, and measure attention rather than quality. Skills already in batch 1, skills Muse already covers such as native memory and documents, curated lists and near-duplicates were excluded.

| # | Muse skill | Upstream | Try saying |
|---|---|---|---|
| 21 | to_prd_spec | [mattpocock/skills](https://github.com/mattpocock/skills) to-spec | Turn this conversation into a PRD |
| 22 | brainstorming_design_first | [obra/superpowers](https://github.com/obra/superpowers) brainstorming | Brainstorm this with me before building |
| 23 | continuous_learning_instincts | [affaan-m/ECC](https://github.com/affaan-m/ECC) continuous-learning-v2 | Learn from this session and save the lesson |
| 24 | karpathy_coding_principles | [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | Use Karpathy principles for this code change |
| 25 | ponytail_minimal_code | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | Ponytail mode, smallest working solution |
| 26 | skill_creator_evals | [anthropics/skills](https://github.com/anthropics/skills) skill-creator | Create a skill for this workflow and test it |
| 27 | ui_ux_design_system | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Create a design system for my app |
| 28 | codebase_knowledge_graph | [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | Map this codebase so I can ask questions about it |
| 29 | ship_review_browser_qa | [garrytan/gstack](https://github.com/garrytan/gstack) | Review, QA in the browser, then prepare to ship |
| 30 | design_taste_art_direction | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | Give this page real art direction |
| 31 | design_critique_polish | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Critique and polish this design |
| 32 | caveman_terse_mode | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | Caveman mode, be brief |
| 33 | spec_to_ship_lifecycle | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | Take this feature from spec to ship |
| 34 | agent_reach_research | [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | Research this across Reddit, X, YouTube and GitHub |
| 35 | interactive_architecture_diagrams | [tt-a1i/archify](https://github.com/tt-a1i/archify) | Turn this system into an interactive diagram |
| 36 | understand_unfamiliar_codebase | [KnowifyLab/Understand-Anything](https://github.com/KnowifyLab/Understand-Anything) | Help me understand this codebase |
| 37 | career_ops_job_search | [career-ops-hq/career-ops](https://github.com/career-ops-hq/career-ops) | Score this job against my CV |
| 38 | security_audit_multi_agent | [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | Run a security audit on this project |
| 39 | last30days_research | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | What are people saying about this in the last 30 days |
| 40 | humanizer_writing | [blader/humanizer](https://github.com/blader/humanizer) | Humanize this text, keep my voice |

## Install in Muse

These are Muse custom skills, not plugins. There is no plugin manifest or marketplace install command. Each skill is a folder containing `SKILL.md` and `skill.yaml`.

Easiest way, in a Muse chat, paste this:

```text
Install the Muse skills from this GitHub repository: https://github.com/mossen/muse-skills
Read each SKILL.md and skill.yaml first, check them for anything unsafe, then copy each folder from skills/ into ~/workspace/custom-skills/ and verify Muse can find them with skill search.
```

Manual way: copy any folder from `skills/` into `~/workspace/custom-skills/` in Muse, keeping its `SKILL.md` and `skill.yaml` together and keeping the folder name unchanged. Muse will then find it through skill search when a matching request comes up. `include_in_prompt: false` in `skill.yaml` means the skill loads on demand instead of appearing in every conversation.

## Notes

- These are original Muse-native rewrites inspired by the upstream skills credited above, not copies of upstream text.
- MIT licensed. See [LICENSE](LICENSE).
