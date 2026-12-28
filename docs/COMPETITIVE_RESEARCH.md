# Competitive Research: `entelechy` vs Personal Alignment, Stoic CLI & MCDA Tools (2025–2026)

## Executive Summary

`entelechy` (`v1.0.1`) is a zero-dependency deterministic CLI, Python SDK, and `stdio` MCP tool that quantifies **principle-vs-behavior alignment** locally. It unites four structured engines: **veto-aware Principle Atlas decision scoring** (`score_decisions`), **Imago priority-vs-behavior drift auditing** (`audit_imago_drift`), **Arete golden-mean micro-choice tracking** (`evaluate_arete_ledger`), and **Hero's Compass milestone DAG planning** (`plan_heros_compass`).

Personal productivity and governance tools typically split into **plain-text journaling CLIs** (**`skatkov/stoic`**), **PKM Markdown vaults** (**`Obsidian`** / **`Logseq`**), **passive desktop trackers** (**`ActivityWatch`**), and **multi-criteria decision libraries** (**`scikit-criteria`**, **`pyMCDM`**). None combine veto-aware decision scoring, objective priority-vs-behavior drift auditing, and milestone DAG planning inside one zero-dependency Python/MCP package.

## Key Research Findings (2025–2026)

1. **Local-first plain-text workflows eliminate app friction:** Open-source CLI tools like **`skatkov/stoic`** store daily Markdown reflections locally, maximizing speed, portability, and long-term ownership — [skatkov/stoic](https://github.com/skatkov/stoic).
2. **Bridging CLI reflections into PKM vaults builds compounding insight:** Pointing terminal journals into **`Obsidian`** or **`Logseq`** Daily Notes connects daily Stoic reflections directly with searchable permanent notes — [Obsidian](https://obsidian.md/).
3. **Passive trackers capture behavior without auditing principles:** **`ActivityWatch`** logs actual time spent locally, yet does not compare observed category shares against declared priorities (`audit_imago_drift`) — [Locu / ActivityWatch](https://locu.app/).
4. **Weighted-sum MCDA misses hard non-negotiable vetoes:** Libraries like **`scikit-criteria`** and **`pyMCDM`** implement TOPSIS/AHP/WSM over numeric matrices, requiring custom logic for hard `veto_threshold` disqualification — [scikit-criteria](https://github.com/quatrope/scikit-criteria), [pyMCDM](https://github.com/pyMCDM/pyMCDM).
5. **Linking daily micro-choices to quarterly OKRs sustains consistency:** Tying small daily habits and reflections directly to measurable Objectives and Key Results prevents qualitative principles from drifting into ignored slogans.
6. **Topological milestone DAGs prevent deadlocked personal roadmaps:** Checking dependency ordering deterministically (`plan_heros_compass`) keeps ambitious multi-quarter goals grounded in achievable sequences.

## Named Competitor Profiles

### `skatkov/stoic` (CLI Stoic Journal)
A lightweight open-source terminal utility that opens daily Markdown reflection templates in your preferred editor (`nvim`, `nano`). Strictly superior for frictionless morning/evening prose journaling, though it performs no quantitative drift auditing, veto scoring, or DAG planning.

### `Obsidian` / `Logseq` (Markdown PKM Vaults)
Powerful local-first knowledge-management apps supporting bidirectional wikilinks, plugins, and daily notes. Ideal human browsing environments, though not standalone zero-dependency Python/MCP libraries for deterministic `score_decisions` or `audit_imago_drift`.

### `ActivityWatch` (`ActivityWatch/activitywatch`)
Open-source local desktop tracker recording active apps and URLs privately. Supplies ideal empirical `BehaviorEvent` inputs for `entelechy`, rather than replacing principle-vs-behavior drift scoring.

### `scikit-criteria` & `pyMCDM`
Mature Python multi-criteria decision analysis (MCDA) libraries implementing TOPSIS, AHP, PROMETHEE, and ELECTRE. Strictly superior for dense numerical matrices and academic MCDA benchmarks, while pulling heavier NumPy/SciPy dependencies than `entelechy`.

## 10-Dimension Competitive Comparison Matrix

| Dimension | `entelechy` (`v1.0.1`) | `skatkov/stoic` | `Obsidian` / `Logseq` | `ActivityWatch` | `scikit-criteria` / `pyMCDM` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Primary Role** | Principle/behavior alignment | Daily Stoic CLI journal | Local PKM Markdown UI | Local time tracker | Numerical MCDA library |
| **2. Runtime Dependencies** | **0 (Python `3.11+` stdlib)** | Go/CLI binary | Electron/Desktop app | Desktop daemon | NumPy / SciPy |
| **3. Veto-Aware Decision Scoring** | **Yes** (`veto_threshold`) | No | No | No | Custom filter |
| **4. Priority vs Behavior Drift** | **Yes** (`audit_imago_drift`) | No | Manual review | Raw hours only | No |
| **5. Arete Golden-Mean Ledger** | **Yes** (`evaluate_arete_ledger`) | Prose only | Manual tags | No | No |
| **6. Milestone DAG Planner** | **Yes** (`plan_heros_compass`) | No | Plugins only | No | No |
| **7. Prose Journaling UX** | API/CLI structured | **Best (native editor)** | **Best (rich UI)** | No | No |
| **8. Passive OS Time Capture** | No | No | No | **Yes** (local) | No |
| **9. Zero-Egress Local Privacy** | **Yes (100% local)** | **Yes (100% local)** | **Yes (local vault)** | **Yes (100% local)** | **Yes** |
| **10. Native `stdio` MCP Server** | **Yes** | No | External plugin | External | No |

## When Competitors Are Strictly Superior

Choose a specialized tool instead of `entelechy` when your need sits squarely in its lane:

- **Frictionless morning/evening terminal Markdown journaling:** Choose **`skatkov/stoic`**.
- **Visual wikilink browsing, graph views, and rich PKM editing:** Choose **`Obsidian`** or **`Logseq`**.
- **Automatic passive OS window/app/URL capture:** Choose **`ActivityWatch`**.
- **Dense numerical MCDA matrices (TOPSIS, AHP, PROMETHEE, ELECTRE):** Choose **`scikit-criteria`** or **`pyMCDM`**.

## Verified Primary Sources

1. `skatkov/stoic` CLI Journal — `https://github.com/skatkov/stoic`
2. `Obsidian` Local-First Knowledge Base — `https://obsidian.md/`
3. `ActivityWatch` vs `RescueTime` (`Locu`) — `https://locu.app/`
4. `scikit-criteria` MCDA Library — `https://github.com/quatrope/scikit-criteria`
5. `pyMCDM` Multi-Criteria Library — `https://github.com/pyMCDM/pyMCDM`

## Detailed Evaluation Rubric

| Axis | `entelechy` | `skatkov/stoic` | `Obsidian` | `ActivityWatch` | `pyMCDM` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Veto Governance** | **Native** | None | Manual | None | Manual |
| **Drift Quantification** | **Native** | None | Manual | Raw time | None |
| **Zero-Install Python Fit** | **0 deps** | CLI binary | Desktop app | Daemon | NumPy stack |
| **Agent / MCP Ergonomics** | **Native** | None | Plugin | REST API | None |
| **Human Writing UX** | Structured | **Minimal CLI** | **Rich editor** | N/A | N/A |
| **Local Privacy** | **100%** | **100%** | **100%** | **100%** | **100%** |

## Complementary Personal Governance Stack

1. **Daily Capture (`skatkov/stoic` + `ActivityWatch`):** Write brief morning reflections in Markdown and record actual app hours locally.
2. **Alignment Audit (`entelechy`):** Feed stated priorities, `BehaviorEvent` weights, and `MicroChoice` intensities into `audit_imago_drift()` and `evaluate_arete_ledger()` during weekly reviews.
3. **Roadmap Execution (`plan_heros_compass`):** Order quarterly milestones into an acyclic DAG inside your `Obsidian`/`Logseq` vault.

## Risk & Limitation Summary

- **No passive tracking:** Accepts explicit `BehaviorEvent` inputs rather than polling OS windows.
- **No rich journaling editor:** Designed as a deterministic Python/CLI/MCP engine, not a prose editor.
- **Calibration required:** Subjective `principle_scores` and `intensity` values depend on honest self-assessment.

## Frequently Asked Questions

- **Why `veto_threshold`?** Prevents high scores on convenience or speed from masking unacceptable violations of reliability, security, or core principles.
- **What is `intensity = 0.5` in `MicroChoice`?** The golden mean—neither deficiency (`0.0`) nor excess (`1.0`) along a `VirtueAxis`.
- **Does `entelechy` phone home?** Never—100% local, zero-egress execution.
- **Can it integrate with AI coding agents?** Yes—its `stdio` MCP server lets agents check architectural options against your declared `Principle` atlas locally.

## Sign-Off Criteria

- Confirm `python examples/quickstart.py` passes cleanly.
- Confirm zero third-party runtime dependencies in `pyproject.toml`.
- Confirm all cited URLs remain accurate each release cycle.
- Re-run `pytest -q --repos entelechy` after any doc edit.
- Confirm zero private journal entries appear in committed fixtures.
- Verify strict MIT licensing across source and documentation.

## Additional Adoption Notes

- Start with 3–5 core `Principle` entries and explicit `veto_threshold` values on non-negotiables.
- Run `audit_imago_drift()` weekly using exported `ActivityWatch` category totals.
- Pair `plan_heros_compass()` with Git-tracked Markdown roadmaps for full version history.
- Keep `MicroChoice` logs compact and free of sensitive personal details.
- Verify Python `3.11+` compatibility before every minor release.
- Maintain strict local-first, zero-egress execution posture.
- Document any future drift-distance metrics explicitly in `docs/spec.md`.
- Keep cold CLI startup fast for synchronous weekly review scripts.
- Re-check `README.md` examples whenever modifying dataclass signatures.
- Track upstream `skatkov/stoic`, `Obsidian`, and `pyMCDM` updates annually.

## Review & Benchmarking Checklist

- Re-run `python examples/quickstart.py` before tagging new releases.
- Verify `score_decisions()` handles multi-principle veto conflicts deterministically.
- Validate `audit_imago_drift()` on both aligned and skewed behavior distributions.
- Confirm `evaluate_arete_ledger()` surfaces excess (`>0.5`) and deficiency (`<0.5`) symmetrically.
- Confirm `plan_heros_compass()` resolves diamond DAG dependencies cleanly.
- Keep all cited URLs (`skatkov/stoic`, `obsidian.md`, `locu.app`, `scikit-criteria`, `pyMCDM`) current.
- Re-run `pytest -q --repos entelechy` after doc updates.
- Confirm zero personal journal entries appear in committed fixtures.
- Track Python `3.11+` compatibility on every minor release.
- Maintain strict local-first, zero-egress execution posture.
- Pair weekly `audit_imago_drift()` outputs with `skatkov/stoic` reflection notes.
- Document any new scoring formulas inside `docs/spec.md`.
- Check cold CLI startup timing after code updates.
- Verify `README.md` examples stay synced with dataclass signatures.
- Keep MIT license notices intact across all distributed files.
- Re-audit `veto_threshold` defaults whenever adding domain templates.
