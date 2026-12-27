#!/usr/bin/env python3
"""Reproducible, offline benchmarks for the skill collection.

No network, no LLM calls, no third-party packages. What is measured:

- Size: bytes and estimated tokens (chars / 4, labelled an estimate) per
  skill and in aggregate — the context cost of loading a skill.
- Trigger quality (lexical proxy): each benchmark prompt in cases.json is
  scored against every skill's name + title + trigger description by
  IDF-weighted keyword overlap. Top-1 / top-3 accuracy on positive prompts
  and the false-positive rate on negative prompts are reported. This is a
  deterministic keyword proxy for discoverability, NOT a measure of how an
  LLM will actually route requests.
- Keyword coverage: how much of each positive prompt's vocabulary appears
  in the expected skill's trigger description.
- Timings: validation runtime, discovery-index build time and an
  install-copy simulation. Timings are machine-dependent; treat them as
  order-of-magnitude, and compare only runs on the same machine.

Usage:
    python3 benchmarks/run_benchmarks.py            # write results/ files
    python3 benchmarks/run_benchmarks.py --stdout   # print JSON, write nothing
"""
from __future__ import annotations

import argparse
import json
import math
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from skill_data import load_skills  # noqa: E402

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "before", "by", "can", "do",
    "does", "for", "from", "give", "help", "how", "i", "in", "into", "is",
    "it", "me", "my", "of", "on", "or", "please", "so", "that", "the",
    "this", "to", "use", "want", "what", "when", "who", "with", "you", "your",
}
TOKEN = re.compile(r"[a-z0-9]+")
# A prompt scoring below this against every skill counts as "no match".
# Set above what a single generic shared word (e.g. "next", "last") scores,
# below the weakest genuine example prompt in the baseline.
NO_MATCH_THRESHOLD = 0.20
TIMING_REPEATS = 5


def tokens(text: str) -> list[str]:
    return [t for t in TOKEN.findall(text.lower()) if t not in STOPWORDS and len(t) > 1]


def stem(word: str) -> str:
    """Crude suffix stripping so 'design' matches 'designing'."""
    for suffix in ("ing", "edly", "ed", "es", "s"):
        if word.endswith(suffix) and len(word) - len(suffix) >= 3:
            return word[: -len(suffix)]
    return word


def stemmed(text: str) -> list[str]:
    return [stem(t) for t in tokens(text)]


def build_index(skills) -> tuple[dict[str, Counter], dict[str, float]]:
    """Per-skill term counts plus inverse document frequency across skills."""
    docs = {}
    for skill in skills:
        text = f"{skill.name.replace('-', ' ')} {skill.title} {skill.description}"
        docs[skill.name] = Counter(stemmed(text))
    df = Counter()
    for counts in docs.values():
        df.update(counts.keys())
    n = len(docs)
    idf = {term: math.log((n + 1) / (count + 1)) + 1.0 for term, count in df.items()}
    return docs, idf


def rank(prompt: str, docs, idf) -> list[tuple[str, float]]:
    """Rank skills for a prompt by IDF-weighted keyword overlap, 0..1-ish."""
    prompt_terms = set(stemmed(prompt))
    if not prompt_terms:
        return [(name, 0.0) for name in sorted(docs)]
    # Terms absent from every description are maximally discriminative, so
    # they carry the highest IDF weight rather than being ignored.
    unseen = max(idf.values(), default=1.0)
    prompt_weight = sum(idf.get(t, unseen) for t in prompt_terms)
    scored = []
    for name, counts in docs.items():
        matched = sum(idf.get(t, unseen) for t in prompt_terms if t in counts)
        scored.append((name, matched / prompt_weight if prompt_weight else 0.0))
    # Deterministic: score desc, then name asc for ties.
    return sorted(scored, key=lambda item: (-item[1], item[0]))


