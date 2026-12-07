# entelechy-imago-arete-compass

[![CI](https://github.com/skupriienko/entelechy-imago-arete-compass/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/entelechy-imago-arete-compass/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg) ![Zero Dependencies](https://img.shields.io/badge/dependencies-0%20runtime-brightgreen.svg) ![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-purple.svg) ![License: MIT](https://img.shields.io/badge/license-MIT-green.svg) [![Try Live](https://img.shields.io/badge/Try%20Live-skupriienko.github.io%2F%23ai--lab-teal.svg)](https://skupriienko.github.io/#ai-lab)

Zero-dependency Personal Atlas of Principles compiler, Imago priority-vs-behavior drift auditor, Arete Aristotelian golden-mean ledger, and Hero's Compass milestone graph.

## Why It Exists

Declared values and daily execution diverge silently without quantitative feedback. `entelechy-imago-arete-compass` turns principles, time logs, and milestone DAGs into deterministic alignment audits.

## First-Principles Architecture

- **Entelechy Principle Atlas (`entelechy.py`)**: Compiles weighted `Principle` rulesets (`compile_principle_atlas`) and scores `DecisionOption` candidates (`score_decisions`).
- **Imago Behavior Drift Auditor (`imago.py`)**: Compares declared priorities against observed `BehaviorEvent` logs (`audit_imago_drift`) to quantify attention drift.
- **Arete Golden-Mean Ledger (`arete.py`)**: Evaluates `MicroChoice` entries along `VirtueAxis` spectra (`evaluate_arete_ledger`) to flag excess or deficiency.
- **Hero's Compass DAG Planner (`compass.py`)**: Schedules North-Star `MilestoneNode` dependency graphs (`plan_heros_compass`).

## Installation

```bash
pip install "git+https://github.com/skupriienko/entelechy-imago-arete-compass.git"
```

## CLI Quickstart

Available subcommands: `score-decisions`, `audit-drift`, `arete-ledger`, `plan-compass`

```bash
entelechy-imago-arete-compass --help
entelechy-imago-arete-compass score-decisions --help
```

## Python API Quickstart

```python
from entelechy_imago_arete_compass import evaluate_arete_ledger_raw

res = evaluate_arete_ledger_raw({"axes": [{"name": "courage", "low": "cowardice", "high": "rashness"}], "choices": []})
print(res)
```

## MCP Server Configuration

Expose this toolkit over stdio JSON-RPC 2.0 (`MCP 2026-07-28`) via `entelechy-imago-arete-compass-mcp`.

Available MCP tools: `entelechy_score_decisions`, `imago_audit_drift`, `arete_evaluate_ledger`, `compass_plan_milestones`, `check_license_status`

```json
{
  "mcpServers": {
    "entelechy-imago-arete-compass": {
      "command": "entelechy-imago-arete-compass-mcp",
      "args": []
    }
  }
}
```

## License

Licensed under the **MIT** License. See [LICENSE](LICENSE) for full details.
