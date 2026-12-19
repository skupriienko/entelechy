"""Property-based tests for Entelechy, Imago, Arete, and Hero's Compass."""

from __future__ import annotations

import random

from entelechy import (
    BehaviorEvent,
    MicroChoice,
    MilestoneNode,
    VirtueAxis,
    audit_imago_drift,
    evaluate_arete_ledger,
    plan_heros_compass,
)


def test_property_imago_zero_drift_when_proportional() -> None:
    rng = random.Random(11)
    for _ in range(20):
        weights = {f"c{i}": rng.uniform(1.0, 10.0) for i in range(4)}
        events = [BehaviorEvent(category=k, weight=v * 3.5) for k, v in weights.items()]
        res = audit_imago_drift(weights, events)
        assert res["drift_index"] == 0.0
        assert res["alignment_score"] == 100.0


def test_property_arete_index_bounded() -> None:
    rng = random.Random(22)
    axes = (VirtueAxis(name="temperance"),)
    for _ in range(25):
        choices = [
            MicroChoice(virtue="temperance", intensity=rng.uniform(-0.5, 1.5)) for _ in range(5)
        ]
        res = evaluate_arete_ledger(axes, choices)
        assert 0.0 <= res["arete_index"] <= 100.0
        assert 0.0 <= res["golden_mean_rate_pct"] <= 100.0


def test_property_compass_topological_order_respects_deps() -> None:
    rng = random.Random(33)
    for _ in range(20):
        nodes: list[MilestoneNode] = []
        for i in range(6):
            deps = tuple(f"m{j}" for j in range(i) if rng.random() < 0.4)
            nodes.append(MilestoneNode(milestone_id=f"m{i}", title=f"M{i}", depends_on=deps))
        res = plan_heros_compass(nodes)
        pos = {mid: idx for idx, mid in enumerate(res["topological_order"])}
        for n in nodes:
            for d in n.depends_on:
                assert pos[d] < pos[n.milestone_id]
