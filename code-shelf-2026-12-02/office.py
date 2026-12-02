#!/usr/bin/env python3
"""The office, standalone — Ben's work window for workers who do not
sit in the Common Room (Gary, Ernie). IDENTICAL pattern to the room's
ask_work / record_receipt (Ben's ruling, 2026-12-01: "They should all
be identical"): one work thread per worker; an assignment arrives as
successive messages — brief, materials, ask — with the worker's
replies as real conversation turns; the reply IS the work; the
thread carries receipt lines only, backed by machine-readable
receipt records whose states are returned / outcome_proposed /
interrupted / incomplete; a proposed outcome is never an accepted
one — acceptance is a separate record. Stores mirror the room's
schemas. The room server is never imported; the house runtime
library makes the model calls."""
import json, re, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "node-chain-test"))
import runtime as rt
import shepherd

SKILLS_DIR = HERE / "skills"
SKILLS_POOL_DIR = HERE / "skills-pool"
THREAD_FILE = HERE / "office-threads.json"
RECEIPT_FILE = HERE / "office-receipts.json"
APIS_FILE = HERE / "apis.json"
ROLES_FILE = HERE / "roles.json"
CHAINS_DIR = HERE / "chains"
# Engine properties (budget, patience) per worker; everything else —
# binding, role, skills, tools, scope — lives in the worker's office
# chain, exactly as Quinn's does (Ben's ruling, 2026-12-01: set them
# up like Quinn, still using the nodes).
WORKERS = {"gary": {"chain": "gary-office.json", "max_tokens": 10000, "timeout": 900},
           "ernie": {"chain": "ernie-office.json", "max_tokens": 36000, "timeout": 1200},
           "gemma": {"chain": "gemma-office.json", "max_tokens": 16000, "timeout": 900},
           "aster": {"chain": "aster-office.json", "max_tokens": 10000, "timeout": 900},
           "ember": {"chain": "ember-office.json", "max_tokens": 10000, "timeout": 900}}
RECEIPT_STATES = ("returned", "outcome_proposed", "interrupted", "incomplete")
SKILL_RE = re.compile(r"⟦SKILL:\s*([a-z0-9-]+)\s*⟧")
PENDING_FILE = HERE / "office-skill-pending.json"


def _load(path):
    return json.loads(path.read_text()) if path.exists() else {}


def _save(path, data):
    path.write_text(json.dumps(data))


def _skill_body(name):
    for base in (SKILLS_DIR, SKILLS_POOL_DIR):
        p = base / name / "SKILL.md"
        if p.exists():
            return re.sub(r"^---\n.*?\n---\n", "", p.read_text(), flags=re.S).strip()
    return None


def _skill_description(name):
    for base in (SKILLS_DIR, SKILLS_POOL_DIR):
        p = base / name / "SKILL.md"
        if p.exists():
            m = re.search(r"^description:\s*(.+)$", p.read_text(), flags=re.M)
            return m.group(1).strip() if m else ""
    return ""


def _being_skill_names():
    p = SKILLS_DIR / "BEING.md"
    return re.findall(r"^- \*\*([a-z0-9-]+)\*\*", p.read_text(), flags=re.M) if p.exists() else []


def _skills_block(spec):
    resident = set(spec.get("resident") or [])
    parts = ["\n\nYOUR SKILLS — the shelf of this office. The ones "
             "marked RESIDENT are given in full; the rest ride as "
             "names, and you may pull any of them by writing "
             "⟦SKILL: its-name⟧ as your whole reply."]
    seen = set()
    for label, names in (("by being", _being_skill_names()),
                         ("by role", spec.get("skills") or [])):
        for n in names:
            if n in seen:
                continue
            seen.add(n)
            if n in resident:
                body = _skill_body(n)
                if body:
                    parts.append(f"\n\n--- SKILL ({label}, RESIDENT): {n} ---\n{body}")
            else:
                desc = _skill_description(n)
                parts.append(f"\n- {n} ({label}) — {desc}" if desc else f"\n- {n} ({label})")
    return "".join(parts)


def _divert_skills(worker_id, reply):
    names = SKILL_RE.findall(reply)
    if not names:
        return reply
    got = [n for n in names if _skill_body(n)]
    if got:
        pending = _load(PENDING_FILE)
        pending.setdefault(worker_id, []).extend(got)
        _save(PENDING_FILE, pending)
    return SKILL_RE.sub("", reply).strip()


def _skills_context(worker_id):
    pending = _load(PENDING_FILE)
    want = pending.pop(worker_id, [])
    if not want:
        return ""
    _save(PENDING_FILE, pending)
    parts = ["[Skills you asked for — full texts, delivered on your pull.]"]
    for n in dict.fromkeys(want):
        b = _skill_body(n)
        if b:
            parts.append(f"\n--- SKILL: {n} ---\n{b}")
    return "\n".join(parts) if len(parts) > 1 else ""


def _resolve(worker_id):
    """Resolve a worker's office chain the way the room resolves
    Quinn's: binding from the house registry, role from the role
    registry, skills from the chain's own Skills node."""
    w = WORKERS[worker_id]
    chain = json.loads((CHAINS_DIR / w["chain"]).read_text())
    binding = chain["nodes"]["api"]["binding"]
    api = _load(APIS_FILE)[binding]
    role_node = chain["nodes"].get("role", {})
    role = _load(ROLES_FILE)[role_node["role_ref"]] if role_node.get("role_ref") else role_node
    skills_node = chain["nodes"].get("skills", {})
    return {"name": chain["name"], "api": api, "role": role,
            "skills": skills_node.get("skills") or [],
            "resident": skills_node.get("resident") or [],
            "max_tokens": w["max_tokens"], "timeout": w["timeout"]}