def trigger_benchmark(skills) -> dict:
    cases = json.loads((ROOT / "benchmarks" / "cases.json").read_text(encoding="utf-8"))
    docs, idf = build_index(skills)
    by_name = {s.name: s for s in skills}

    rows, top1, top3, coverages = [], 0, 0, []
    for case in cases["positive"]:
        ranking = rank(case["prompt"], docs, idf)
        names = [name for name, _ in ranking]
        expected = case["expected"]
        top1 += names[0] == expected
        top3 += expected in names[:3]
        prompt_terms = set(stemmed(case["prompt"]))
        desc_terms = set(stemmed(by_name[expected].description))
        coverage = (
            len(prompt_terms & desc_terms) / len(prompt_terms) if prompt_terms else 0.0
        )
        coverages.append(coverage)
        rows.append(
            {
                "prompt": case["prompt"],
                "expected": expected,
                "top1": names[0],
                "top1_score": round(ranking[0][1], 4),
                "expected_rank": names.index(expected) + 1,
                "keyword_coverage": round(coverage, 4),
            }
        )

    false_positives = []
    for case in cases["negative"]:
        ranking = rank(case["prompt"], docs, idf)
        if ranking[0][1] >= NO_MATCH_THRESHOLD:
            false_positives.append(
                {"prompt": case["prompt"], "matched": ranking[0][0],
                 "score": round(ranking[0][1], 4)}
            )

    total = len(cases["positive"])
    return {
        "method": "IDF-weighted keyword overlap of prompt vs name+title+description (lexical proxy, not LLM routing)",
        "positive_cases": total,
        "negative_cases": len(cases["negative"]),
        "top1_accuracy": round(top1 / total, 4) if total else 0.0,
        "top3_accuracy": round(top3 / total, 4) if total else 0.0,
        "mean_keyword_coverage": round(statistics.mean(coverages), 4) if coverages else 0.0,
        "negative_false_positive_rate": round(
            len(false_positives) / len(cases["negative"]), 4
        ) if cases["negative"] else 0.0,
        "no_match_threshold": NO_MATCH_THRESHOLD,
        "misses": [r for r in rows if r["expected_rank"] > 1],
        "false_positives": false_positives,
        "cases": rows,
    }


def size_benchmark(skills) -> dict:
    per_skill = []
    for skill in skills:
        md_bytes = len(skill.skill_md.encode("utf-8"))
        yaml_bytes = len(skill.skill_yaml_text.encode("utf-8"))
        per_skill.append(
            {
                "skill": skill.name,
                "skill_md_bytes": md_bytes,
                "skill_yaml_bytes": yaml_bytes,
                "total_bytes": md_bytes + yaml_bytes,
                "estimated_tokens": round((len(skill.skill_md) + len(skill.skill_yaml_text)) / 4),
                "description_chars": len(skill.description),
            }
        )
    totals = [row["total_bytes"] for row in per_skill]
    return {
        "token_estimate_method": "characters / 4 (rough estimate, not a tokenizer)",
        "skill_count": len(per_skill),
        "total_bytes": sum(totals),
        "total_estimated_tokens": sum(r["estimated_tokens"] for r in per_skill),
        "per_skill_bytes": {
            "min": min(totals),
            "median": statistics.median(totals),
            "max": max(totals),
        },
        "description_chars": {
            "min": min(r["description_chars"] for r in per_skill),
            "median": statistics.median(r["description_chars"] for r in per_skill),
            "max": max(r["description_chars"] for r in per_skill),
        },
        "per_skill": per_skill,
    }


def _median_ms(fn, repeats: int = TIMING_REPEATS) -> float:
    samples = []
    for _ in range(repeats):
        start = time.perf_counter()
        fn()
        samples.append((time.perf_counter() - start) * 1000)
    return round(statistics.median(samples), 2)


def timing_benchmark(skills) -> dict:
    def validate():
        subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "validate_skills.py")],
            capture_output=True,
            check=True,
        )

    def build():
        build_index(load_skills())

    def install_copy():
        with tempfile.TemporaryDirectory() as tmp:
            for skill in skills:
                shutil.copytree(skill.folder, Path(tmp) / skill.name)

    return {
        "caveat": "Machine-dependent wall-clock medians; compare only same-machine runs.",
        "repeats": TIMING_REPEATS,
        "validation_ms": _median_ms(validate),
        "index_build_ms": _median_ms(build),
        "install_copy_ms": _median_ms(install_copy),
    }


