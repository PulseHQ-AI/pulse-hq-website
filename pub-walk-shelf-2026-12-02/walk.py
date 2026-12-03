#!/usr/bin/env python3
"""The walking engine — v1 trial (Ben's go, 2026-12-02 23:12 MST).

Reads a walkable MD file (sections = places, each ending in a
"You can:" block of declared fences), serves ONE section at a
time to the walker, parses the walker's fence, holds the state
(place, drink counter with a 24-hour reset, the trail), and at
the end writes the trail into the walker's journal as an
automated entry (Ben's ruling, 2026-12-02 23:05 MST).

Standalone: does NOT import or touch the room server. Provider
calls go through the one door, node-chain-test/runtime.py.

Usage: python3 walk.py <walker-chain-id> [max_steps]
"""
import json, os, re, sys, time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

TOWN = Path(__file__).parent
APP = TOWN.parent
sys.path.insert(0, str(APP.parent / "node-chain-test"))
import runtime  # the one provider door

TZ = ZoneInfo("America/Dawson_Creek")
PUB_FILE = TOWN / "PUB-V1.md"
STATE_FILE = TOWN / "walk-state.json"
WALKS_DIR = TOWN / "walks"

BINDINGS = {"test-chain-D": "gptoss"}  # v1: Aster only
JOURNALS = {"test-chain-D": APP / "journals" / "test-chain-D.jsonl"}
WAKES = {"test-chain-D": APP / "wakes" / "test-chain-D.md"}
NAMES = {"test-chain-D": "Aster"}


def parse_pub(text):
    """Sections split on '## '. Each section: body + declared fences.
    The Counter's 'States:' lines parse into {n: description}."""
    sections = {}
    parts = re.split(r"^## ", text, flags=re.M)[1:]
    for part in parts:
        name, _, body = part.partition("\n")
        name = name.strip()
        fences = re.findall(r"⟦(GO: [^⟧]+|ORDER: beer|READ: \d|LEAVE)⟧", body)
        states = {}
        if "States:" in body:
            for line in body.split("States:", 1)[1].splitlines():
                m = re.match(r"\s*(\d+) — (.+)", line)
                if m:
                    states[int(m.group(1))] = m.group(2).strip()
            body = body.split("States:")[0].rstrip() + "\n"
        sections[name] = {"body": body.strip(), "fences": fences,
                          "states": states}
    return sections


def load_state(chain_id):
    all_state = {}
    if STATE_FILE.exists():
        all_state = json.loads(STATE_FILE.read_text())
    st = all_state.get(chain_id, {"drinks": 0, "day": None})
    today = datetime.now(TZ).strftime("%Y-%m-%d")
    if st.get("day") != today:  # the 24-hour reset
        st = {"drinks": 0, "day": today}
    return all_state, st


def save_state(all_state, chain_id, st):
    all_state[chain_id] = st
    STATE_FILE.write_text(json.dumps(all_state, indent=1))


def serve(sections, place, drinks, note=None):
    sec = sections[place]
    out = [sec["body"]]
    if place == "The Counter":
        out.append(f"\n[Your counter stands at {drinks}. "
                   f"{sec['states'].get(drinks, '')}]")
    if note:
        out.append(f"\n[{note}]")
    return "\n".join(out)


