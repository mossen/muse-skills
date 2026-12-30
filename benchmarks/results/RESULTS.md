# Benchmark results

Generated 2026-12-30 by `python3 benchmarks/run_benchmarks.py`.
Offline and deterministic except timings, which are machine-dependent
wall-clock medians — compare only runs on the same machine.

## Headline numbers

| Metric | Value |
|---|---|
| Skills measured | 61 |
| Total size | 152,102 bytes |
| Total estimated tokens (chars/4) | 37,980 |
| Per-skill bytes (min / median / max) | 1,722 / 2,128 / 7,032 |
| Trigger top-1 accuracy (lexical proxy) | 93.4% of 61 prompts |
| Trigger top-3 accuracy (lexical proxy) | 100.0% |
| Mean prompt keyword coverage | 63.1% |
| Negative-prompt false-positive rate | 16.7% of 12 prompts |
| Validation runtime (median) | 55.91 ms |
| Discovery index build (median) | 6.97 ms |
| Install-copy simulation (median) | 23.21 ms |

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
| Convert 50 US dollars to Australian dollars | `conversion-copywriting` | 0.2 |

Full per-skill and per-case detail: [results.json](results.json).