# The fast switches, per lane — only settings proven to bite in the
# 2026-12-01 A/B and settling tests. Gary's is a true off; Ernie's
# is low-effort reasoning (his lane has no true off). Quinn needs
# none: her model's default on Groq already is reasoning off.
FAST_EXTRAS = {
    "gary": {"chat_template_kwargs": {"enable_thinking": False}},
    "ernie": {"reasoning": {"effort": "low"}},
    "gemma": {"chat_template_kwargs": {"enable_thinking": False}},
    "aster": {"reasoning_effort": "low"},
    "ember": {"chat_template_kwargs": {"enable_thinking": False}},
}


def ask(worker_id, text, sender="remmy", fast=None):
    """One message delivered to a worker's office, and his reply.
    Successive calls are the assignment's structure."""
    spec = _resolve(worker_id)
    name = spec["name"]
    threads = _load(THREAD_FILE)
    thread = threads.setdefault(worker_id, [])
    thread.append({"who": "Remmy" if sender == "remmy" else "Ben (Orchestrator)",
                   "text": text})
    role = spec["role"]
    system = (f"You are {name}. This is your office — your work thread, "
              f"separate from any personal thread and from the room. "
              f"Your seat here: {role.get('title', '')}. "
              f"{role.get('description', '')}\n\n"
              "Work arrives in this thread as messages, in order: a "
              "brief (the assignment and its boundaries), then the "
              "materials, then the ask (what to do now). Your reply "
              "is the work itself — write it plainly, as the brief "
              "specifies. There is no form to fill beyond what the "
              "brief asks for. A receipt line is added to this thread "
              "afterwards by the record; you do not write receipts.")
    system += _skills_block(spec)
    msgs = [{"role": "system", "content": system}]
    for t in thread[-20:]:
        if t["who"] == name:
            msgs.append({"role": "assistant", "content": t["text"]})
        elif t["who"] == "Record":
            msgs.append({"role": "user", "content": f"[Record] {t['text']}"})
        else:
            msgs.append({"role": "user", "content": t["text"]})
    sctx = _skills_context(worker_id)
    if sctx:
        msgs.append({"role": "user", "content": sctx})
    _t = spec.get("timeout", 240)
    # The Shepherd is consulted before any office work is sent:
    # the caller's explicit gear wins; otherwise the lane's
    # profile gear applies, and the budget is floored at the
    # profile's work budget. (Ben, 2026-12-01.)
    _adv = shepherd.advise_worker(worker_id)
    _fast = fast if fast is not None else (_adv.get("gear") == "fast")
    _budget = spec.get("max_tokens", 2000)
    if _adv.get("known"):
        _budget = max(_budget, _adv["work_budget"])
        _est = sum(len(m["content"]) for m in msgs) // 4 + _budget
        _ok, _why = shepherd.validate_worker(
            worker_id, gear="fast" if _fast else "default",
            budget=_budget, kind="work",
            binding_key=f"{spec['api'].get('provider')}::"
                        f"{spec['api'].get('model')}",
            est_tokens=_est)
        if not _ok:
            raise RuntimeError(f"Shepherd refused this send before it was sent: {_why}")
    reply = _divert_skills(worker_id, rt.call_model(
        spec["api"], msgs, max_tokens=_budget,
        timeout=_t,
        env_extra={"CLOUDFLARE_API_TIMEOUT": str(_t),
                   "NVIDIA_API_TIMEOUT": str(_t),
                   "GROQ_API_TIMEOUT": str(_t),
                   "OPENROUTER_API_TIMEOUT": str(_t)},
        extra=FAST_EXTRAS.get(worker_id) if _fast else None,
        agent=worker_id, kind="office").strip())
    thread.append({"who": name, "text": reply})
    _save(THREAD_FILE, threads)
    return reply


def receipt(worker_id, assignment, materials, state, outcome_proposed=False):
    """The receipt: a machine-readable record plus a line in the
    worker's thread. States what happened, never what was intended.
    Acceptance, if it happens, is a separate record by the decider."""
    if state not in RECEIPT_STATES:
        raise ValueError(f"unknown receipt state: {state}")
    spec = _resolve(worker_id)
    name = spec["name"]
    threads = _load(THREAD_FILE)
    thread = threads.setdefault(worker_id, [])
    returned_ref = None
    for i in range(len(thread) - 1, -1, -1):
        if thread[i]["who"] == name:
            returned_ref = f"office-threads.json#{worker_id}[{i}]"
            break
    rec = {"ts": time.strftime("%Y-%m-%d %H:%M:%S"), "chain_id": worker_id,
           "assignment": assignment, "materials": materials,
           "state": state, "outcome_proposed": bool(outcome_proposed),
           "returned_ref": returned_ref, "accepted_outcome": None}
    receipts = _load(RECEIPT_FILE)
    receipts.setdefault(worker_id, []).append(rec)
    _save(RECEIPT_FILE, receipts)
    line = (f"Receipt · assignment: {assignment} · materials: {materials} "
            f"· state: {state} · outcome proposed: "
            f"{'yes' if outcome_proposed else 'no'} · returned work: "
            f"{returned_ref or 'none'}")
    thread.append({"who": "Record", "text": line})
    _save(THREAD_FILE, threads)
    return rec


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "ask":
        print(ask(sys.argv[2], Path(sys.argv[3]).read_text()))
    elif cmd == "receipt":
        print(json.dumps(receipt(sys.argv[2], sys.argv[3], sys.argv[4],
                                 sys.argv[5], sys.argv[6] == "1"), indent=1))
    else:
        raise SystemExit(f"unknown command: {cmd}")
