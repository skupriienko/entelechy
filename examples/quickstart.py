"""Quickstart example for entelechy."""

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


def main() -> None:
    scored = score_decisions(
        principles=[Principle(name="reliability", weight=1.0, veto_threshold=0.4)],
        options=[DecisionOption(name="canary-rollout", principle_scores={"reliability": 0.9})],
    )
    assert scored

    drift = audit_imago_drift(
        {"deep_work": 0.7, "meetings": 0.3}, [BehaviorEvent(category="deep_work", weight=3.0)]
    )
    assert drift

    arete = evaluate_arete_ledger(
        [VirtueAxis(name="courage")], [MicroChoice(virtue="courage", intensity=0.5)]
    )
    assert arete

    compass = plan_heros_compass(
        [MilestoneNode(milestone_id="m1", title="Ship v1", effort_hours=4.0)]
    )
    assert compass
    print("entelechy quickstart passed:", list(scored.keys()))


if __name__ == "__main__":
    main()
