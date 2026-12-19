"""Mutation-style sensitivity tests for Entelechy, Imago, Arete, and Hero's Compass."""

from __future__ import annotations

from entelechy import (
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


def test_mutation_veto_threshold_flips_recommendation() -> None:
    p_lenient = (Principle(name="safety", weight=1.0, veto_threshold=20.0),)
    p_strict = (Principle(name="safety", weight=1.0, veto_threshold=80.0),)
    opts = (DecisionOption(name="opt-a", principle_scores={"safety": 50.0}),)
    assert score_decisions(p_lenient, opts)["recommended_option"] == "opt-a"
    assert score_decisions(p_strict, opts)["recommended_option"] is None


def test_mutation_arete_extreme_choice_lowers_index() -> None:
    axes = (VirtueAxis(name="prudence"),)
    balanced = (MicroChoice(virtue="prudence", intensity=0.5),)
    extreme = (MicroChoice(virtue="prudence", intensity=1.0),)
    assert (
        evaluate_arete_ledger(axes, balanced)["arete_index"]
        > evaluate_arete_ledger(axes, extreme)["arete_index"]
    )


def test_mutation_completing_blocker_unblocks_dependent() -> None:
    m1_open = (
        MilestoneNode(milestone_id="m1", title="A", completed=False),
        MilestoneNode(milestone_id="m2", title="B", depends_on=("m1",), completed=False),
    )
    m1_done = (
        MilestoneNode(milestone_id="m1", title="A", completed=True),
        MilestoneNode(milestone_id="m2", title="B", depends_on=("m1",), completed=False),
    )
    assert [x["milestone_id"] for x in plan_heros_compass(m1_open)["next_recommended"]] == ["m1"]
    assert [x["milestone_id"] for x in plan_heros_compass(m1_done)["next_recommended"]] == ["m2"]


def test_mutation_unobserved_priority_creates_hypocrisy_gap() -> None:
    res = audit_imago_drift(
        {"craft": 0.5, "ops": 0.5}, [BehaviorEvent(category="ops", weight=10.0)]
    )
    assert "craft" in res["hypocrisy_gaps"]