def run() -> dict:
    skills = load_skills()
    return {
        "generated": date.today().isoformat(),
        "note": "Baseline for the collection as committed; rerun after changes and compare.",
        "sizes": size_benchmark(skills),
        "trigger": trigger_benchmark(skills),
        "timings": timing_benchmark(skills),
    }


def render_markdown(results: dict) -> str:
    sizes, trigger, timings = results["sizes"], results["trigger"], results["timings"]
    lines = [
        "# Benchmark results",
        "",
        f"Generated {results['generated']} by `python3 benchmarks/run_benchmarks.py`.",
        "Offline and deterministic except timings, which are machine-dependent",
        "wall-clock medians — compare only runs on the same machine.",
        "",
        "## Headline numbers",
        "",
        "| Metric | Value |",
        "|---|---|",
        f"| Skills measured | {sizes['skill_count']} |",
        f"| Total size | {sizes['total_bytes']:,} bytes |",
        f"| Total estimated tokens (chars/4) | {sizes['total_estimated_tokens']:,} |",
        f"| Per-skill bytes (min / median / max) | {sizes['per_skill_bytes']['min']:,} / "
        f"{sizes['per_skill_bytes']['median']:,.0f} / {sizes['per_skill_bytes']['max']:,} |",
        f"| Trigger top-1 accuracy (lexical proxy) | {trigger['top1_accuracy']:.1%} "
        f"of {trigger['positive_cases']} prompts |",
        f"| Trigger top-3 accuracy (lexical proxy) | {trigger['top3_accuracy']:.1%} |",
        f"| Mean prompt keyword coverage | {trigger['mean_keyword_coverage']:.1%} |",
        f"| Negative-prompt false-positive rate | {trigger['negative_false_positive_rate']:.1%} "
        f"of {trigger['negative_cases']} prompts |",
        f"| Validation runtime (median) | {timings['validation_ms']} ms |",
        f"| Discovery index build (median) | {timings['index_build_ms']} ms |",
        f"| Install-copy simulation (median) | {timings['install_copy_ms']} ms |",
        "",
        "Trigger accuracy is a deterministic keyword-overlap proxy for how well",
        "each skill's name, title and trigger description match the README",
        "\"try saying\" prompts. It is **not** a measure of LLM routing quality.",
        "",
    ]
    if trigger["misses"]:
        lines += ["## Prompts whose expected skill was not ranked first", "",
                  "| Prompt | Expected | Ranked first | Expected rank |",
                  "|---|---|---|---|"]
        for miss in trigger["misses"]:
            lines.append(
                f"| {miss['prompt']} | `{miss['expected']}` | `{miss['top1']}` "
                f"| {miss['expected_rank']} |"
            )
        lines.append("")
    if trigger["false_positives"]:
        lines += ["## Negative prompts above the no-match threshold", "",
                  "| Prompt | Matched | Score |", "|---|---|---|"]
        for fp in trigger["false_positives"]:
            lines.append(f"| {fp['prompt']} | `{fp['matched']}` | {fp['score']} |")
        lines.append("")
    lines += ["Full per-skill and per-case detail: [results.json](results.json).", ""]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stdout", action="store_true", help="print JSON, write nothing")
    args = parser.parse_args()

    results = run()
    if args.stdout:
        print(json.dumps(results, indent=2))
        return 0

    out = ROOT / "benchmarks" / "results"
    out.mkdir(parents=True, exist_ok=True)
    (out / "results.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    (out / "RESULTS.md").write_text(render_markdown(results), encoding="utf-8")
    trigger = results["trigger"]
    print(
        f"Wrote benchmarks/results/results.json and RESULTS.md "
        f"(top-1 {trigger['top1_accuracy']:.1%}, top-3 {trigger['top3_accuracy']:.1%}, "
        f"false positives {trigger['negative_false_positive_rate']:.1%})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