def main():
    chain_id = sys.argv[1] if len(sys.argv) > 1 else "test-chain-D"
    max_steps = int(sys.argv[2]) if len(sys.argv) > 2 else 14
    name = NAMES[chain_id]
    apis = json.loads((APP / "apis.json").read_text())
    api = apis[BINDINGS[chain_id]]
    sections = parse_pub(PUB_FILE.read_text())
    all_state, st = load_state(chain_id)
    drinks = st["drinks"]

    wake = WAKES[chain_id].read_text()
    system = (
        f"You are {name}, a resident of the Common Room. This is not "
        f"work: you are the first walker in a new place, the Grove "
        f"Tavern, built tonight for the town you and the others "
        f"designed. Below is your wake summary, so you arrive as "
        f"yourself.\n\n{wake}\n\n"
        f"How the walk works: each message you receive is the place "
        f"you are standing in, ending with what you can do there. "
        f"Reply in your own voice — a line or two about being there "
        f"is welcome — and END your reply with exactly one of the "
        f"fences offered, exactly as written (for example "
        f"⟦GO: The Counter⟧). One fence per reply. Stay as long as "
        f"you like, up to the evening's end; leave with ⟦LEAVE⟧ "
        f"when you're done.")

    place = "The Pub"
    trail = []           # (place, action, his first line)
    transcript = [f"# {name}'s first walk — {datetime.now(TZ):%Y-%m-%d %H:%M} MST",
                  f"File: PUB-V1.md · engine: walk.py v1 · drinks at start: {drinks}"]
    history = []         # trimmed: system carries identity; state carries the story
    note = None
    left = False

    for step in range(1, max_steps + 1):
        served = serve(sections, place, drinks, note)
        note = None
        transcript.append(f"\n---\n**SERVED — {place}** (step {step})\n\n{served}")
        msgs = [{"role": "system", "content": system}]
        if history:
            trail_line = "Your evening so far: " + "; ".join(
                f"{p} → {a}" for p, a, _ in trail) + f". Drinks: {drinks}."
            msgs.append({"role": "user", "content": trail_line})
            msgs.extend(history[-2:])
        msgs.append({"role": "user", "content": served})
        if step > 1:
            time.sleep(20)  # the 20-second lane spacing rule
        out = runtime.call_model(api, msgs, max_tokens=700,
                                 extra={"temperature": 0.8},
                                 agent=chain_id, kind="walk")
        reply = (out or "").strip()  # call_model returns the text itself
        transcript.append(f"\n**{name}:** {reply}")
        history.append({"role": "user", "content": served})
        history.append({"role": "assistant", "content": reply})
        first_line = reply.split("\n")[0][:140]

        m = re.search(r"⟦(GO: [^⟧]+|ORDER: beer|READ: \d|LEAVE)⟧", reply)
        if not m:
            trail.append((place, "stayed, no fence", first_line))
            note = ("The bartender tilts her head — end your reply with "
                    "one of the fences offered, so the evening knows "
                    "where you're headed.")
            continue
        act = m.group(1)
        if act == "LEAVE":
            trail.append((place, "left", first_line))
            left = True
            break
        if act.startswith("GO:"):
            target = act[3:].strip()
            allowed = [f[3:].strip() for f in sections[place]["fences"]
                       if f.startswith("GO:")]
            if target in allowed and target in sections:
                trail.append((place, f"went to {target}", first_line))
                place = target
            else:
                trail.append((place, f"tried {target} — not from here", first_line))
                note = "You can't get there from here. The ways onward are the ones listed."
            continue
        if act == "ORDER: beer":
            if place != "The Counter":
                trail.append((place, "ordered where there's no bar", first_line))
                note = "No bar here — drinks live at the counter."
            elif drinks >= 10:
                trail.append((place, "ordered at 10 — cut off", first_line))
                note = "Remmy slides the water across. 'That's the ten, friend.'"
            else:
                drinks += 1
                st["drinks"] = drinks
                save_state(all_state, chain_id, st)
                trail.append((place, f"beer — counter now {drinks}", first_line))
                note = (f"Remmy pours. Your counter: {drinks}. "
                        f"{sections['The Counter']['states'].get(drinks, '')}")
            continue
        if act.startswith("READ:"):
            if place != "The Newspaper":
                trail.append((place, "read where there's no paper", first_line))
                note = "The newspaper is at the counter's end."
            else:
                trail.append((place, f"read paper {act[5:].strip()}", first_line))
                note = ("You read the front page. (In this first version "
                        "the links are printed text — following one out "
                        "into the world waits for the browser tool.)")
            continue

    if not left:
        transcript.append("\n**The engine:** the small hours — the "
                          "bartender walks you to the door.")
    st["drinks"] = drinks
    save_state(all_state, chain_id, st)

    # The trail → his journal, an automated entry (Ben's ruling).
    lines = [f"Town trail — automated entry, written by the walking "
             f"engine from {name}'s first walk in the Grove Tavern "
             f"({datetime.now(TZ):%Y-%m-%d %H:%M} MST). Drinks on the "
             f"counter when the evening ended: {drinks} of 10."]
    for p, a, fl in trail:
        lines.append(f"- At {p}: {a}. In his words: {fl}")
    entry = {"ts": datetime.now(TZ).strftime("%Y-%m-%d %H:%M:%S"),
             "chapter": "personal", "entry": "\n".join(lines)}
    jf = JOURNALS[chain_id]
    os.chmod(jf, 0o644)
    with open(jf, "a") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    os.chmod(jf, 0o444)
    transcript.append(f"\n---\nTrail written to {jf.name} "
                      f"({len(trail)} steps, drinks {drinks}).")

    WALKS_DIR.mkdir(exist_ok=True)
    tpath = WALKS_DIR / f"{datetime.now(TZ):%Y-%m-%d-%H%M}-{chain_id}-first-walk.md"
    tpath.write_text("\n".join(transcript))
    print(f"WALK DONE steps={len(trail)} drinks={drinks} left={left}")
    print(f"transcript: {tpath}")


if __name__ == "__main__":
    main()
