"""Typed data models for entelechy-imago-arete-compass."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal

AreteZone = Literal["DEFICIENCY", "GOLDEN_MEAN", "EXCESS"]


@dataclass(frozen=True, slots=True)
class Principle:
    """A personal or team guiding principle in the Entelechy Atlas."""

    name: str
    weight: float = 1.0
    veto_threshold: float = 0.0
    description: str = ""


@dataclass(frozen=True, slots=True)
class DecisionOption:
    """A candidate decision scored against a PrincipleAtlas."""

    name: str
    principle_scores: dict[str, float] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class BehaviorEvent:
    """Observed calendar or git-log activity event."""

    category: str
    weight: float = 1.0
    source: str = "calendar"


@dataclass(frozen=True, slots=True)
class VirtueAxis:
    """Aristotelian virtue spectrum between deficiency and excess."""

    name: str
    deficiency_label: str = "deficiency"
    golden_mean_label: str = "golden_mean"
    excess_label: str = "excess"
    target_low: float = 0.35
    target_high: float = 0.65


@dataclass(frozen=True, slots=True)
class MicroChoice:
    """A recorded micro-choice along a virtue axis (intensity in 0..1)."""

    virtue: str
    intensity: float
    note: str = ""


@dataclass(frozen=True, slots=True)
class MilestoneNode:
    """Node in the Hero's Compass North-Star milestone DAG."""

    milestone_id: str
    title: str
    depends_on: tuple[str, ...] = ()
    effort_hours: float = 1.0
    north_star_impact: float = 10.0
    completed: bool = False
