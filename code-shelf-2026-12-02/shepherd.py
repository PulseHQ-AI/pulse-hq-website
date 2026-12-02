#!/usr/bin/env python3
"""The Shepherd — a token & context monitor that dispatch consults.

Ben's design (2026-12-01): the house can SEE the limits
(telemetry, the Lanes panel); the sending must READ them before
work goes out. And the book is kept PER RESIDENT (Ben's ruling,
same night): a resident is the sum of her chain and her context
and her memory, so her usage, her context size, and her state
are hers — even when two residents share an engine underneath.
Shared provider pools are facts of their own, counted once at
the pool, never double-counted into a resident's totals.

Facts vs policy (Vane's boundary, examination pb-mx5kg31v):
telemetry supplies observed facts — totals, last outcome, last
context estimate. The profile holds policy — gear, budget,
pacing, caps. Telemetry may present evidence a profile is
wrong; it never rewrites policy by itself. A provider-enforced
limit is a fact; the margin kept below it is policy.

The budget-floor rule: the profile's work budget is a FLOOR for
work calls — dispatch raises a smaller caller budget to it,
never lowers a larger one — and only when the resulting
request still fits the lane's hard limits. An explicit caller
gear is honoured UNLESS the profile records that gear as
unsupported for that resident and kind of work; then dispatch
refuses before sending and says why. A preference cannot make
an unsupported gear valid.
"""
import json
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).parent
PROFILES = HERE / "shepherd-profiles.json"
TELEMETRY = HERE / "telemetry.jsonl"
APIS = HERE / "apis.json"
USAGE_FILE = HERE / "api-usage.json"
LIMITS_FILE = HERE / "api-limits.json"
POOLS_FILE = HERE / "api-pools.json"
ENVELOPE_FRESH_S = 75  # a provider envelope speaks for its own
# minute window; older than this it is stale — UNKNOWN, no opinion
CHAINS = HERE / "chains"
ROOM_NAMES = HERE / "room-names.json"
CONTEXT_TARGET = 100_000  # the room's operating target (Ben, 2026-11-30)


def _profiles():
    return json.loads(PROFILES.read_text()) if PROFILES.exists() else {"residents": {}, "pools": {}}


def _rows():
    if not TELEMETRY.exists():
        return []
    out = []
    for line in TELEMETRY.read_text().splitlines():
        try:
            out.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return out


def _model_for(binding):
    apis = json.loads(APIS.read_text()) if APIS.exists() else {}
    return (apis.get(binding) or {}).get("model", "")


def resident_names():
    return list(_profiles().get("residents", {}).keys())


def _agent_ids(resident):
    """The telemetry agent values that are this resident: her
    office name, and her room chain ids (room-names.json)."""
    ids = {resident}
    if ROOM_NAMES.exists():
        for chain_id, name in json.loads(ROOM_NAMES.read_text()).items():
            if name.lower() == resident:
                ids.add(chain_id)
    return ids


def _state_from(rows):
    last = rows[-1] if rows else None
    today = datetime.now().strftime("%Y-%m-%d")
    mine = [r for r in rows if str(r.get("ts", "")).startswith(today)]
    totals = {"calls": len(mine),
              "prompt_tokens": sum(r.get("prompt_tokens") or 0 for r in mine),
              "completion_tokens": sum(r.get("completion_tokens") or 0 for r in mine),
              "reasoning_tokens": sum(r.get("reasoning_tokens") or 0 for r in mine),
              "failures": sum(1 for r in mine if r.get("outcome") != "ok")}
    state = "UNKNOWN"
    if last:
        state = {"ok": "CLEAR", "rate_limited": "HOT",
                 "provider_error": "DOWN"}.get(last.get("outcome"), "UNKNOWN")
    return {"state": state,
            "last_outcome": last.get("outcome") if last else None,
            "last_context_est": last.get("context_est_tokens") if last else None,
            "today": totals}


