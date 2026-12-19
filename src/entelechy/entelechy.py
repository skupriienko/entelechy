"""Entelechy: Personal Atlas of Principles compiler & values-aligned decision scorer."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

from .models import DecisionOption, Principle


def compile_principle_atlas(principles: Sequence[Principle]) -> dict[str, Any]:
    """Compile and normalize a Personal Atlas of Principles."""
    if not principles:
        raise ValueError("Principle atlas requires at least one principle.")
    total_weight = sum(max(0.0, p.weight) for p in principles)
    if total_weight <= 0.0:
        raise ValueError("Total principle weight must be positive.")

    compiled: list[dict[str, Any]] = []
    for p in sorted(principles, key=lambda x: x.name):
        w = max(0.0, p.weight)
        compiled.append(
            {
                "name": p.name,
                "raw_weight": round(w, 4),
                "normalized_weight": round(w / total_weight, 4),
                "veto_threshold": round(max(0.0, min(100.0, p.veto_threshold)), 2),
                "description": p.description,
            }
        )
    return {
        "principle_count": len(compiled),
        "principles": compiled,
    }


def score_decisions(
    principles: Sequence[Principle],
    options: Sequence[DecisionOption],
) -> dict[str, Any]:
    """Score and rank candidate decisions against a compiled Principle Atlas."""
    atlas = compile_principle_atlas(principles)
    weights = {p["name"]: float(p["normalized_weight"]) for p in atlas["principles"]}
    vetoes = {p["name"]: float(p["veto_threshold"]) for p in atlas["principles"]}

    ranked: list[dict[str, Any]] = []
    for opt in options:
        weighted_sum = 0.0
        vetoed_by: list[str] = []
        breakdown: dict[str, float] = {}
        for pname, norm_w in weights.items():
            raw_val = float(opt.principle_scores.get(pname, 0.0))
            val = max(0.0, min(100.0, raw_val))
            breakdown[pname] = round(val, 2)
            weighted_sum += norm_w * val
            if val < vetoes[pname]:
                vetoed_by.append(pname)
        ranked.append(
            {
                "name": opt.name,
                "alignment_score": round(weighted_sum, 2),
                "vetoed": len(vetoed_by) > 0,
                "vetoed_by": sorted(vetoed_by),
                "breakdown": breakdown,
            }
        )

    ranked.sort(key=lambda r: (bool(r["vetoed"]), -float(r["alignment_score"]), str(r["name"])))
    recommended = next((str(r["name"]) for r in ranked if not r["vetoed"]), None)
    return {
        "atlas": atlas,
        "recommended_option": recommended,
        "ranked_options": ranked,
    }


def score_decisions_raw(
    raw_principles: Sequence[Mapping[str, Any]],
    raw_options: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    """Parse raw dict payloads and score decisions."""
    principles = [
        Principle(
            name=str(p["name"]).strip(),
            weight=float(p.get("weight", 1.0)),
            veto_threshold=float(p.get("veto_threshold", 0.0)),
            description=str(p.get("description", "")),
        )
        for p in raw_principles
    ]
    options = [
        DecisionOption(
            name=str(o["name"]).strip(),
            principle_scores={str(k): float(v) for k, v in dict(o.get("scores") or {}).items()},
        )
        for o in raw_options
    ]
    return score_decisions(principles, options)
