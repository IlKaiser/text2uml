"""Standalone report: gemma4:e4b-mlx's L0-alt rewrite vs. the original L0 vs. L3.

Separate from ``html_report.py`` by design -- this module and its template
(``report_assets/l0_alt_gemma_template.html``) are new files that never touch
the existing L0-vs-L3 report, its generator, or its template.

Reads whichever ``levels_f1.csv`` / ``levels_generation_time.csv`` files
``experiments.levels.run``'s generate/evaluate stages have written for the
"zeroalt" level (the L0 description rewritten by gemma4:e4b-mlx instead of
Claude), compares it against the original L0 and L3 levels, and renders a
qualitative look at a handful of generated UML samples -- including cases
where the local model produced syntactically invalid PlantUML.

Usage:
    python -m experiments.levels.report_l0_alt_gemma
    python -m experiments.levels.report_l0_alt_gemma --out path/to/report.html
"""

from __future__ import annotations

import argparse
import html
import logging
import sys
from pathlib import Path
from typing import List, NamedTuple, Optional

import pandas as pd

from .config import DEFAULT_LEVELS_CONFIG, LevelsConfig

logger = logging.getLogger("experiments.levels.report_l0_alt_gemma")

_TEMPLATE_PATH = Path(__file__).parent / "report_assets" / "l0_alt_gemma_template.html"
_MODEL = "gemma4:e4b-mlx"
_LEVELS_SHOWN = ("zero", "zeroalt", "three")
_LEVEL_LABEL = {"zero": "L0", "zeroalt": "L0-alt", "three": "L3"}

# Datasets where text.rewrite.run (--provider ollama --model gemma4:e4b-mlx
# --levels zero --output-suffix _gemma4e4bmlx) never produced a candidate that
# improved on the source after 5 iterations -- logged during the backfill run,
# not recomputed here since re-deriving it would mean re-running the rewrite.
_REWRITE_FAILURES: tuple[str, ...] = (
    "BuildingManagement", "BusTransportationManagementSystem", "CelO",
    "DestroyBlockGame", "FilmSet", "FitnessCompanyConan", "GasStation_KUL",
    "HelpingHands", "HomeForTheElderly", "LabTracker",
    "PizzaDeliveryWithEntertainment", "SellingGoods", "Sober", "eHome2020",
)


class CaseSample(NamedTuple):
    case: str
    technique: str  # "zero_shot" | "few_shot"
    note: str


# Hand-picked to illustrate the range of outcomes: a high-fidelity transcription
# and four syntactically-invalid generations (see _CASE_NOTES below for why).
_SAMPLES: tuple[CaseSample, ...] = (
    CaseSample("GasStation_TUW", "zero_shot", "highest F1 (0.81) -- the L0-alt rewrite is already near-1:1 structural notation, so generation is close to transcription"),
    CaseSample("HotelBookingManagementSystem", "zero_shot", "F1=0 -- parser rejects \"finalized/preliminary\" as an attribute type (the \"/\" isn't a valid PlantUML token)"),
    CaseSample("StudentAppointment", "zero_shot", "F1=0 -- \"class Teaching Assistant{}\" has a space in the identifier, which the grammar can't parse"),
    CaseSample("TileOGame", "zero_shot", "F1=0 -- \"String sides[4]\" uses inline array-size brackets, invalid PlantUML attribute syntax"),
    CaseSample("Louvre", "few_shot", 'F1=0 -- Employee "--" "--" Employee is a hallucinated self-association with literal quoted dashes as cardinalities'),
)


def _technique_paths(cfg: LevelsConfig, technique: str) -> tuple[Path, Path]:
    """(f1_csv, time_csv) for one technique, mirroring run.py's per-technique output_dir."""
    if technique == cfg.technique:
        return cfg.f1_csv, cfg.time_csv
    out_dir = cfg.output_dir / technique
    return out_dir / cfg.f1_csv_name, out_dir / cfg.time_csv_name


def _stats_rows(cfg: LevelsConfig) -> tuple[List[dict], List[str]]:
    rows = []
    scored_csvs = []
    for technique in ("zero_shot", "few_shot"):
        f1_csv, time_csv = _technique_paths(cfg, technique)
        if not f1_csv.is_file():
            logger.warning("No F1 CSV at %s; skipping %s", f1_csv, technique)
            continue
        scored_csvs.append(str(f1_csv.relative_to(cfg.repo_root)))
        df = pd.read_csv(f1_csv)
        sub = df[(df["model"] == _MODEL) & (df["level"].isin(_LEVELS_SHOWN))]
        means = sub.groupby("level")["f1_global"].agg(["mean", "count"])

        tdf = pd.read_csv(time_csv) if time_csv.is_file() else pd.DataFrame(columns=["level", "seconds", "model", "technique"])
        tsub = tdf[(tdf.get("model") == _MODEL) & (tdf.get("technique") == technique)] if not tdf.empty else tdf
        tmeans = tsub.groupby("level")["seconds"].mean() if not tsub.empty else pd.Series(dtype=float)

        for level in _LEVELS_SHOWN:
            if level not in means.index:
                continue
            rows.append({
                "technique": technique,
                "level": level,
                "n": int(means.loc[level, "count"]),
                "f1_global": float(means.loc[level, "mean"]),
                "avg_seconds": float(tmeans[level]) if level in tmeans.index else None,
            })
    return rows, scored_csvs


