# Benchmark results

Generated 2026-12-29 by `python3 benchmarks/run_benchmarks.py`.
Offline and deterministic except timings, which are machine-dependent
wall-clock medians — compare only runs on the same machine.

## Headline numbers

| Metric | Value |
|---|---|
| Skills measured | 60 |
| Total size | 144,785 bytes |
| Total estimated tokens (chars/4) | 36,156 |
| Per-skill bytes (min / median / max) | 1,722 / 2,116 / 6,460 |
| Trigger top-1 accuracy (lexical proxy) | 93.3% of 60 prompts |
| Trigger top-3 accuracy (lexical proxy) | 100.0% |
| Mean prompt keyword coverage | 62.9% |
| Negative-prompt false-positive rate | 8.3% of 12 prompts |
| Validation runtime (median) | 77.58 ms |
| Discovery index build (median) | 12.39 ms |
| Install-copy simulation (median) | 55.41 ms |

Trigger accuracy is a deterministic keyword-overlap proxy for how well
each skill's name, title and trigger description match the README
"try saying" prompts. It is **not** a measure of LLM routing quality.

## Prompts whose expected skill was not ranked first

| Prompt | Expected | Ranked first | Expected rank |
|---|---|---|---|
| Map this codebase so I can ask questions about it | `codebase-knowledge-graph` | `understand-unfamiliar-codebase` | 2 |
| Ponytail mode, smallest working solution | `ponytail-minimal-code` | `caveman-terse-mode` | 2 |
| Make this React page faster and prove it | `react-performance` | `react-composition-patterns` | 2 |
| Create a design system for my app | `ui-ux-design-system` | `create-logo` | 2 |

## Negative prompts above the no-match threshold

| Prompt | Matched | Score |
|---|---|---|
| Who won the football last night? | `last30days-research` | 0.25 |

Full per-skill and per-case detail: [results.json](results.json).