def resident_state(resident):
    ids = _agent_ids(resident)
    return _state_from([r for r in _rows() if r.get("agent") in ids])


def pool_state(pool_name):
    pool = _profiles().get("pools", {}).get(pool_name)
    if not pool:
        return None
    models = {_model_for(b) for b in pool["bindings"]}
    return _state_from([r for r in _rows() if r.get("model") in models])


def advise_resident(resident, kind="work"):
    p = _profiles().get("residents", {}).get(resident)
    if not p:
        return {"resident": resident, "known": False}
    live = resident_state(resident)
    out = {"resident": resident, "known": True,
           "bindings": p["bindings"],
           "gear": p["gear_default"], "work_budget": p["work_budget"],
           "spacing_s": p["spacing_s"], "notes": p["notes"],
           "state": live["state"], "last_outcome": live["last_outcome"],
           "last_context_est": live["last_context_est"],
           "context_target": CONTEXT_TARGET,
           "context_over_target": (live["last_context_est"] or 0) > CONTEXT_TARGET,
           "today": live["today"], "pool": None}
    if p.get("pool"):
        ps = pool_state(p["pool"])
        out["pool"] = {"name": p["pool"], "state": ps["state"],
                       "today": ps["today"],
                       "cap": _profiles()["pools"][p["pool"]]["cap"]}
    return out


def _provider_gate(binding_keys, need_tokens=None):
    """The API node's evidence, consulted before a send (Ben's
    API-node monitor build, piece 3, 2026-12-01): if the provider's
    own envelope — captured on the node from a recent call on this
    binding — reports less remaining than this send needs, refuse
    before firing. Observations only: a stale or absent envelope
    is UNKNOWN and never refuses; every refusal names the observed
    numbers and their age. Vane's principle, made operational: a
    limit invisible to the component making the next call is not
    an operational limit — this consult is that connection."""
    if not USAGE_FILE.exists():
        return None
    try:
        usage = json.loads(USAGE_FILE.read_text())
    except Exception:
        return None
    now = datetime.now()
    for key in binding_keys:
        entry = usage.get(key) or {}
        env = entry.get("ratelimit")
        if not env:
            continue
        try:
            observed = datetime.strptime(entry["observed_at"],
                                         "%Y-%m-%d %H:%M:%S")
        except Exception:
            continue
        age = (now - observed).total_seconds()
        if age < 0 or age > ENVELOPE_FRESH_S:
            continue

        def _int(v):
            try:
                return int(float(v))
            except (TypeError, ValueError):
                return None

        rem_req = _int(env.get("x-ratelimit-remaining-requests"))
        rem_tok = _int(env.get("x-ratelimit-remaining-tokens"))
        if rem_req == 0:
            return (f"the provider reported 0 requests remaining on {key} "
                    f"{age:.0f}s ago (reset "
                    f"{env.get('x-ratelimit-reset-requests', 'unknown')}) — "
                    f"this send waits for the window rather than firing "
                    f"into a refusal")
        if rem_tok == 0:
            return (f"the provider reported 0 tokens remaining on {key} "
                    f"{age:.0f}s ago (reset "
                    f"{env.get('x-ratelimit-reset-tokens', 'unknown')}) — "
                    f"this send waits for the window rather than firing "
                    f"into a refusal")
        if need_tokens is not None and rem_tok is not None \
                and rem_tok < need_tokens:
            return (f"the provider reported {rem_tok:,} tokens remaining "
                    f"on {key} {age:.0f}s ago; this send needs "
                    f"~{need_tokens:,} — refused before firing, on the "
                    f"provider's own numbers")
    return None


