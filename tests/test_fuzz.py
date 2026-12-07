"""Fuzz tests for malformed inputs and oversized MCP lines."""
from __future__ import annotations

import io

import pytest

from entelechy_imago_arete_compass import (
    BehaviorEvent,
    Principle,
    audit_imago_drift,
    compile_principle_atlas,
    plan_heros_compass,
)
from entelechy_imago_arete_compass.mcp_server import MAX_STDIN_LINE_BYTES, run_stdio_server


def test_fuzz_empty_atlas_and_zero_weights_rejected() -> None:
    with pytest.raises(ValueError):
        compile_principle_atlas(())
    with pytest.raises(ValueError):
        compile_principle_atlas((Principle(name="zero", weight=0.0),))


def test_fuzz_imago_empty_events_handled() -> None:
    res = audit_imago_drift({"focus": 1.0}, ())
    assert res["total_observed_weight"] == 0.0
    assert res["drift_index"] == 50.0


def test_fuzz_compass_empty_milestones() -> None:
    res = plan_heros_compass(())
    assert res["progress_pct"] == 100.0
    assert res["next_recommended"] == []


def test_fuzz_imago_negative_event_weights_clamped() -> None:
    res = audit_imago_drift({"a": 1.0}, [BehaviorEvent(category="a", weight=-5.0)])
    assert res["total_observed_weight"] == 0.0


def test_fuzz_mcp_4mib_guard_and_bad_json() -> None:
    oversized = "{" + ("x" * (MAX_STDIN_LINE_BYTES + 10)) + "}\n"
    stdin = io.StringIO(oversized + "{bad\n")
    stdout = io.StringIO()
    run_stdio_server(stdin=stdin, stdout=stdout)
    lines = stdout.getvalue().strip().splitlines()
    assert len(lines) == 2
    assert "4 MiB guard" in lines[0]
    assert "-32700" in lines[1]
