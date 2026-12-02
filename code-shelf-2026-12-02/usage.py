#!/usr/bin/env python3
"""usage.py — the API-node monitor (Ben's build, 2026-12-01).

Reads the house telemetry store and the per-binding usage state
(api-usage.json, maintained by runtime.call_model once header
capture lands) and prints the usage picture: per-seat totals for
the day, per-binding provider-reported limit / remaining / reset
where captured, and the shared-pool state.

Read-only. Numbers are labelled by kind: OBSERVED (the provider
reported them), POLICY (published caps on file), DERIVED
(computed from observed traffic), UNKNOWN (no data — never
filled in by estimation).

Usage: python3 usage.py [--day YYYY-MM-DD] [--json]
"""
import json, sys, collections
from pathlib import Path

APP = Path(__file__).parent
TELEMETRY = APP / "telemetry.jsonl"
USAGE_STATE = APP / "api-usage.json"

SEAT_NAMES = {
    "test-chain-B": "Ember", "test-chain-C": "Quinn",
    "test-chain-D": "Aster", "test-chain-F": "Gemma (chain)",
    "gemma": "Gemma (office)", "gary": "Gary (office)",
    "ernie": "Ernie (office)", "watcher-aster": "Aster (watcher)",
}


def load(day):
    rows = []
    if TELEMETRY.exists():
        for line in TELEMETRY.read_text().splitlines():
            try:
                r = json.loads(line)
            except Exception:
                continue
            if r.get("ts", "").startswith(day):
                rows.append(r)
    state = {}
    if USAGE_STATE.exists():
        try:
            state = json.loads(USAGE_STATE.read_text())
        except Exception:
            state = {}
    return rows, state


def picture(day):
    rows, state = load(day)
    seats = collections.defaultdict(
        lambda: {"calls": 0, "in": 0, "out": 0, "rl": 0, "err": 0})
    bindings = collections.defaultdict(
        lambda: {"calls": 0, "in": 0, "out": 0, "rl": 0,
                 "last_outcome": None, "last_ts": None, "model": None})
    for r in rows:
        s = seats[r.get("agent") or "(unattributed)"]
        s["calls"] += 1
        s["in"] += r.get("prompt_tokens") or 0
        s["out"] += r.get("completion_tokens") or 0
        if r.get("outcome") == "rate_limited":
            s["rl"] += 1
        elif r.get("outcome") not in ("ok", None):
            s["err"] += 1
        b = bindings[(r.get("provider") or "?", r.get("model") or "?")]
        b["calls"] += 1
        b["in"] += r.get("prompt_tokens") or 0
        b["out"] += r.get("completion_tokens") or 0
        if r.get("outcome") == "rate_limited":
            b["rl"] += 1
        b["last_outcome"] = r.get("outcome")
        b["last_ts"] = r.get("ts")
        b["model"] = r.get("model")
    return {"day": day, "total_calls": len(rows),
            "seats": dict(seats), "bindings":
            {f"{p} · {m}": v for (p, m), v in bindings.items()},
            "provider_state": state}