def _build_findings(rows: List[dict]) -> str:
    by_key = {(r["technique"], r["level"]): r for r in rows}
    parts = []
    for technique in ("zero_shot", "few_shot"):
        l0 = by_key.get((technique, "zero"))
        l0alt = by_key.get((technique, "zeroalt"))
        l3 = by_key.get((technique, "three"))
        if not (l0 and l0alt and l3):
            continue
        label = "Zero-shot" if technique == "zero_shot" else "Few-shot"
        gap = l0["f1_global"] - l0alt["f1_global"]
        vs_l3 = "above" if l0alt["f1_global"] >= l3["f1_global"] else "below"
        parts.append(
            f"<strong>{label}:</strong> the gemma-rewritten L0-alt scores "
            f"{l0alt['f1_global']:.3f} (n={l0alt['n']}), {gap:.3f} lower than the "
            f"Claude-authored L0 ({l0['f1_global']:.3f}) and just {vs_l3} L3 "
            f"({l3['f1_global']:.3f}) -- but generates in ~{l0alt['avg_seconds']:.0f}s/case, "
            f"roughly half the time of L0/L3 (~{l0['avg_seconds']:.0f}-{l3['avg_seconds']:.0f}s), "
            f"since the rewrite is much shorter."
        )
    return " ".join(parts)


def _read_or_missing(path: Path) -> str:
    if not path.is_file():
        return f"[missing: {path.name}]"
    return path.read_text(encoding="utf-8").strip()


def _case_card_html(sample: CaseSample, cfg: LevelsConfig) -> str:
    f1_csv, _ = _technique_paths(cfg, sample.technique)
    f1 = None
    if f1_csv.is_file():
        df = pd.read_csv(f1_csv)
        match = df[(df["model"] == _MODEL) & (df["level"] == "zeroalt") & (df["sub_folder_name"] == sample.case)]
        if not match.empty:
            f1 = float(match.iloc[0]["f1_global"])

    prefix = "zeroshot" if sample.technique == "zero_shot" else "few"
    desc_path = cfg.dataset_dir / sample.case / "description_level_zero_gemma4e4bmlx.md"
    result_path = cfg.text_output_dir / sample.case / f"result_{prefix}_zeroalt_gemma4_e4b-mlx.txt"

    f1_class = "good" if (f1 or 0) >= 0.5 else "bad"
    f1_label = f"F1={f1:.3f}" if f1 is not None else "F1=n/a"

    return f"""
  <div class="case-card">
    <p class="case-title">{html.escape(sample.case)} <span class="case-f1 {f1_class}">{f1_label}</span>
      <span style="color:var(--text-muted); font-weight:400; font-size:0.75rem;">({sample.technique.replace('_', '-')})</span></p>
    <p class="case-note">{html.escape(sample.note)}</p>
    <div class="case-cols">
      <div><h4>L0-alt rewrite (gemma4:e4b-mlx)</h4><pre>{html.escape(_read_or_missing(desc_path))}</pre></div>
      <div><h4>Generated UML</h4><pre>{html.escape(_read_or_missing(result_path))}</pre></div>
    </div>
  </div>"""


def render_html(cfg: LevelsConfig = DEFAULT_LEVELS_CONFIG) -> str:
    template = _TEMPLATE_PATH.read_text(encoding="utf-8")
    markers = ("__SUBTITLE__", "__COVERAGE_TEXT__", "__FAILED_LIST__", "__STATS_ROWS__", "__FINDINGS__", "__CASE_CARDS__", "__SCORED_CSVS__")
    missing = [m for m in markers if m not in template]
    if missing:
        raise ValueError(f"Template {_TEMPLATE_PATH} is missing marker(s): {missing}")

    total_datasets = sum(1 for p in cfg.dataset_dir.iterdir() if p.is_dir())
    n_have = total_datasets - len(_REWRITE_FAILURES)

    rows, scored_csvs = _stats_rows(cfg)

    def _row_html(r: dict) -> str:
        technique_label = "Zero-shot" if r["technique"] == "zero_shot" else "Few-shot"
        time_label = f"{r['avg_seconds']:.1f}s" if r["avg_seconds"] is not None else "&mdash;"
        return (
            f"<tr><td>{technique_label}</td><td>{_LEVEL_LABEL[r['level']]}</td>"
            f"<td>{r['n']}</td><td>{r['f1_global']:.4f}</td><td>{time_label}</td></tr>"
        )

    stats_rows_html = "\n".join(_row_html(r) for r in rows)

    html_out = template
    html_out = html_out.replace(
        "__SUBTITLE__",
        f"gemma4:e4b-mlx as both the L0 rewriter and the UML generator, compared against the "
        f"Claude-authored L0 and the real spec (L3) -- {total_datasets} cases in the corpus.",
    )
    html_out = html_out.replace(
        "__COVERAGE_TEXT__",
        f"<strong>{n_have} of {total_datasets}</strong> datasets ({n_have / total_datasets:.0%}) got a usable "
        f"L0-alt rewrite. The rest failed after 5 shape-matching iterations each -- "
        f"gemma4:e4b-mlx never produced a candidate that improved on the source description.",
    )
    html_out = html_out.replace("__FAILED_LIST__", ", ".join(_REWRITE_FAILURES))
    html_out = html_out.replace("__STATS_ROWS__", stats_rows_html)
    html_out = html_out.replace("__FINDINGS__", _build_findings(rows))
    html_out = html_out.replace("__CASE_CARDS__", "\n".join(_case_card_html(s, cfg) for s in _SAMPLES))
    html_out = html_out.replace("__SCORED_CSVS__", "\n".join(scored_csvs))
    return html_out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument(
        "--out", type=Path, default=DEFAULT_LEVELS_CONFIG.output_dir / "reports" / "l0_alt_gemma_rewrite.html",
        help="Output HTML path (default: experiments/levels/output/reports/l0_alt_gemma_rewrite.html).",
    )
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(name)s | %(message)s")

    html_out = render_html()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(html_out, encoding="utf-8")
    logger.info("Wrote %s", args.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
