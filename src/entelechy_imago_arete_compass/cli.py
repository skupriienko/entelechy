"""Zero-dependency CLI for entelechy-imago-arete-compass."""
from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path
from typing import Any

from .arete import evaluate_arete_ledger_raw
from .compass import plan_heros_compass_raw
from .entelechy import score_decisions_raw
from .imago import audit_imago_drift_raw


def _load_json(source: str) -> Any:
    if source == "-":
        return json.loads(sys.stdin.read())
    return json.loads(Path(source).read_text(encoding="utf-8"))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="entelechy-imago-arete-compass",
        description="Entelechy principles, Imago drift, Arete virtue ledger, and Hero's Compass.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    for cmd, help_text in (
        ("score-decisions", "Score decisions against a Personal Atlas of Principles."),
        ("audit-drift", "Audit declared priorities vs observed calendar/git behavior."),
        ("arete-ledger", "Evaluate Aristotelian golden-mean micro-choices."),
        ("plan-compass", "Plan Hero's Compass North-Star milestone DAG."),
    ):
        p = sub.add_parser(cmd, help=help_text)
        p.add_argument("input", help="Path to JSON file or '-' for stdin.")

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    data = _load_json(str(args.input))
    if not isinstance(data, dict):
        raise TypeError("CLI input must be a JSON object.")

    if args.command == "score-decisions":
        res = score_decisions_raw(data.get("principles", ()), data.get("options", ()))
    elif args.command == "audit-drift":
        res = audit_imago_drift_raw(data.get("declared_priorities", {}), data.get("events", ()))
    elif args.command == "arete-ledger":
        res = evaluate_arete_ledger_raw(data.get("axes", ()), data.get("choices", ()))
    elif args.command == "plan-compass":
        res = plan_heros_compass_raw(
            data.get("milestones", ()),
            north_star=str(data.get("north_star", "North Star")),
        )
    else:
        return 1

    print(json.dumps(res, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
