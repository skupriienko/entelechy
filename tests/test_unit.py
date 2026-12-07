"""Unit tests for Entelechy, Imago, Arete, and Hero's Compass."""
from __future__ import annotations

import pytest

from entelechy_imago_arete_compass import (
    BehaviorEvent,
    DecisionOption,
    MicroChoice,
    MilestoneNode,
    Principle,
    VirtueAxis,
    audit_imago_drift,
    evaluate_arete_ledger,
    plan_heros_compass,
    score_decisions,
)


def test_entelechy_veto_and_ranking() -> None:
    principles = (
        Principle(name="security", weight=2.0, veto_threshold=60.0),
        Principle(name="speed", weight=1.0),
    )
    options = (
        DecisionOption(name="fast-unsafe", principle_scores={"security": 40.0, "speed": 95.0}),
        DecisionOption(name="balanced", principle_scores={"security": 85.0, "speed": 70.0}),
    )
    res = score_decisions(principles, options)
    assert res["recommended_option"] == "balanced"
    assert res["ranked_options"][0]["name"] == "balanced"
    assert res["ranked_options"][1]["vetoed"] is True
    assert res["ranked_options"][1]["vetoed_by"] == ["security"]


def test_imago_hypocrisy_and_shadow_sinks() -> None:
    declared = {"testing": 0.40, "architecture": 0.40, "meetings": 0.20}
    events = (
        BehaviorEvent(category="meetings", weight=8.0),
        BehaviorEvent(category="architecture", weight=2.0),
    )
    res = audit_imago_drift(declared, events)
    assert "testing" in res["hypocrisy_gaps"]
    assert "meetings" in res["shadow_sinks"]
    assert res["drift_index"] > 50.0


def test_arete_golden_mean_classification() -> None:
    axes = (VirtueAxis(name="courage", target_low=0.35, target_high=0.65),)
    choices = (
        MicroChoice(virtue="courage", intensity=0.50, note="measured response"),
        MicroChoice(virtue="courage", intensity=0.10, note="avoidance"),
        MicroChoice(virtue="courage", intensity=0.95, note="reckless"),
    )
    res = evaluate_arete_ledger(axes, choices)
    assert res["entries"][0]["zone"] == "GOLDEN_MEAN"
    assert res["entries"][1]["zone"] == "DEFICIENCY"
    assert res["entries"][2]["zone"] == "EXCESS"
    assert res["total_choices"] == 3


def test_compass_dag_and_cycle_detection() -> None:
    nodes = (
        MilestoneNode(milestone_id="m1", title="Foundation", completed=True),
        MilestoneNode(
            milestone_id="m2",
            title="API",
            depends_on=("m1",),
            effort_hours=2.0,
            north_star_impact=20.0,
        ),
        MilestoneNode(
            milestone_id="m3",
            title="UI",
            depends_on=("m2",),
            effort_hours=4.0,
            north_star_impact=20.0,
        ),
    )
    res = plan_heros_compass(nodes, north_star="Launch v1")
    assert res["progress_pct"] == 33.33
    assert [x["milestone_id"] for x in res["next_recommended"]] == ["m2"]

    cyclic = (
        MilestoneNode(milestone_id="a", title="A", depends_on=("b",)),
        MilestoneNode(milestone_id="b", title="B", depends_on=("a",)),
    )
    with pytest.raises(ValueError, match="Cycle"):
        plan_heros_compass(cyclic)
