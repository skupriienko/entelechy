"""#181 Arete: Aristotelian virtue golden-mean micro-choice ledger."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Mapping, Sequence
from typing import Any

from .models import AreteZone, MicroChoice, VirtueAxis


def classify_virtue_zone(intensity: float, axis: VirtueAxis) -> AreteZone:
    """Classify an intensity (0..1) into DEFICIENCY, GOLDEN_MEAN, or EXCESS."""
    clamped = max(0.0, min(1.0, intensity))
    if clamped < axis.target_low:
        return "DEFICIENCY"
    if clamped > axis.target_high:
        return "EXCESS"
    return "GOLDEN_MEAN"


def evaluate_arete_ledger(
    axes: Sequence[VirtueAxis],
    choices: Sequence[MicroChoice],
) -> dict[str, Any]:
    """Evaluate micro-choices against Aristotelian golden-mean virtue axes."""
    axis_map = {a.name: a for a in axes}
    grouped: dict[str, list[MicroChoice]] = defaultdict(list)
    for ch in choices:
        grouped[ch.virtue].append(ch)

    entries: list[dict[str, Any]] = []
    deviations: list[float] = []
    mean_hits = 0

    for ch in choices:
        axis = axis_map.get(ch.virtue, VirtueAxis(name=ch.virtue))
        clamped = max(0.0, min(1.0, ch.intensity))
        zone = classify_virtue_zone(clamped, axis)
        midpoint = (axis.target_low + axis.target_high) / 2.0
        dev = abs(clamped - midpoint)
        deviations.append(dev)
        if zone == "GOLDEN_MEAN":
            mean_hits += 1
        entries.append(
            {
                "virtue": ch.virtue,
                "intensity": round(clamped, 3),
                "zone": zone,
                "deviation": round(dev, 3),
                "note": ch.note,
            }
        )

    avg_dev = sum(deviations) / len(deviations) if deviations else 0.0
    arete_index = round(max(0.0, min(100.0, (1.0 - min(1.0, avg_dev * 2.0)) * 100.0)), 2)
    golden_ratio = round((mean_hits / len(choices)) * 100.0, 2) if choices else 100.0

    per_virtue: dict[str, dict[str, Any]] = {}
    for vname, vchoices in sorted(grouped.items()):
        avg_i = sum(max(0.0, min(1.0, c.intensity)) for c in vchoices) / len(vchoices)
        axis = axis_map.get(vname, VirtueAxis(name=vname))
        per_virtue[vname] = {
            "count": len(vchoices),
            "mean_intensity": round(avg_i, 3),
            "dominant_zone": classify_virtue_zone(avg_i, axis),
        }

    return {
        "arete_index": arete_index,
        "golden_mean_rate_pct": golden_ratio,
        "total_choices": len(choices),
        "per_virtue": per_virtue,
        "entries": entries,
    }


def evaluate_arete_ledger_raw(
    raw_axes: Sequence[Mapping[str, Any]],
    raw_choices: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    """Parse raw dict payloads and evaluate Arete ledger."""
    axes = [
        VirtueAxis(
            name=str(a["name"]).strip(),
            deficiency_label=str(a.get("deficiency_label", "deficiency")),
            golden_mean_label=str(a.get("golden_mean_label", "golden_mean")),
            excess_label=str(a.get("excess_label", "excess")),
            target_low=float(a.get("target_low", 0.35)),
            target_high=float(a.get("target_high", 0.65)),
        )
        for a in raw_axes
    ]
    choices = [
        MicroChoice(
            virtue=str(c["virtue"]).strip(),
            intensity=float(c["intensity"]),
            note=str(c.get("note", "")),
        )
        for c in raw_choices
    ]
    return evaluate_arete_ledger(axes, choices)
