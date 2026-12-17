# Text2UML

[![GitHub stars](https://img.shields.io/github/stars/IlKaiser/text2uml?style=flat-square)](https://github.com/IlKaiser/text2uml/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/IlKaiser/text2uml?style=flat-square)](https://github.com/IlKaiser/text2uml/network/members)
[![GitHub issues](https://img.shields.io/github/issues/IlKaiser/text2uml?style=flat-square)](https://github.com/IlKaiser/text2uml/issues)
[![GitHub last commit](https://img.shields.io/github/last-commit/IlKaiser/text2uml?style=flat-square)](https://github.com/IlKaiser/text2uml/commits/main)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.19599470.svg)](https://zenodo.org/records/19599470)

Code for the experiments of the paper **Assessing the Suitability of Large Language Models in Generating UML Class Diagrams as Conceptual Models**

> Calamo, M., Mecella, M., & Snoeck, M. (2025). Assessing the suitability of large language models in generating UML class diagrams as conceptual models. In *International Conference on Business Process Modeling, Development and Support* (pp. 211–226). Springer.

Experimental results are publicly available on **[Zenodo](https://zenodo.org/records/19599470)**.

![Architecture of the experiments](./images/text2uml_arch.png)


# Repo Structure

```
text2uml/
├── dataset/            # 45 domain scenarios (description.md + reference UML per case,
│                       #   plus description_level_*.md complexity variants)
├── notebook/           # Jupyter notebooks for each prompting technique and evaluation
├── src/
│   ├── run.py          # Unified runner: generates PlantUML outputs for all configured models
│   ├── eval.py         # Evaluation script: computes F1 scores and generates plots
│   ├── config.yaml     # Runner configuration (techniques, providers, models)
│   └── eval_config.yaml# Evaluator configuration (metrics, plots, ignore list)
├── text/               # Linguistic-complexity metrics on description.md (see text/README.md)
│   └── rewrite/        # Feedback-loop pipeline generating the levels' description variants (see below)
├── experiments/levels/  # Complexity-levels vs. F1 experiment (see below)
├── text_output/        # Level-tagged generation results (result_<technique>_<level>_<model>.txt)
├── results/            # Aggregated evaluation CSVs
├── tests/              # pytest suite (levels report, rewrite loops)
├── run_logs/           # Execution logs produced by run.py
├── grammar.ebnf        # EBNF grammar used by eval.py to parse PlantUML
├── images/             # Architecture diagram and generated charts
└── environment.yml     # Conda environment definition
```

Two additional local-only, gitignored folders may exist on disk but are not part of the versioned repo: `archive/` (superseded data/results backups) and `paper/` (paper-writing drafts and submission materials).

For more info on the dataset and the evaluation see the online appendix at [OSF](https://osf.io/rbe7d/files/osfstorage). Aggregated experimental results are also available on [Zenodo](https://zenodo.org/records/19599470).


# Setup

## 1. Setup Python Virtual Environment

Make sure you have [Conda](https://anaconda.org/anaconda/conda) installed, then run:

```sh
conda env create -f environment.yml -p text2uml
conda activate text2uml
```

## 2. Setup .env

Create a `.env` file in the repo root with the API keys for the providers you want to use:

```sh
OPENAI_API_KEY=YOUR_OPENAI_KEY
ANTHROPIC_API_KEY=YOUR_ANTHROPIC_KEY
DEEPSEEK_API_KEY=YOUR_DEEPSEEK_KEY
GOOGLE_API_KEY=YOUR_GOOGLE_AI_KEY
MISTRAL_API_KEY=YOUR_MISTRALAI_KEY
HF_TOKEN=YOUR_HF_TOKEN
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=YOUR_LANGSMITH_KEY
```

None of these variables are mandatory — only add the keys for the providers you intend to use. LangSmith tracing is enabled by default when `LANGCHAIN_TRACING_V2=true`; set it to `false` to disable.


# Running the Experiments

## Option A: Unified Runner (recommended)

Edit `src/config.yaml` to enable the providers, models, and prompting techniques you want, then:

```sh
python src/run.py
```

Optional flags:
| Flag | Description |
|---|---|
| `--config PATH` | Use a custom config file instead of the default `config.yaml` |
| `--log-file PATH` | Write logs to a specific file (default: `src/run.log`) |
| `--force` | Recompute and overwrite existing result files |
| `--skip-blank` | Skip existing zero-byte result files instead of retrying them |

### Supported Prompting Techniques

| Key in config | Description |
|---|---|
| `zero_shot` | Direct generation from specification text |
| `one_shot` | One in-context example |
| `few_shot` | Two in-context examples |
| `cot` | Chain-of-Thought (step-by-step class/relation/attribute extraction) |
| `cot_domain` | CoT with an additional noun-extraction step inspired by domain modelling |

### Supported Providers

| Provider key | Description |
|---|---|
| `openai` | OpenAI API (GPT-4o, o-series, GPT-4.1, …) |
| `anthropic` | Anthropic API (Claude 3/4 family) |
| `deepseek` | DeepSeek API |
| `gemini` | Google Gemini API |
| `mistral` | Mistral AI API |
| `huggingface` | HuggingFace Inference Endpoints |
| `huggingface_local` | Local HuggingFace pipeline (downloads and runs on device) |
| `ollama` | Local Ollama server |
| `mlx` | Apple Silicon MLX inference |

Result files are written next to each scenario's `description.md` as `result_{prefix}{model}.txt`.

## Option B: Jupyter Notebooks

For manual or exploratory runs, individual notebooks are available in the `notebook/` folder:

```sh
jupyter notebook
```

Available notebooks: `Zero-Shot.ipynb`, `One-Shot.ipynb`, `Few-Shot.ipynb`, `CoT.ipynb`, `CoT-DomainModelGeneration.ipynb`, `ToT.ipynb`, `Eval.ipynb`, `Dataset.ipynb`, and others.

> **Note:** running models locally requires adequate hardware. Native Apple Silicon (MLX) support is included. To enable CUDA, add your models in the HuggingFace section of `config.yaml`.


# Evaluation

After generating results, run the evaluator to compute F1 scores and produce charts:

```sh
python src/eval.py
```

Optional flags:
| Flag | Description |
|---|---|
| `--config PATH` | Use a custom eval config file instead of `eval_config.yaml` |

Output is written to `dataset/crash_evaluation_results_llm.csv` (configurable) and charts are saved to `graph/`. Aggregated results are also available in `results/`.

Each generated diagram is scored against the gold PlantUML on five metric
families: **F1 Class**, **F1 Association**, **Cardinality Score**
(`score_rel / max_score`), **F1 Attributes**, and **F1 Inheritance**
(`f1_inh`, parent→child pairs from `<|--` / `--|>` edges). Per-model figures
weight each case by its gold-element count (`n_classes`, `n_rel`, `n_attrs`,
`n_inh`, `max_score`), and the aggregated F1 is the mean of all five. Charts
include the per-metric bars (`data_class.svg`, `data_rel.svg`,
`data_attr.svg`, `data_inh.svg`, `data_score_relative.svg`), the per-case
bubble chart, and the best-overall vs best-open-source bubble chart
(`bubble_chart_best_models.svg`); bubble charts use the Okabe-Ito
colorblind-safe palette.

`notebook/Eval.ipynb` mirrors these plots (including `plot_data_inh` and the
inheritance series in the per-case bubble chart) for interactive use.


# Complexity-Levels Experiment (`experiments/levels/`)

A separate experiment that asks: **does the linguistic complexity of the input
description drive F1?** Each case's spec is rewritten into a range of
complexity variants, generated and scored independently, then compared. The
original `description.md` is L3 (the real spec); everything else is a
rewrite produced by the feedback-loop pipeline in
[`text/rewrite/`](text/rewrite/run.py) (see its module docstrings for the
full rationale behind each level) or, for L3-adjacent derived variants,
by `experiments/levels/`. `LevelSpec` in
[`experiments/levels/config.py`](experiments/levels/config.py) is the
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

Corpus-wide, via [`run.py`](experiments/levels/run.py):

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

Per-case, via [`case_pipeline.py`](experiments/levels/case_pipeline.py) — reruns
one case through complexity/generate/evaluate/plots/correlate and merges just
that case's rows into the shared CSVs, without recomputing the whole corpus:

```sh
python -m experiments.levels.case_pipeline --case Menso --provider anthropic --model claude-sonnet-4-6
```

## Other modules

- [`snr.py`](experiments/levels/snr.py) — L3 signal-to-noise ratio: how much of
  each case's real description maps to something in the gold diagram
  ("signal") versus narrative elaboration that never surfaces in it ("noise").
- [`html_report.py`](experiments/levels/html_report.py) — renders a standalone,
  interactive L0-vs-L3 F1 comparison (`python -m experiments.levels.html_report`).
- [`report_l0_alt_gemma.py`](experiments/levels/report_l0_alt_gemma.py) —
  standalone report comparing gemma4:e4b-mlx's L0-alt rewrite against the
  original L0 and L3, with qualitative UML samples (including invalid
  PlantUML from the local model). Template in `report_assets/`; run
  `python -m experiments.levels.report_l0_alt_gemma [--out PATH]`.

Outputs (CSVs + `svg`/`png` figures, organized into `case_metrics/`,
`levels_bars/`, and `corpus[_<model>]/` subfolders) are written to
`experiments/levels/output/`. Complexity scoring reuses the metrics package
documented in [`text/README.md`](text/README.md).


# Tests

Unit tests live under `tests/` (levels HTML report, rewrite-pipeline loops):

```sh
python -m pytest tests/
```