def _pool_gate(binding_keys):
    """The shared-pool half of the gate: if any of these bindings
    draws on a documented pool whose DERIVED daily ledger has
    reached the pool's documented cap, refuse — the pool is the
    scarce unit, shared by every seat on it, and the shared
    constraint binds every affected seat (Vane's safeguard). The
    ledger is derived from counted tokens at the provider's
    published rates and is labelled derived wherever it is used;
    a missing or stale-day ledger is UNKNOWN and never refuses."""
    try:
        if not LIMITS_FILE.exists() or not POOLS_FILE.exists():
            return None
        limits = json.loads(LIMITS_FILE.read_text())
        pools = json.loads(POOLS_FILE.read_text())
    except Exception:
        return None
    today_utc = datetime.utcnow().strftime("%Y-%m-%d")
    for key in binding_keys:
        pool_name = ((limits.get("bindings") or {}).get(key)
                     or {}).get("pool")
        if not pool_name:
            continue
        cap = ((limits.get("pools") or {}).get(pool_name)
               or {}).get("limit_per_day")
        entry = pools.get(pool_name)
        if not cap or not entry or entry.get("day_utc") != today_utc:
            continue
        exhausted = entry.get("provider_exhausted")
        if exhausted:
            return (f"the provider itself reported the shared pool "
                    f"{pool_name} exhausted at "
                    f"{exhausted.get('reported_at', '?')} "
                    f"({exhausted.get('signal', 'its own refusal')}) — "
                    f"its refusal governs over our derived ledger "
                    f"(~{entry.get('neurons', 0):,.0f} counted, a floor); "
                    f"this send waits for the pool's daily reset")
        if entry.get("neurons", 0) >= cap:
            return (f"the shared pool {pool_name} stands at "
                    f"~{entry['neurons']:,.0f} of its documented "
                    f"{cap:,} neurons for today (derived from counted "
                    f"tokens at the provider's published rates) — this "
                    f"send waits for the pool's daily reset rather "
                    f"than firing into a refusal")
    return None


def _daily_cap_gate(binding_keys):
    """The counted daily-cap gate (Ben's ruling, 2026-12-01: a call
    counter for the APIs capped by calls per day — only for the
    ones that require it). Where a binding carries a documented
    requests-per-day cap, or draws on a pool documented in
    requests/day, our own counted calls in the UTC day (the window
    the providers' daily caps reset on) are compared against the
    documented cap; at the cap, refuse. The count is OURS, labelled
    counted — the provider's own count governs, and where the
    provider also reports remaining (a fresh envelope) that gate
    runs first. Bindings with no documented daily requests cap —
    Cloudflare's neuron pool, NVIDIA's rate-only metering — are
    untouched by this gate."""
    try:
        if not LIMITS_FILE.exists() or not USAGE_FILE.exists():
            return None
        limits = json.loads(LIMITS_FILE.read_text())
        state = json.loads(USAGE_FILE.read_text())
    except Exception:
        return None
    today_utc = datetime.utcnow().strftime("%Y-%m-%d")

    def counted(key):
        c = (state.get(key) or {}).get("counters_utc") or {}
        return c.get("calls", 0) if c.get("day_utc") == today_utc else 0

    for key in binding_keys:
        doc = (limits.get("bindings") or {}).get(key) or {}
        rpd = doc.get("rpd")
        if rpd:
            n = counted(key)
            if n >= rpd:
                return (f"our counted calls on {key} stand at {n:,} "
                        f"of its documented {rpd:,} requests/day "
                        f"(counted in the UTC day; the provider's own "
                        f"count governs) — this send waits for the "
                        f"daily reset rather than firing into a refusal")
        pool_name = doc.get("pool")
        if pool_name:
            pool = (limits.get("pools") or {}).get(pool_name) or {}
            if pool.get("unit") == "requests" and pool.get("limit_per_day"):
                cap = pool["limit_per_day"]
                n = sum(counted(k) for k, d
                        in (limits.get("bindings") or {}).items()
                        if (d or {}).get("pool") == pool_name)
                if n >= cap:
                    return (f"our counted calls on the shared pool "
                            f"{pool_name} stand at {n:,} of its "
                            f"documented {cap:,} requests/day (counted "
                            f"in the UTC day; the provider's own count "
                            f"governs) — this send waits for the daily "
                            f"reset rather than firing into a refusal")
    return None


