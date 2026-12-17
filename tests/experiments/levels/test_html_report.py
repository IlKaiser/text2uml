from __future__ import annotations

import pandas as pd

from experiments.levels.html_report import RunSpec, _build_findings, build_data, render_html


def _write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(path, index=False)


def test_build_data_computes_mean_f1_at_l0_and_l3(tmp_path):
    csv_path = tmp_path / "levels_f1.csv"
    _write_csv(csv_path, [
        {"sub_folder_name": "A", "level": "zero", "model": "m", "f1_global": 0.4,
         "f1_class": 0.5, "f1_association": 0.3, "f1_attribute": 0.2, "f1_cardinality": 0.4},
        {"sub_folder_name": "B", "level": "zero", "model": "m", "f1_global": 0.6,
         "f1_class": 0.7, "f1_association": 0.5, "f1_attribute": 0.4, "f1_cardinality": 0.6},
        {"sub_folder_name": "A", "level": "three", "model": "m", "f1_global": 0.2,
         "f1_class": 0.3, "f1_association": 0.1, "f1_attribute": 0.1, "f1_cardinality": 0.2},
        {"sub_folder_name": "B", "level": "three", "model": "m", "f1_global": 0.2,
         "f1_class": 0.3, "f1_association": 0.1, "f1_attribute": 0.1, "f1_cardinality": 0.2},
    ])

    data = build_data([RunSpec("test run", csv_path, "m", "zero_shot")])

    assert len(data) == 1
    assert data[0]["run"] == "test run"
    assert data[0]["l0"] == 0.5
    assert data[0]["l3"] == 0.2


def test_build_data_ignores_other_models_in_the_same_csv(tmp_path):
    csv_path = tmp_path / "levels_f1.csv"
    _write_csv(csv_path, [
        {"sub_folder_name": "A", "level": "zero", "model": "m1", "f1_global": 0.9,
         "f1_class": 0.9, "f1_association": 0.9, "f1_attribute": 0.9, "f1_cardinality": 0.9},
        {"sub_folder_name": "A", "level": "three", "model": "m1", "f1_global": 0.9,
         "f1_class": 0.9, "f1_association": 0.9, "f1_attribute": 0.9, "f1_cardinality": 0.9},
        {"sub_folder_name": "A", "level": "zero", "model": "m2", "f1_global": 0.1,
         "f1_class": 0.1, "f1_association": 0.1, "f1_attribute": 0.1, "f1_cardinality": 0.1},
        {"sub_folder_name": "A", "level": "three", "model": "m2", "f1_global": 0.1,
         "f1_class": 0.1, "f1_association": 0.1, "f1_attribute": 0.1, "f1_cardinality": 0.1},
    ])

    data = build_data([RunSpec("m2 only", csv_path, "m2", "zero_shot")])

    assert data[0]["l0"] == 0.1
    assert data[0]["l3"] == 0.1


def test_build_findings_names_the_smallest_and_largest_drop():
    data = [
        {"run": "steady", "l0": 0.5, "l3": 0.499},
        {"run": "big drop", "l0": 0.5, "l3": 0.3},
    ]
    text = _build_findings(data)
    assert "steady" in text
    assert "big drop" in text


def test_render_html_leaves_no_unfilled_markers(tmp_path):
    csv_path = tmp_path / "levels_f1.csv"
    _write_csv(csv_path, [
        {"sub_folder_name": "A", "level": "zero", "model": "m", "f1_global": 0.5,
         "f1_class": 0.5, "f1_association": 0.5, "f1_attribute": 0.5, "f1_cardinality": 0.5},
        {"sub_folder_name": "A", "level": "three", "model": "m", "f1_global": 0.4,
         "f1_class": 0.4, "f1_association": 0.4, "f1_attribute": 0.4, "f1_cardinality": 0.4},
    ])
    runs = [RunSpec("test run", csv_path, "m", "zero_shot")]
    data = build_data(runs)

    html = render_html(data, runs)

    assert "__" not in html  # no leftover template markers (all start/end with double underscore)
    assert "test run" in html
    assert "<case>" not in html  # placeholders must be HTML-escaped, not raw angle brackets
    assert "&lt;case&gt;" in html
