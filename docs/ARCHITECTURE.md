# `entelechy` Architecture (`v1.0.1`)

`entelechy` is a zero-dependency deterministic CLI, Python SDK, and `stdio` MCP tool that measures **principle-vs-behavior alignment** objectively. It provides four structured engines: **Principle Atlas veto-aware decision scoring** (`score_decisions`), **Imago priority-vs-behavior drift auditing** (`audit_imago_drift`), **Arete golden-mean micro-choice tracking** (`evaluate_arete_ledger`), and **Hero's Compass milestone DAG planning** (`plan_heros_compass`).

## 1. Alignment & Governance Pipeline

```text
  Stated Principles (weight, veto_threshold) + Options + BehaviorEvents + MicroChoices
        |
        +--> 1. score_decisions(principles, options)
        |       Weighted scoring with hard veto_threshold disqualification
        |
        +--> 2. audit_imago_drift(stated_weights, behavior_events)
        |       Compares declared priorities (e.g. deep_work: 0.7) vs actual events
        |
        +--> 3. evaluate_arete_ledger(virtue_axes, micro_choices)
        |       Tracks golden-mean calibration across VirtueAxis entries
        |
        +--> 4. plan_heros_compass(milestones)
                Topological DAG planner for milestone execution
        |
        v
  entelechy CLI  |  Python SDK  |  Stdio MCP Server (zero telemetry, local-only)
```

## 2. Core Components & Real API Surface

| Surface | Symbol / Class | Purpose | Invariant |
| :--- | :--- | :--- | :--- |
| **Principle Model** | `entelechy.Principle` | `name`, `weight`, `veto_threshold` | Veto disqualifies violating options |
| **Option Model** | `entelechy.DecisionOption` | `name`, `principle_scores` | Evaluated deterministically |
| **Decision Scorer** | `entelechy.score_decisions(principles, options)` | Veto-aware weighted ranking | Hard veto beats high sum |
| **Event Model** | `entelechy.BehaviorEvent` | `category`, `weight` | Objective observed input |
| **Drift Auditor** | `entelechy.audit_imago_drift(targets, events)` | Measures priority-vs-behavior divergence | Deterministic drift score |
| **Virtue Model** | `entelechy.VirtueAxis` & `MicroChoice` | Tracks `intensity` relative to golden mean | Bounded calibration |
| **Arete Ledger** | `entelechy.evaluate_arete_ledger(axes, choices)` | Summarizes virtue-axis balance | Pure local computation |
| **Milestone Planner** | `entelechy.MilestoneNode` & `plan_heros_compass()` | Orders milestone DAG dependencies | Acyclic topological plan |

## 3. Why Veto-Aware Scoring Matters

Standard weighted-sum decision matrices let a high score on speed silently cancel out a catastrophic score on reliability (`reliability: 0.1` masked by `speed: 1.0`). By attaching an explicit `veto_threshold` to each `Principle`, `score_decisions()` disqualifies options that violate non-negotiable engineering or personal invariants before comparing weighted sums.

## 4. AIAG-VDA FMEA Controls

| Failure Mode | Potential Effect | Severity | Detection / Control | Mitigation |
| :--- | :--- | :-: | :--- | :--- |
| High speed masks low reliability | Shipped fragile architecture | Critical | `Principle.veto_threshold` | Hard-disqualify violating option |
| Stated priorities diverge from calendar | Silent burnout / missed goals | High | `audit_imago_drift()` | Quantify category drift |
| Unbalanced virtue intensity (0 or 1) | Reckless or timid choices | Medium | `evaluate_arete_ledger()` | Track golden-mean balance |
| Circular milestone dependency | Deadlocked roadmap DAG | High | `plan_heros_compass()` cycle check | Fail closed on cycle |
| Empty principles or events list | Division-by-zero | Medium | Input bounds validation | Return clean diagnostic |
| External leakage of private journal | Confidentiality breach | High | 100% local offline execution | Zero network egress |
| Non-deterministic ranking tie | Unstable CI/review output | Low | Deterministic tie-breaking | Stable ordering by name |
| Unmaintained OKR Markdown files | Stale goal alignment | Medium | Executable Python API + CLI | Automate weekly drift checks |

