"""Zero-dependency Stdio JSON-RPC 2.0 MCP Server (protocolVersion 2026-07-28)."""

from __future__ import annotations

import json
import sys
from typing import Any, TextIO

from .arete import evaluate_arete_ledger_raw
from .compass import plan_heros_compass_raw
from .entelechy import score_decisions_raw
from .imago import audit_imago_drift_raw

SERVER_NAME = "entelechy-mcp"
SERVER_VERSION = "1.0.2"
PROTOCOL_VERSION = "2026-07-28"
MAX_STDIN_LINE_BYTES = 4_194_304

TOOLS: list[dict[str, Any]] = [
    {
        "name": "entelechy_score_decisions",
        "description": "Compile Personal Atlas of Principles and rank decision options with veto gates.",
        "inputSchema": {
            "type": "object",
            "required": ["principles", "options"],
            "properties": {"principles": {"type": "array"}, "options": {"type": "array"}},
        },
    },
    {
        "name": "imago_audit_drift",
        "description": "Audit declared priorities vs observed calendar/git-log behavior drift.",
        "inputSchema": {
            "type": "object",
            "required": ["declared_priorities", "events"],
            "properties": {
                "declared_priorities": {"type": "object"},
                "events": {"type": "array"},
            },
        },
    },
    {
        "name": "arete_evaluate_ledger",
        "description": "Evaluate Aristotelian golden-mean micro-choices along virtue axes.",
        "inputSchema": {
            "type": "object",
            "required": ["choices"],
            "properties": {"axes": {"type": "array"}, "choices": {"type": "array"}},
        },
    },
    {
        "name": "compass_plan_milestones",
        "description": "Validate North-Star milestone DAG and rank highest-leverage unblocked steps.",
        "inputSchema": {
            "type": "object",
            "required": ["milestones"],
            "properties": {"milestones": {"type": "array"}, "north_star": {"type": "string"}},
        },
    },
    {
        "name": "check_license_status",
        "description": "Return OSS MIT license status.",
        "inputSchema": {"type": "object", "properties": {}},
    },
]


def _call_tool(name: str, args: dict[str, Any]) -> dict[str, Any]:
    if name == "entelechy_score_decisions":
        return score_decisions_raw(args["principles"], args["options"])
    if name == "imago_audit_drift":
        return audit_imago_drift_raw(args["declared_priorities"], args["events"])
    if name == "arete_evaluate_ledger":
        return evaluate_arete_ledger_raw(args.get("axes", ()), args["choices"])
    if name == "compass_plan_milestones":
        return plan_heros_compass_raw(
            args["milestones"],
            north_star=str(args.get("north_star", "North Star")),
        )
    if name == "check_license_status":
        return {"license": "MIT", "oss": True}
    raise KeyError(f"Unknown tool {name!r}")


def handle_rpc_request(req: dict[str, Any]) -> dict[str, Any] | None:
    req_id = req.get("id")
    method = req.get("method")
    if method == "notifications/initialized":
        return None
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
            },
        }
    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}
    if method == "tools/call":
        params = req.get("params") or {}
        try:
            payload = _call_tool(str(params.get("name", "")), dict(params.get("arguments") or {}))
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps(payload)}],
                    "isError": False,
                },
            }
        except (KeyError, TypeError, ValueError, OSError) as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps({"error": str(exc)})}],
                    "isError": True,
                },
            }
    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "error": {"code": -32601, "message": f"Method not found: {method}"},
    }


def run_stdio_server(stdin: TextIO | None = None, stdout: TextIO | None = None) -> None:
    in_stream = stdin or sys.stdin
    out_stream = stdout or sys.stdout
    for line in in_stream:
        if len(line.encode("utf-8")) > MAX_STDIN_LINE_BYTES:
            resp: dict[str, Any] | None = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32600, "message": "Request line exceeds 4 MiB guard"},
            }
        else:
            raw = line.strip()
            if not raw:
                continue
            try:
                req = json.loads(raw)
                resp = handle_rpc_request(req)
            except json.JSONDecodeError as exc:
                resp = {
                    "jsonrpc": "2.0",
                    "id": None,
                    "error": {"code": -32700, "message": str(exc)},
                }
        if resp is not None:
            out_stream.write(json.dumps(resp) + "\n")
            out_stream.flush()


def main() -> None:
    run_stdio_server()


if __name__ == "__main__":
    main()
