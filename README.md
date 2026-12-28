# entelechy

![Version](https://img.shields.io/badge/version-1.0.1-blue.svg) [![CI](https://github.com/skupriienko/entelechy/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/entelechy/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg) ![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)

`entelechy` is a zero-dependency deterministic CLI, Python SDK, and Stdio MCP tool designed for reproducible local verification with zero external telemetry.

## The Problem
Stated engineering principles often diverge from actual calendar time and commit history without objective measurement. `entelechy` compiles a Principle Atlas for veto-aware decision scoring, audits Imago priority-vs-behavior drift, tracks Arete golden-mean micro-choices, and plans Hero's Compass milestone DAGs.

```
Principles + Events -> [Veto-Aware Scorer] -> [Imago Drift Audit] -> [Arete + Compass DAG]
```

## Installation

```bash
pip install -e . --no-build-isolation --no-deps
```

## Quickstart

Deterministic `entelechy` workflows and examples for **Quickstart** are documented below.

### Python API (`examples/quickstart.py`)

```python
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
```

Run the verified example:

```bash
python examples/quickstart.py
```

### CLI

```bash
entelechy --help
```

Available subcommands: `score-decisions`, `audit-drift`, `arete-ledger`, `plan-compass`

### MCP Server (Stdio JSON-RPC 2.0)

```json
{
  "mcpServers": {
    "entelechy": {
      "command": "entelechy-mcp",
      "args": []
    }
  }
}
```

## Technical Architecture & Specialist Reference

Full technical specification: [docs/spec.md](docs/spec.md)

- `entelechy.py` — Personal Atlas of Principles compiler & decision scorer (`compile_principle_atlas`, `score_decisions`).
- `imago.py` — Priority-vs-behavior drift auditor (`audit_imago_drift`).
- `arete.py` — Aristotelian golden-mean virtue ledger (`evaluate_arete_ledger`, `classify_virtue_zone`).
- `compass.py` — Hero's Compass North-Star milestone DAG planner (`plan_heros_compass`).

### Verification

```bash
pytest -q
```

## Competitive Comparison Matrix

| Capability | `entelechy` | OKR Tools | Spreadsheets | Journaling Apps |
| :--- | :--- | :--- | :--- | :--- |
| Veto-aware principle scoring | Built-in | None | Manual | None |
| Imago priority-vs-behavior drift | Deterministic | Subjective check-ins | Manual pivot | Narrative-only |
| Arete golden-mean ledger | Built-in | None | None | None |
| MCP stdio server | Yes | Cloud SaaS | Local file | None |

See [docs/COMPETITIVE_RESEARCH.md](docs/COMPETITIVE_RESEARCH.md) and [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for details.

## When NOT to Use

Do not use `entelechy` as an employee surveillance system or an automated HR scoring tool.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/

## License

Licensed under **MIT**. See [LICENSE](LICENSE) for details.