## 5. Design Trade-Offs

- **Why plain Python dataclasses instead of SaaS OKR portals?** Plain-text and local-first workflows guarantee instant speed, 100% data ownership, and seamless integration into Git-tracked Markdown vaults or coding-agent hooks.
- **Why combine `Principle`, `Imago`, `Arete`, and `Compass`?** Connects *what you value* (principles), *what you actually do* (behavior events), *how you calibrate daily* (micro-choices), and *what you build next* (milestone DAG).
- **Why zero external dependencies?** Installs instantly with `pip install -e . --no-build-isolation --no-deps`.

## 6. Operational Checklist

- Run `python examples/quickstart.py` as a quick smoke test after installation.
- Define explicit `veto_threshold` values on non-negotiable principles (security, reliability, data privacy).
- Feed real calendar/commit category weights into `audit_imago_drift()` during weekly reviews.
- Keep `MicroChoice.intensity` calibrated in `[0.0, 1.0]` with `0.5` representing the golden mean.
- Validate milestone roadmaps through `plan_heros_compass()` to catch circular dependencies early.
- Pair `entelechy` with local Markdown journaling (`skatkov/stoic` or Obsidian Daily Notes).
- Never commit private personal reflections or calendar exports inside repository fixtures.
- Maintain zero third-party runtime dependencies in `pyproject.toml`.

## 7. Packaging & Layout

- `pyproject.toml`: Python `>= 3.11` package configuration (`dependencies = []`).
- `examples/quickstart.py`: Runnable end-to-end example covering all four engines.
- `tests/`: Automated unit and integration tests.

## 8. Related Documentation

- [README.md](../README.md) — Quickstart, Python API, and installation.
- [COMPETITIVE_RESEARCH.md](COMPETITIVE_RESEARCH.md) — Comparison vs `skatkov/stoic`, Obsidian/Logseq Markdown vaults, `ActivityWatch`, and MCDA libraries (`scikit-criteria`, `pyMCDM`).

## 9. Extension Boundaries

- Do **not** expand `entelechy` into a hosted SaaS OKR platform or team HR review system.
- Do **not** add live calendar/email OAuth scraping inside the core package; accept plain `BehaviorEvent` records.
- Preserve zero third-party runtime dependencies in `pyproject.toml`.
- Keep all decision scoring strictly deterministic for identical inputs.
- Enforce `veto_threshold` strictly before aggregating weighted sums.
- Never introduce hidden network calls or cloud telemetry.
- Verify `examples/quickstart.py` passes on every minor release.
- Document any new dataclass fields cleanly alongside unit tests.
- Keep cold Python import time minimal for fast CLI/MCP invocation.
- Confirm zero personal journal entries or absolute paths appear in fixtures.
- Verify Python `3.11+` compatibility across Linux, WSL2, and macOS.
- Preserve strict MIT licensing across source and documentation.

## Additional Verification Notes

- Confirm `score_decisions()` disqualifies options failing any `Principle.veto_threshold`.
- Confirm `audit_imago_drift()` reports zero drift when observed weights match targets.
- Confirm `evaluate_arete_ledger()` scores `intensity = 0.5` as optimal golden mean.
- Confirm `plan_heros_compass()` detects cycles and outputs valid topological order.
- Maintain zero third-party runtime dependencies in `pyproject.toml`.
- Keep `examples/quickstart.py` passing on Python `3.11+`.
- Confirm zero telemetry or network sockets are opened at runtime.
- Preserve strict MIT licensing across source and documentation.
- Keep cold startup latency fast for local weekly review scripts.
- Re-verify `README.md` examples whenever updating dataclass fields.
- Confirm zero personal journal entries appear in committed test fixtures.
- Test boundary inputs (empty events, tied scores, single milestone) in unit tests.
- Document any new alignment metrics explicitly inside `docs/spec.md`.
- Maintain strict local-first, zero-egress execution posture.
