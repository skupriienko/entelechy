"""Integration tests for CLI and MCP 2026-07-28 server."""
from __future__ import annotations

import io
import json
from pathlib import Path

from entelechy_imago_arete_compass.cli import main as cli_main
from entelechy_imago_arete_compass.mcp_server import PROTOCOL_VERSION, run_stdio_server


def test_integration_cli_all_subcommands(tmp_path: Path) -> None:
    dec_file = tmp_path / "dec.json"
    dec_file.write_text(
        json.dumps(
            {
                "principles": [{"name": "clarity", "weight": 1.0}],
                "options": [{"name": "clean", "scores": {"clarity": 90}}],
            }
        ),
        encoding="utf-8",
    )
    assert cli_main(["score-decisions", str(dec_file)]) == 0

    drift_file = tmp_path / "drift.json"
    drift_file.write_text(
        json.dumps(
            {
                "declared_priorities": {"code": 0.7, "docs": 0.3},
                "events": [{"category": "code", "weight": 7}, {"category": "docs", "weight": 3}],
            }
        ),
        encoding="utf-8",
    )
    assert cli_main(["audit-drift", str(drift_file)]) == 0


def test_integration_mcp_protocol_and_tools() -> None:
    reqs = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
        {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {
                "name": "compass_plan_milestones",
                "arguments": {
                    "north_star": "Release",
                    "milestones": [{"milestone_id": "m1", "title": "Init"}],
                },
            },
        },
        {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {"name": "check_license_status", "arguments": {}},
        },
    ]
    stdin = io.StringIO("\n".join(json.dumps(r) for r in reqs) + "\n")
    stdout = io.StringIO()
    run_stdio_server(stdin=stdin, stdout=stdout)
    resps = [json.loads(line) for line in stdout.getvalue().strip().splitlines()]
    assert len(resps) == 4
    assert resps[0]["result"]["protocolVersion"] == PROTOCOL_VERSION
    assert len(resps[1]["result"]["tools"]) == 5
    compass_out = json.loads(resps[2]["result"]["content"][0]["text"])
    assert compass_out["next_recommended"][0]["milestone_id"] == "m1"
