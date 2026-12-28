# Benchmark results

Generated 2026-12-28 by `python3 benchmarks/run_benchmarks.py`.
Offline and deterministic except timings, which are machine-dependent
wall-clock medians — compare only runs on the same machine.

## Headline numbers

| Metric | Value |
|---|---|
| Skills measured | 43 |
| Total size | 99,275 bytes |
| Total estimated tokens (chars/4) | 24,801 |
| Per-skill bytes (min / median / max) | 1,722 / 1,973 / 6,460 |
| Trigger top-1 accuracy (lexical proxy) | 88.4% of 43 prompts |
| Trigger top-3 accuracy (lexical proxy) | 100.0% |
| Mean prompt keyword coverage | 61.3% |
| Negative-prompt false-positive rate | 16.7% of 12 prompts |
| Validation runtime (median) | 50.41 ms |
| Discovery index build (median) | 4.22 ms |
| Install-copy simulation (median) | 9.84 ms |

Trigger accuracy is a deterministic keyword-overlap proxy for how well
each skill's name, title and trigger description match the README
"try saying" prompts. It is **not** a measure of LLM routing quality.

## Prompts whose expected skill was not ranked first

| Prompt | Expected | Ranked first | Expected rank |
|---|---|---|---|
| Map this codebase so I can ask questions about it | `codebase-knowledge-graph` | `understand-unfamiliar-codebase` | 2 |
| Diagnose this bug properly before fixing | `diagnosing-bugs` | `test-driven-development` | 3 |
| Ponytail mode, smallest working solution | `ponytail-minimal-code` | `caveman-terse-mode` | 2 |
| Make this React page faster and prove it | `react-performance` | `design-taste-art-direction` | 3 |
| Create a design system for my app | `ui-ux-design-system` | `create-logo` | 2 |

## Negative prompts above the no-match threshold

| Prompt | Matched | Score |
|---|---|---|
| Book me a flight to Melbourne next Friday | `react-performance` | 0.2 |
| Who won the football last night? | `last30days-research` | 0.25 |

Full per-skill and per-case detail: [results.json](results.json).
