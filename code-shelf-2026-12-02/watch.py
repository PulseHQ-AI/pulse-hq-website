#!/usr/bin/env python3
"""Room snapshot watcher — Ben's ruling 2026-12-01: a new snapshot with
every message. Polls the room stores; when any changes, re-renders the
snapshot page and publishes it through the gate under Ben's standing
approval (ben-words-0210-room-redesign-20261202 — the redesign: chat page + dashboard page). Read-only on the room:
this process never writes a room store and never imports server.py.
Failures are logged and retried on the next change; nothing is ever
pushed outside the gate path."""
import fcntl, json, pathlib, subprocess, sys, time

APP = pathlib.Path("/home/hatch/workspace/node-chain-app")
HERE = pathlib.Path("/home/hatch/workspace/room-snapshot")
REPO_FILE = pathlib.Path("/home/hatch/workspace/pulse-hq-pages/room-snapshot.html")
DESK_FILE = pathlib.Path("/home/hatch/workspace/pulse-hq-pages/room-desk.html")
GATE = pathlib.Path("/home/hatch/workspace/publish-gate/gate.py")
APPROVAL = "ben-words-0210-room-redesign-20261202"
WATCHED = [APP / "room-state.json", APP / "board.json", APP / "dms.json",
           APP / "api-usage.json", APP / "api-pools.json",
           APP / "private-threads.json", APP / "work-threads.json",
           APP / "office-threads.json",
           HERE / "current-job.json", HERE / "dm-classes.json"]
LOG = HERE / "watch.log"

def log(line):
    stamp = time.strftime("%Y-%m-%d %H:%M:%S")
    with LOG.open("a") as f:
        f.write(f"{stamp} {line}\n")

def mtimes():
    out = {}
    for p in WATCHED:
        try:
            out[str(p)] = p.stat().st_mtime_ns
        except FileNotFoundError:
            out[str(p)] = None
    # The desk: any change inside the current job's directory
    # (products filing, the log moving) re-makes the page too.
    try:
        ptr = json.loads((HERE / "current-job.json").read_text())
        jd = pathlib.Path(ptr["dir"])
        for p in jd.rglob("*"):
            if p.is_file():
                try:
                    out[str(p)] = p.stat().st_mtime_ns
                except FileNotFoundError:
                    pass
    except Exception:
        pass
    return out

def publish_once(reason):
    r = subprocess.run([sys.executable, str(HERE / "render.py"), str(REPO_FILE), str(DESK_FILE)],
                       capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        log(f"RENDER FAILED ({reason}): {r.stderr.strip()[:200]}")
        return False
    p = subprocess.run([sys.executable, str(GATE), "publish-standing", "--target", "website",
                        "--approval-id", APPROVAL], capture_output=True, text=True, timeout=120)
    log(f"{reason}: render ok; gate: {p.stdout.strip()[:200]}{p.stderr.strip()[:120]}")
    return p.returncode == 0

def main():
    lock = (HERE / "watch.lock").open("w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        log("another watcher holds the lock; exiting")
        return
    log("watcher started")
    publish_once("startup catch-up")
    known = mtimes()
    while True:
        time.sleep(2)
        cur = mtimes()
        if cur == known:
            continue
        # debounce: wait for 3s of quiet (max 20s) so a burst lands as one snapshot
        deadline = time.time() + 20
        last = cur
        while time.time() < deadline:
            time.sleep(3)
            cur = mtimes()
            if cur == last:
                break
            last = cur
        publish_once("room change")
        known = mtimes()

if __name__ == "__main__":
    main()
