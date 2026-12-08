# entelechy Technical Specification

**Package:** `entelechy` (`entelechy`) · **Version:** `1.0.1`

## Problem Statement

Declared engineering and personal priorities diverge from observed calendar and git activity without objective feedback.

## Architecture & Modules

- `entelechy.py` — Personal Atlas of Principles compiler & decision scorer (`compile_principle_atlas`, `score_decisions`).
- `imago.py` — Priority-vs-behavior drift auditor (`audit_imago_drift`).
- `arete.py` — Aristotelian golden-mean virtue ledger (`evaluate_arete_ledger`, `classify_virtue_zone`).
- `compass.py` — Hero's Compass North-Star milestone DAG planner (`plan_heros_compass`).

## Invariants & Verification

- Veto thresholds reject options violating core principles regardless of weighted sum.
- Milestone DAG planner validates dependencies and topological ordering.
