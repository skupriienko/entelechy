"""#173 Hero's Compass: proactive North-Star milestone DAG planner."""

from __future__ import annotations

from collections import defaultdict, deque
from collections.abc import Mapping, Sequence
from typing import Any

from .models import MilestoneNode


def plan_heros_compass(
    milestones: Sequence[MilestoneNode],
    north_star: str = "North Star",
) -> dict[str, Any]:
    """Validate milestone DAG, compute topological order, and rank next unblocked steps."""
    if not milestones:
        return {
            "north_star": north_star,
            "total_milestones": 0,
            "completed_count": 0,
            "progress_pct": 100.0,
            "next_recommended": [],
            "topological_order": [],
        }

    by_id = {m.milestone_id: m for m in milestones}
    in_deg: dict[str, int] = {m.milestone_id: 0 for m in milestones}
    dependents: dict[str, list[str]] = defaultdict(list)

    for m in milestones:
        for dep in m.depends_on:
            if dep in by_id and dep != m.milestone_id:
                in_deg[m.milestone_id] += 1
                dependents[dep].append(m.milestone_id)

    queue: deque[str] = deque(sorted(mid for mid, d in in_deg.items() if d == 0))
    topo_order: list[str] = []
    while queue:
        curr = queue.popleft()
        topo_order.append(curr)
        for nxt in sorted(dependents[curr]):
            in_deg[nxt] -= 1
            if in_deg[nxt] == 0:
                queue.append(nxt)

    if len(topo_order) != len(milestones):
        raise ValueError("Cycle detected in Hero's Compass milestone graph.")

    completed_ids = {m.milestone_id for m in milestones if m.completed}
    unblocked: list[dict[str, Any]] = []
    for m in milestones:
        if m.completed:
            continue
        if all(dep in completed_ids for dep in m.depends_on if dep in by_id):
            effort = max(0.5, m.effort_hours)
            leverage = round(m.north_star_impact / effort, 3)
            unblocked.append(
                {
                    "milestone_id": m.milestone_id,
                    "title": m.title,
                    "effort_hours": m.effort_hours,
                    "north_star_impact": m.north_star_impact,
                    "leverage_score": leverage,
                }
            )

    unblocked.sort(key=lambda x: (-float(x["leverage_score"]), str(x["milestone_id"])))
    completed_count = len(completed_ids)
    progress_pct = round((completed_count / len(milestones)) * 100.0, 2)
    return {
        "north_star": north_star,
        "total_milestones": len(milestones),
        "completed_count": completed_count,
        "progress_pct": progress_pct,
        "next_recommended": unblocked,
        "topological_order": topo_order,
    }


def plan_heros_compass_raw(
    raw_milestones: Sequence[Mapping[str, Any]],
    north_star: str = "North Star",
) -> dict[str, Any]:
    """Parse raw dict payloads and plan Hero's Compass milestones."""
    nodes = [
        MilestoneNode(
            milestone_id=str(m["milestone_id"]).strip(),
            title=str(m.get("title", m["milestone_id"])),
            depends_on=tuple(str(d) for d in (m.get("depends_on") or ())),
            effort_hours=float(m.get("effort_hours", 1.0)),
            north_star_impact=float(m.get("north_star_impact", 10.0)),
            completed=bool(m.get("completed", False)),
        )
        for m in raw_milestones
    ]
    return plan_heros_compass(nodes, north_star=north_star)