def render(pic):
    out = [f"USAGE — {pic['day']}  (observed from telemetry; "
           f"{pic['total_calls']} calls through the door)"]
    out.append("\nPer seat:")
    for agent, s in sorted(pic["seats"].items(),
                           key=lambda kv: -(kv[1]["in"] + kv[1]["out"])):
        name = SEAT_NAMES.get(agent, agent)
        line = (f"  {name:18s} calls {s['calls']:4d}  "
                f"in {s['in']:7,}  out {s['out']:6,}  "
                f"total {s['in'] + s['out']:7,}")
        if s["rl"]:
            line += f"  429s {s['rl']}"
        if s["err"]:
            line += f"  errors {s['err']}"
        out.append(line)
    out.append("\nPer binding (provider · model):")
    for key, b in sorted(pic["bindings"].items()):
        line = (f"  {key:44s} calls {b['calls']:4d}  "
                f"total {b['in'] + b['out']:7,}  "
                f"last: {b['last_outcome']} at {b['last_ts']}")
        if b["rl"]:
            line += f"  429s {b['rl']}"
        out.append(line)
    out.append("\nProvider-reported limits (on the node):")
    if pic["provider_state"]:
        for binding, st in sorted(pic["provider_state"].items()):
            out.append(f"  {binding}: {json.dumps(st)}")
    else:
        out.append("  UNKNOWN — no provider envelope captured yet "
                   "(capture is piece 1 of the build).")
    limits_file = APP / "api-limits.json"
    if limits_file.exists():
        limits = json.loads(limits_file.read_text())
        out.append("\nNode records (documented limits · counters today · observed):")
        for key, doc in sorted(limits.get("bindings", {}).items()):
            entry = pic["provider_state"].get(key, {})
            c = entry.get("counters", {})
            bits = []
            if doc.get("pool"):
                bits.append(f"pool {doc['pool']}")
            for field, label in (("tpm", "TPM"), ("input_tpm", "in-TPM"),
                                 ("output_tpm", "out-TPM"), ("tpd", "TPD"),
                                 ("rpm", "RPM"), ("rpd", "RPD"),
                                 ("rpm_approx", "RPM~")):
                if field in doc:
                    bits.append(f"{label} {doc[field]:,}")
            doc_str = " · ".join(bits) if bits else "no documented limits recorded"
            if c:
                ctr = (f"{c['calls']} calls, "
                       f"{c['tokens_in'] + c['tokens_out']:,} tokens"
                       + (f", {c['rate_limited']} refused"
                          if c.get("rate_limited") else "")
                       + (f", {c['errors']} errors" if c.get("errors") else ""))
            else:
                ctr = "no calls counted yet"
            cu = entry.get("counters_utc", {})
            if cu.get("calls"):
                cap = doc.get("rpd")
                n = cu.get("calls", 0)
                if not cap and doc.get("pool"):
                    pd = limits.get("pools", {}).get(doc["pool"], {})
                    if pd.get("unit") == "requests":
                        cap = pd.get("limit_per_day")
                        n = sum((pic["provider_state"].get(k, {})
                                 .get("counters_utc", {}) or {}).get("calls", 0)
                                for k, d in limits.get("bindings", {}).items()
                                if (d or {}).get("pool") == doc["pool"])
                if cap:
                    ctr += (f" | counted calls (UTC day): {n} of "
                            f"documented {cap:,}/day")
            rl = entry.get("ratelimit", {})
            if "x-ratelimit-remaining-tokens" in rl:
                obs = (f" | observed remaining tokens "
                       f"{rl['x-ratelimit-remaining-tokens']} "
                       f"({entry.get('observed_at', '?')})")
            elif "x-ratelimit-remaining-requests" in rl:
                obs = (f" | observed remaining requests "
                       f"{rl['x-ratelimit-remaining-requests']} "
                       f"({entry.get('observed_at', '?')})")
            else:
                obs = " | observed remaining UNKNOWN"
            out.append(f"  {key}\n    doc: {doc_str} | today: {ctr}{obs}")
        out.append("\nShared pools (documented):")
        pools_file = APP / "api-pools.json"
        pool_state = (json.loads(pools_file.read_text())
                      if pools_file.exists() else {})
        for name, pool in sorted(limits.get("pools", {}).items()):
            out.append(f"  {name}: {pool['limit_per_day']:,} {pool['unit']}/day"
                       f" — {pool['scope']}; reset "
                       f"{pool.get('reset', 'per provider day')}. "
                       f"{pool.get('note', '')}")
            entry = pool_state.get(name)
            if entry:
                if entry.get("provider_exhausted"):
                    ex = entry["provider_exhausted"]
                    out.append(f"    PROVIDER REPORTED EXHAUSTED at "
                               f"{ex.get('reported_at', '?')} — "
                               f"{ex.get('signal', '')}; governs over "
                               f"the derived floor until the reset.")
                bb = ", ".join(f"{k.split('::')[-1]} ~{v:,.0f}"
                               for k, v in sorted(
                                   entry.get("by_binding", {}).items()))
                out.append(f"    derived today (UTC {entry['day_utc']}): "
                           f"~{entry['neurons']:,.0f} {pool['unit']} "
                           f"counted — a floor; refused calls report no "
                           f"usage. By binding: {bb}")
    return "\n".join(out)


if __name__ == "__main__":
    import time
    day = time.strftime("%Y-%m-%d")
    if "--day" in sys.argv:
        day = sys.argv[sys.argv.index("--day") + 1]
    pic = picture(day)
    if "--json" in sys.argv:
        print(json.dumps(pic, indent=1))
    else:
        print(render(pic))
