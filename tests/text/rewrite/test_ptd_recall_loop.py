from __future__ import annotations

from text.rewrite.config import RewriteConfig
from text.rewrite.ptd_recall_loop import (
    _ptd_reduction,
    _scored_recall,
    rewrite_to_maximize_ptd_recall_density,
)


def test_ptd_reduction_is_zero_when_depth_does_not_improve():
    assert _ptd_reduction(current_ptd=5.0, source_ptd=5.0) == 0.0
    assert _ptd_reduction(current_ptd=6.0, source_ptd=5.0) == 0.0


def test_ptd_reduction_scales_with_improvement_and_clamps_to_one():
    assert _ptd_reduction(current_ptd=2.5, source_ptd=5.0) == 0.5
    assert _ptd_reduction(current_ptd=0.0, source_ptd=5.0) == 1.0


def test_ptd_reduction_handles_degenerate_source():
    assert _ptd_reduction(current_ptd=1.0, source_ptd=0.0) == 0.0
    assert _ptd_reduction(current_ptd=float("nan"), source_ptd=5.0) == 0.0


def test_scored_recall_combines_via_min_not_average():
    """Perfect entity/relation recall but zero ptd_reduction must score 0,
    not a partial credit average -- this is what stops the rewrite from
    buying a higher score by ignoring flattening while naming everything."""
    text = "Customer places Order. The order has a total."
    combined, entity_recall, relation_recall, missing, issues = _scored_recall(
        text, entity_names=["customer", "order"], relation_pairs=[("customer", "order")],
        ptd_reduction=0.0,
    )
    assert entity_recall == 1.0
    assert relation_recall == 1.0
    assert combined == 0.0
    assert missing == []
    assert issues == []


def test_scored_recall_bottleneck_is_whichever_signal_is_weakest():
    text = "Customer places Order."
    combined, entity_recall, relation_recall, missing, issues = _scored_recall(
        text, entity_names=["customer", "order", "invoice"], relation_pairs=[("customer", "order")],
        ptd_reduction=0.8,
    )
    assert missing == ["invoice"]
    assert entity_recall < 1.0
    assert relation_recall == 1.0
    assert combined == entity_recall  # the weakest of {entity_recall, 1.0, 0.8}


def _metrics_fn_from(depths):
    """Builds a metrics_fn that always reports 100 tokens and pops depths
    from ``depths`` in order (source measurement first, then per iteration)."""
    values = iter(depths)

    def metrics_fn(text: str):
        return 100, next(values)

    return metrics_fn


def test_rewrite_to_maximize_ptd_recall_density_keeps_best_seen(monkeypatch):
    """Non-monotonic candidate sequence (worse, better, worse) -- the loop
    must keep the best-density candidate, not the last one. Every candidate
    names "customer" so entity/relation recall stay at 1.0 and density is
    driven purely by ptd_reduction (the signal under test)."""
    texts = iter(["customer WORSE", "customer BETTER", "customer WORSE AGAIN"])
    monkeypatch.setattr(
        "text.rewrite.ptd_recall_loop.rewrite_once",
        lambda client, cfg, system, user: next(texts),
    )
    # source depth = 10.0; candidates: 9.0 (small reduction), 2.0 (big reduction), 8.0 (small reduction)
    metrics_fn = _metrics_fn_from([10.0, 9.0, 2.0, 8.0])

    cfg = RewriteConfig(max_iterations=3)
    result = rewrite_to_maximize_ptd_recall_density(
        client=None, cfg=cfg, original="customer ORIGINAL",
        entity_names=["customer"], relation_pairs=[],
        metrics_fn=metrics_fn, system_prompt="SYSTEM",
        user_prompt_fn=lambda o, c, f: "USER",
        feedback_fn=lambda *a: "FEEDBACK",
    )

    assert result.text == "customer BETTER"
    assert result.best_ptd == 2.0
    assert result.improved is True
    assert result.iterations == 3


def test_rewrite_to_maximize_ptd_recall_density_never_improves_reports_source(monkeypatch):
    """Entity/relation recall are perfect throughout, but parse_tree_depth
    never improves -- the min-gated density must stay at 0 and the loop must
    not accept the candidate as an improvement."""
    monkeypatch.setattr(
        "text.rewrite.ptd_recall_loop.rewrite_once",
        lambda client, cfg, system, user: "customer NO BETTER",
    )
    metrics_fn = _metrics_fn_from([10.0, 10.0])

    cfg = RewriteConfig(max_iterations=1)
    result = rewrite_to_maximize_ptd_recall_density(
        client=None, cfg=cfg, original="customer ORIGINAL",
        entity_names=["customer"], relation_pairs=[],
        metrics_fn=metrics_fn, system_prompt="SYSTEM",
        user_prompt_fn=lambda o, c, f: "USER",
        feedback_fn=lambda *a: "FEEDBACK",
    )

    assert result.improved is False
    assert result.text == "customer ORIGINAL"
    assert result.source_ptd == 10.0
