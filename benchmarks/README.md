# Benchmarks

Honest, reproducible, offline benchmarks for this collection. No network, no
LLM calls, no third-party packages — Python 3 standard library only.

## Run

```bash
python3 benchmarks/run_benchmarks.py           # writes results/results.json + results/RESULTS.md
python3 benchmarks/run_benchmarks.py --stdout  # print JSON, write nothing
python3 -m unittest discover -s tests -v       # the test suite
```

## What is measured

- **Size** — bytes per skill and in aggregate, plus estimated tokens
  (characters / 4, a rough estimate, not a tokenizer). This is the context
  cost of loading a skill, and why `include_in_prompt: false` matters.
- **Trigger quality (lexical proxy)** — every prompt in
  [cases.json](cases.json) is scored against each skill's name, title and
  trigger description using IDF-weighted keyword overlap with crude stemming.
  Positive prompts are the README "try saying" examples (one per skill);
  negative prompts are everyday requests no skill here should claim.
  Reported: top-1 and top-3 accuracy, mean prompt keyword coverage, and the
  negative false-positive rate at a fixed no-match threshold.
- **Timings** — validation runtime, discovery-index build time and an
  install-copy simulation (copying every skill folder to a temp directory),
  each as a median of repeated runs.

## What is not measured

Trigger accuracy here is a deterministic keyword proxy for discoverability.
It is **not** a measure of how Muse or any other LLM will actually route a
request, and it says nothing about the quality of a skill's workflow once
loaded. Timings are machine-dependent wall-clock numbers; compare only runs
on the same machine. The committed [results](results/RESULTS.md) are a
baseline to diff against after changes, not a claim about other collections.

## Adding cases

When you add a skill, add its README "try saying" example to `cases.json`
(the test suite fails if a skill has no positive case) and rerun the
benchmarks so the committed baseline stays current.