def gate_refusal(binding_keys, est_tokens=None):
    """The evidence gates only — the provider's own envelope, the
    shared pools (derived cap and provider-reported exhaustion),
    and the counted daily caps — consulted without any resident
    policy (no gears, no budgets). Returns the first refusal's
    reason, or None. This is the consult a room ask uses (Ben's
    ruling, 2026-12-01): a resident whose lane is at a usage limit
    is not sent the call at all, by default."""
    return (_provider_gate(binding_keys, est_tokens)
            or _pool_gate(binding_keys)
            or _daily_cap_gate(binding_keys))


def validate_resident(resident, gear=None, budget=None, kind="work",
                      binding_key=None, est_tokens=None):
    """Check a proposed send against the resident's recorded
    hard limits. Returns (ok, reason); refusals name the evidence."""
    profs = _profiles()
    p = profs.get("residents", {}).get(resident)
    if not p:
        return False, f"no Shepherd profile for resident {resident!r} — cannot advise this send"
    for o in p.get("unsupported_overrides", []):
        if o["gear"] == gear and o["kind"] in (kind, "any"):
            return False, f"unsupported gear for {resident}: {o['reason']}"
    ceiling = p.get("hard_ceiling")
    if ceiling and budget and budget > ceiling:
        return False, (f"budget {budget:,} exceeds {resident}'s recorded hard ceiling "
                       f"of {ceiling:,} — the request cannot fit her lane")
    apis = json.loads(APIS.read_text()) if APIS.exists() else {}
    if binding_key:
        keys = [binding_key]
    else:
        keys = [f"{(apis.get(b) or {}).get('provider')}::"
                f"{(apis.get(b) or {}).get('model')}"
                for b in p["bindings"]]
    refusal = gate_refusal(keys, est_tokens)
    if refusal:
        return False, refusal
    return True, "fits the resident's recorded limits"


def binding_for_worker(worker_id):
    chain = CHAINS / f"{worker_id}-office.json"
    if chain.exists():
        return json.loads(chain.read_text())["nodes"]["api"]["binding"]
    return None


def advise_worker(worker_id, kind="work"):
    return advise_resident(worker_id, kind)


def validate_worker(worker_id, gear=None, budget=None, kind="work",
                    binding_key=None, est_tokens=None):
    return validate_resident(worker_id, gear, budget, kind,
                             binding_key=binding_key,
                             est_tokens=est_tokens)


def report():
    # Facts and policy shown separately (Vane's amendment):
    # OBSERVED is what telemetry recorded for this resident;
    # POLICY is what her profile decides. They never blend.
    profs = _profiles()
    lines = ["THE SHEPHERD — per resident: what she has spent, where her context stands",
             f"context operating target (policy): {CONTEXT_TARGET:,} tokens", ""]
    for name in profs.get("residents", {}):
        a = advise_resident(name)
        t = a["today"]
        lines.append(name)
        lines.append(
            f"  OBSERVED: state {a['state']} (last outcome {a['last_outcome']}) · "
            f"today {t['calls']} calls, {t['prompt_tokens']:,} in, "
            f"{t['completion_tokens']:,} out, {t['reasoning_tokens']:,} reasoning, "
            f"{t['failures']} failures · last context est {a['last_context_est']}")
        lines.append(
            f"  POLICY:   gear {a['gear']} · work budget {a['work_budget']:,} · "
            f"spacing {a['spacing_s']}s · lane(s) {', '.join(a['bindings'])}")
        if a["pool"]:
            pt = a["pool"]["today"]
            lines.append(
                f"  POOL:     {a['pool']['name']} ({a['pool']['cap']}) · state {a['pool']['state']} · "
                f"today {pt['calls']} calls, {pt['completion_tokens']:,} out across its lanes")
    return "\n".join(lines)


if __name__ == "__main__":
    print(report())
