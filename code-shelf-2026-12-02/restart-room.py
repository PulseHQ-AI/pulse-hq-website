#!/usr/bin/env python3
"""restart-room.py — the only sanctioned way to restart the Common Room server.

WHY THIS EXISTS (2026-11-30): the room's record lives in ONE file,
room-state.json, which the running server rewrites whole on every change.
The server process holds the true room in memory; the file is its shadow.
On 2026-11-30 a write from a separate process (which had imported the
server code and therefore held an EMPTY room) overwrote the file with a
1-message room. The damage was still reversible — the running server
still held all 152 messages — until a manual restart killed the server
and it booted from the damaged file. The post-reset record was lost.

This script makes that sequence impossible to repeat by hand:

  1. COMPARE the running server's room against the file, before touching
     anything. If they disagree, HALT. The server's memory outranks the
     file while it lives; a restart would cement the loss.
  2. SNAPSHOT every live store into backups/restart-<timestamp>/.
  3. RESTART the server detached.
  4. VERIFY the restored room matches the snapshot (the boot may append
     only its own machinery events: one "Room restored" event, and a
     "Fold due" event if the fold trigger fires at boot).

Modes:
  restart-room.py           full safe restart
  restart-room.py --check   compare only; exit 0 agree / 2 disagree / 4 down
  restart-room.py --heal    rewrite room-state.json from the RUNNING server's
                            living record (only when they disagree; snapshots
                            the damaged file first). Never restarts anything.

Exit codes: 0 ok · 2 halted on mismatch · 3 verification failed · 4 no
living server and/or no usable file — a human decides.

Full doctrine: roomrestart.md, beside this file.
"""
import json
import os
import shutil
import signal
import subprocess
import sys
import time
import urllib.request
from datetime import datetime
from pathlib import Path

APP = Path(__file__).resolve().parent
STATE_FILE = APP / "room-state.json"
BACKUPS = APP / "backups"
URL = "http://127.0.0.1:8791/api/room"
RESTORE_PREFIX = "Room restored from its record"

# Live stores: every root-level *.json plus the state directories.
STATE_DIRS = ["chains", "briefs", "journals", "registers", "scopes",
              "provisions", "tasks", "checklists"]


def view_of(room):
    """A comparable fingerprint of a room dict: (count, last_id, state)."""
    msgs = room.get("messages", [])
    last = msgs[-1]["id"] if msgs else 0
    return (len(msgs), last, room.get("state"))


def server_room():
    """The living room, from the running server. None if it doesn't answer."""
    try:
        with urllib.request.urlopen(URL, timeout=5) as r:
            return json.load(r)
    except Exception:
        return None


def file_room():
    """The room as the file holds it. None if missing or unparseable."""
    try:
        return json.loads(STATE_FILE.read_text())
    except Exception:
        return None


def fmt(view):
    if view is None:
        return "unavailable"
    return f"{view[0]} messages, last id {view[1]}, state {view[2]}"


def snapshot(tag):
    """Copy every live store into backups/<tag>-<timestamp>/. Returns path."""
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    dest = BACKUPS / f"{tag}-{stamp}"
    dest.mkdir(parents=True, exist_ok=False)
    for f in sorted(APP.glob("*.json")):
        shutil.copy2(f, dest / f.name)
    for d in STATE_DIRS:
        src = APP / d
        if src.is_dir():
            shutil.copytree(src, dest / d)
    return dest


def find_pid():
    """PID listening on 8791, or None."""
    try:
        out = subprocess.run(["ss", "-ltnp"], capture_output=True,
                             text=True, timeout=10).stdout
        for line in out.splitlines():
            if ":8791" in line and "pid=" in line:
                return int(line.split("pid=")[1].split(",")[0])
    except Exception:
        pass
    try:
        out = subprocess.run(["pgrep", "-f", "python3 server.py"],
                             capture_output=True, text=True, timeout=10).stdout
        pids = [int(p) for p in out.split()]
        return pids[0] if pids else None
    except Exception:
        return None


def unit_supervised():
    """True when the room server runs under its systemd unit
    (remmy-room, added 2026-12-01 at Ben's order). Under
    supervision, stop/start go through systemctl: killing the pid
    directly would make the supervisor restart it underneath this
    script and race a second instance for the port."""
    try:
        return subprocess.run(["systemctl", "is-enabled", "--quiet",
                               "remmy-room"],
                              timeout=10).returncode == 0
    except Exception:
        return False


def start_server():
    if unit_supervised():
        subprocess.run(["systemctl", "start", "remmy-room"],
                       timeout=30)
        return
    log = open(APP / "server.log", "ab")
    subprocess.Popen(["python3", "server.py"], cwd=APP, stdout=log,
                     stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                     start_new_session=True)


def wait_for_room(timeout=30):
    deadline = time.time() + timeout
    while time.time() < deadline:
        room = server_room()
        if room is not None:
            return room
        time.sleep(0.5)
    return None


FOLD_DUE_PREFIX = "Fold due ·"


