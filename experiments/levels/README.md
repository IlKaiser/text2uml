# Complexity-Levels Experiment (`experiments/levels/`)

> Back to the [main README](../../README.md). All commands below are run from the repository root.

A separate experiment that asks: **does the linguistic complexity of the input
description drive F1?** Each case's spec is rewritten into a range of
complexity variants, generated and scored independently, then compared. The
original `description.md` is L3 (the real spec); everything else is a
rewrite produced by the feedback-loop pipeline in
[`text/rewrite/`](../../text/rewrite/run.py) (see its module docstrings for the
full rationale behind each level) or, for L3-adjacent derived variants,
by `experiments/levels/`. `LevelSpec` in
[`experiments/levels/config.py`](config.py) is the
authoritative, ranked list; the rank column below controls plot x-axis order,
not semantic "more/less complex than L3" ordering above L3.

| Rank | Level | File | What it is |
|---|---|---|---|
| -6 | L-6 | `description_level_minus_six.md` | Recall-density (entity names + relationship pairs + cardinality) combined via `min(...)` instead of averaging, so compression can't cheaply trade away whichever signal is weakest. No gold access. |
| -5 | L-5 | `description_level_minus_five.md` | Same three recall-density signals as L-6, but averaged — kept as the ablation showing why `min(...)` was needed. No gold access. |
| -4 | L-4 | `description_level_minus_four.md` | Recall-density extended to credit relationship pairs (both endpoint class names on the same line), not just entity names. No gold access. |
| -3 | L-3 | `description_level_minus_three.md` | Recall-density against entity names extracted via one LLM call over the source description. No gold access. |
| -2 | L-2 | `description_level_minus_two.md` | Recall-density against entity names extracted via noun-chunk frequency counting (no LLM extraction). No gold access. |
| -1 | L-1 | `description_level_minus_one.md` | Recall-density maximized directly against the gold PlantUML's entity/attribute names — leaky, an upper-bound/ceiling variant rather than a deployable method. |
| -0.5 | L-naive | `description_level_naive.md` | Generic, objective-free single-shot LLM rewrite ("make this clearer and more concise") — no recall-density, shape, or PTD target. Isolates how much gain comes from the recall-density objective specifically vs. any competent LLM rewrite. |
| -0.25 | L0-mech | `description_level_mech.md` | Purely mechanical, non-LLM L0-style rewrite (spaCy noun-chunk frequency + dependency-pattern heuristics, zero LLM calls). Isolates whether L0's gain requires LLM semantic disambiguation or comes from the segmented-list structure alone. |
| 0 | L0 (minimal) | `description_level_zero.md` | Simplest rewrite: compact structural "Classes:"/"Relationships:" notes genre, Claude-authored, via the shape-matching feedback loop. |
| 0.5 – 0.9 | L0-alt ×6 | `description_level_zero_<rewriter>.md` | Same L0 shape target, each rewritten by a different model (gemma4:e4b-mlx, gpt-4o-mini, qwen3.6-27b, glm-5.2, gpt-5.5 via OpenRouter, gpt-5.5 direct OpenAI) — isolates rewriter-specific effects from the shape target itself. |
| 1 | L1 (simple) | `description_level_one.md` | Simplest narrative-prose genre, shape-matching feedback loop. |
| 2 | L2 (mid) | `description_level_two.md` | Mid-complexity narrative-prose genre. |
| 3 | L3 (real) | `description.md` | The original, unmodified specification. |
| 4 | L4 (flat) | `description_level_four.md` | Direct `parse_tree_depth` minimization vs. L3 (not a shape genre) — PTD is the strongest single per-case F1 predictor at L3 in this corpus. |
| 6 | L6 | `description_level_six.md` | L4's flattening combined with min-gated recall-density (entities + relations + PTD reduction) so neither can be traded for the other. Output is ordinary prose, not compact notes. No gold access. |

Levels below zero (`minus_one` … `minus_six`) progressively test whether
recall-density objectives can close the gap to L0 without — or with only
partial — access to the gold PlantUML; level `six` applies the same
min-gated recall-density architecture on top of L4's flattening. Generate any
of them via:

```sh
python -m text.rewrite.run --levels minus_six six
```

Result files are level-tagged and written to `text_output/<case>/result_<technique>_<level>_<model>.txt`,
separate from the `src/run.py` outputs alongside each dataset.

## Running it

Corpus-wide, via [`run.py`](run.py):

```sh
# End-to-end for one model (generate + evaluate + plot):
python -m experiments.levels.run --provider anthropic --model claude-sonnet-4-6

# Re-evaluate + re-plot from already-generated results:
python -m experiments.levels.run --stage evaluate plot --model claude-sonnet-4-6

# Score description complexity (z_index) and correlate it with F1:
python -m experiments.levels.run --stage complexity correlate
```

`--stage` accepts any combination of `generate`, `evaluate`, `plot`,
`complexity`, `correlate`; `--technique` selects any `src/config.yaml`
prompting technique (default `few_shot`); `--datasets`/`--levels` narrow the
run for smoke-testing.

Per-case, via [`case_pipeline.py`](case_pipeline.py) — reruns
one case through complexity/generate/evaluate/plots/correlate and merges just
that case's rows into the shared CSVs, without recomputing the whole corpus:

```sh
python -m experiments.levels.case_pipeline --case Menso --provider anthropic --model claude-sonnet-4-6
```

## Other modules

- [`snr.py`](snr.py) — L3 signal-to-noise ratio: how much of
  each case's real description maps to something in the gold diagram
  ("signal") versus narrative elaboration that never surfaces in it ("noise").
- [`html_report.py`](html_report.py) — renders a standalone,
  interactive L0-vs-L3 F1 comparison (`python -m experiments.levels.html_report`).
- [`report_l0_alt_gemma.py`](report_l0_alt_gemma.py) —
  standalone report comparing gemma4:e4b-mlx's L0-alt rewrite against the
  original L0 and L3, with qualitative UML samples (including invalid
  PlantUML from the local model). Template in `report_assets/`; run
  `python -m experiments.levels.report_l0_alt_gemma [--out PATH]`.

Outputs (CSVs + `svg`/`png` figures, organized into `case_metrics/`,
`levels_bars/`, and `corpus[_<model>]/` subfolders) are written to
`experiments/levels/output/`. Complexity scoring reuses the metrics package
documented in [`text/README.md`](../../text/README.md).
