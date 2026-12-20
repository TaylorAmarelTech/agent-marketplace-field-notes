# Agent Marketplace Field Notes

What can a buyer actually conclude from a benchmark, a marketplace listing or an approval screen? These notes pair each claim with a counterexample and a check a buyer can repeat.

[Read all twelve findings](findings.md) · [Inspect the eight benchmark rows](care-prep.json) · [Review the source register](sources.json)

## When the cheaper harness completes zero runs

On HarnessRouter’s synthetic Care Prep task, Claude Code with Sonnet 4.6 showed **83.5 credits** and Hermes with the same model showed **39.6**. That is a **2.11×** difference. Claude Code completed three of five attempts. Hermes completed zero, leaving its strict grounding rate undefined. The price gap alone cannot tell a buyer which configuration costs less per qualifying result. [HarnessRouter benchmark](https://harnessrouter.ai/benchmarks)

| Model | Harnesses, higher credits first | Displayed credits | Ratio | Completed out of 5 | Strict pass rate among completions |
| --- | --- | ---: | ---: | ---: | ---: |
| Sonnet 4.6 | Claude Code / Hermes | 83.5 / 39.6 | 2.11× | 3 / 0 | 67% / undefined |
| GPT-5.2 | Codex / Hermes | 0.72 / 0.47 | 1.53× | 5 / 5 | 0% / 0% |
| Opus 4.8 | Claude Code / Hermes | 223 / 150 | 1.49× | 3 / 3 | 33% / 0% |
| GPT-5.5 | Codex / Hermes | 59.7 / 40.7 | 1.47× | 5 / 5 | 20% / 0% |

Read each pair in the order shown. Both GPT-5.2 configurations completed every run, yet neither passed the strict check. That check covers the output structure, supplied facts, evidence references and a human-review flag. Human acceptance, usefulness and total spending across attempts remain unknown.

**Result** · Zero of the four pairs had a strict pass on both sides. This is a reanalysis of one task with five attempts per configuration. It cannot establish a general ranking.

## Reproduce the comparison

Download this repository and run the following command from its root with Python 3.10 or newer. It reads the bundled aggregates offline.

```sh
python compare.py
```

The last line should read `Pairs with a strict pass on each side: 0/4`. The script groups rows by model, divides the higher displayed credit value by the lower one and checks for a positive strict pass rate on both sides. A missing grounding rate is stored as `null`. An observed zero stays zero.

## Apply the test to a new pilot

Hold the model revision, task, files, schema and acceptance criteria fixed. Record failures and retries along with successes. For each configuration, divide the cost of all attempts, migration and review by the number of accepted outputs. Leave that unit cost undefined when nothing qualifies. Report latency alongside quality and cost.

The [Fieldwork Kits claim checker](https://github.com/TaylorAmarelTech/fieldwork-kits/tree/main/skills/challenge-a-claim) includes a separate example of a denominator mismatch involving customers and accounts.

## Sources and attribution

HarnessRouter published the Care Prep aggregates on August 10, 2026 under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This analysis transcribes the aggregate values, joins rows by model and harness, derives completion counts, calculates ratios and preserves the source’s missing rate. The original screenshots and raw runs belong to their respective owners. [Benchmark and methodology](https://harnessrouter.ai/benchmarks) · [Cost table](https://harnessrouter.ai/benchmarks/care-prep/care-prep-benchmark-results.png) · [Grounding table](https://harnessrouter.ai/benchmarks/quality/grounding-evaluation.png)

The [source register](sources.json) records public URLs, observation times and SHA-256 digests from the December 20, 2026 UTC review. Live pages can change. No products were installed or run for this review.
