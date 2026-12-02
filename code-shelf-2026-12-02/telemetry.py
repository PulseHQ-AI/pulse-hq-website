#!/usr/bin/env python3
"""Read the house telemetry store (written by runtime.call_model)
and derive per-agent series and per-lane state for the API-node
graphs. Read-only; the store is append-only numbers, no content."""
import json
from pathlib import Path

STORE = Path(__file__).parent / "telemetry.jsonl"


def load():
    if not STORE.exists():
        return []
    rows = []
    for line in STORE.read_text().splitlines():
        line = line.strip()
        if line:
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    return rows


def lane_state(rows, model):
    """Lane state from the last recorded outcome on this model:
    CLEAR (ok) / HOT (rate_limited) / DOWN (other error) /
    UNKNOWN (no calls recorded). Returns (state, last_ts)."""
    mine = [r for r in rows if r.get("model") == model]
    if not mine:
        return "UNKNOWN", None
    last = mine[-1]
    state = {"ok": "CLEAR", "rate_limited": "HOT"}.get(
        last.get("outcome"), "DOWN")
    return state, last.get("ts")


def agent_series(rows, agent, n=30):
    return [r for r in rows if r.get("agent") == agent][-n:]