def verify_restored(before_view, after_room):
    """After a boot from an existing file, the room must equal the old one
    plus only the boot's own machinery events: exactly one restore event,
    and — if the fold trigger fires at boot — one fold-due event. Nothing
    else may differ."""
    if after_room is None:
        return False, "server did not answer after restart"
    msgs = after_room.get("messages", [])
    count, last, state = view_of(after_room)
    bcount, blast, bstate = before_view
    if state != bstate:
        return False, f"state changed: {bstate} -> {state}"
    extra = msgs[bcount:]
    if bcount > 0 and msgs[bcount - 1]["id"] != blast:
        return False, "the old tail is not where it should be in the restored room"
    if 1 <= len(extra) <= 2:
        texts = [m.get("text", "") for m in extra]
        restores = [t for t in texts if t.startswith(RESTORE_PREFIX)]
        folds = [t for t in texts if t.startswith(FOLD_DUE_PREFIX)]
        if len(restores) == 1 and len(restores) + len(folds) == len(texts):
            return True, ("restored room matches (plus the boot's machinery "
                          f"events: {len(texts)})")
    return False, (f"restored room does not match: before {fmt(before_view)}, "
                   f"after {fmt(view_of(after_room))}")


def cmd_check():
    sv, fv = server_room(), file_room()
    print(f"server: {fmt(view_of(sv) if sv else None)}")
    print(f"file:   {fmt(view_of(fv) if fv else None)}")
    if sv is None:
        print("Server is not answering. The file is the only record; "
              "a plain restart will boot from it.")
        return 0 if fv is not None else 4
    if fv is not None and view_of(sv) == view_of(fv):
        print("AGREE — the file faithfully shadows the living room.")
        return 0
    print("DISAGREE — do NOT restart. The server's memory is the truth; "
          "run --heal to rewrite the file from it.")
    return 2


def cmd_heal():
    sv = server_room()
    if sv is None:
        print("No living server — there is nothing to heal FROM. "
              "The file stands as it is; a human decides.")
        return 4
    fv = file_room()
    if fv is not None and view_of(sv) == view_of(fv):
        print("Server and file already agree. Nothing to heal.")
        return 0
    snap = snapshot("heal")
    healed = {"state": sv.get("state"), "messages": sv.get("messages", []),
              "seq": max((m["id"] for m in sv.get("messages", [])), default=0)}
    STATE_FILE.write_text(json.dumps(healed))
    after = file_room()
    ok = after is not None and view_of(after) == view_of(sv)
    print(f"damaged file preserved at {snap}")
    print(f"server: {fmt(view_of(sv))}")
    print(f"file:   {fmt(view_of(after) if after else None)}")
    print("HEALED — the file again shadows the living room." if ok
          else "HEAL FAILED — the file still disagrees; do not restart.")
    return 0 if ok else 3


def cmd_restart():
    sv, fv = server_room(), file_room()

    if sv is None:
        # No living memory to protect. The file is the record.
        if fv is None:
            print("Server is down AND room-state.json is missing/unreadable. "
                  "Starting now would open a FRESH, EMPTY room. Halted — "
                  "a human decides.")
            return 4
        before = view_of(fv)
        print(f"Server down. File holds: {fmt(before)}")
        snap = snapshot("restart")
        print(f"snapshot: {snap}")
        start_server()
        after = wait_for_room()
        ok, why = verify_restored(before, after)
        print(("VERIFIED — " if ok else "VERIFY FAILED — ") + why)
        if not ok:
            print(f"Restore from the snapshot if needed: {snap}")
            return 3
        return 0

    # Server is alive: its memory is the truth. The file must match it.
    sview = view_of(sv)
    if fv is None or view_of(fv) != sview:
        print(f"server: {fmt(sview)}")
        print(f"file:   {fmt(view_of(fv) if fv else None)}")
        print("HALT — server and file DISAGREE. Restarting now would boot "
              "from the file and cement the loss of everything the server "
              "holds that the file does not.")
        print("Heal first:  python3 restart-room.py --heal")
        return 2

    print(f"server and file agree: {fmt(sview)}")
    snap = snapshot("restart")
    print(f"snapshot: {snap}")

    pid = find_pid()
    if pid is None:
        print("Could not find the server process to stop, though it "
              "answers. Halted — a human decides.")
        return 4
    if unit_supervised():
        subprocess.run(["systemctl", "stop", "remmy-room"],
                       timeout=30)
        deadline = time.time() + 15
        while time.time() < deadline and server_room() is not None:
            time.sleep(0.5)
        if server_room() is not None:
            print("systemctl stop did not stop the room — halted; "
                  "a human decides.")
            return 4
    else:
        os.kill(pid, signal.SIGTERM)
        deadline = time.time() + 15
        while time.time() < deadline and server_room() is not None:
            time.sleep(0.5)
        if server_room() is not None:
            print("Server did not stop on SIGTERM; sending SIGKILL.")
            os.kill(pid, signal.SIGKILL)
            time.sleep(1)

    start_server()
    after = wait_for_room()
    ok, why = verify_restored(sview, after)
    print(("VERIFIED — " if ok else "VERIFY FAILED — ") + why)
    if not ok:
        print(f"The pre-restart snapshot is at {snap} — stop the server, "
              "copy its room-state.json back, and start again.")
        return 3
    print(f"Room restarted safely. Snapshot kept at {snap}")
    return 0


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "--check":
        sys.exit(cmd_check())
    elif mode == "--heal":
        sys.exit(cmd_heal())
    elif mode == "":
        sys.exit(cmd_restart())
    else:
        print(__doc__)
        sys.exit(64)
