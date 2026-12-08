"""#195 Imago: declared priorities vs calendar/git-log behavior drift auditor."""
from __future__ import annotations

from collections import defaultdict
from collections.abc import Mapping, Sequence
from typing import Any

from .models import BehaviorEvent


def audit_imago_drift(
    declared_priorities: Mapping[str, float],
    events: Sequence[BehaviorEvent],
) -> dict[str, Any]:
    """Audit drift between declared priorities and observed behavior events."""
    if not declared_priorities:
        raise ValueError("declared_priorities must not be empty.")

    cleaned_declared = {str(k): max(0.0, float(v)) for k, v in declared_priorities.items()}
    total_declared = sum(cleaned_declared.values())
    if total_declared <= 0.0:
        raise ValueError("Total declared priority weight must be positive.")
    declared_shares = {k: v / total_declared for k, v in cleaned_declared.items()}

    observed_totals: dict[str, float] = defaultdict(float)
    for ev in events:
        observed_totals[ev.category] += max(0.0, ev.weight)
    total_observed = sum(observed_totals.values())
    observed_shares = (
        {k: v / total_observed for k, v in observed_totals.items()}
        if total_observed > 0.0
        else {}
    )

    all_cats = sorted(set(declared_shares) | set(observed_shares))
    categories: list[dict[str, Any]] = []
    l1_sum = 0.0
    hypocrisy_gaps: list[str] = []
    shadow_sinks: list[str] = []

    for cat in all_cats:
        d_share = declared_shares.get(cat, 0.0)
        o_share = observed_shares.get(cat, 0.0)
        delta = o_share - d_share
        l1_sum += abs(delta)
        if d_share >= 0.20 and o_share < 0.05:
            hypocrisy_gaps.append(cat)
        if delta >= 0.15:
            shadow_sinks.append(cat)
        categories.append(
            {
                "category": cat,
                "declared_share": round(d_share, 4),
                "observed_share": round(o_share, 4),
                "drift_delta": round(delta, 4),
            }
        )

    tvd_pct = round(min(100.0, (l1_sum / 2.0) * 100.0), 2)
    alignment_pct = round(max(0.0, 100.0 - tvd_pct), 2)
    return {
        "drift_index": tvd_pct,
        "alignment_score": alignment_pct,
        "total_observed_weight": round(total_observed, 2),
        "hypocrisy_gaps": hypocrisy_gaps,
        "shadow_sinks": shadow_sinks,
        "categories": categories,
    }


def audit_imago_drift_raw(
    declared_priorities: Mapping[str, Any],
    raw_events: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    """Parse raw dict payloads and audit Imago drift."""
    parsed_declared = {str(k): float(v) for k, v in declared_priorities.items()}
    parsed_events = [
        BehaviorEvent(
            category=str(e["category"]).strip(),
            weight=float(e.get("weight", 1.0)),
            source=str(e.get("source", "calendar")),
        )
        for e in raw_events
    ]
    return audit_imago_drift(parsed_declared, parsed_events)
