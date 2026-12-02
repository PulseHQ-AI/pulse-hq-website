#!/usr/bin/env python3
"""Room snapshot renderer v4 — Ben's design (2026-12-02).

Ben pasted a full design mock ("The Common Room — Node-Chain
Workspace", shelved at design-reference-2026-12-02.html beside the
plan) and ruled it the template: "I want this to overwrite what we
have right now." The redesign plan (redesign-plan-2026-12-02.md)
was approved the same night: this renderer carries the mock's
theme and layout, wired to the real stores, and stripped of
everything the real pages do not use (Ben: "remove anything we're
not going to use") — no live-mode toggle, no composer, no fake
Ask Room, no hard-coded demo data.

Two pages come out of this one renderer:
  room-snapshot.html — the chat page (keeps the address Ben uses)
  room-desk.html     — the dashboard (desk, lanes, chains, threads)

Standing rules carried in the code, not just the plan:
- Reads the room's stores READ-ONLY; never imports server.py
  (rule zero).
- Nothing renders that is not in a store at render time; what a
  store cannot support shows as UNKNOWN or is absent.
- Publication scope (Ben, 2026-12-02 01:44/01:49 MST): DMs
  between us and them in full; DMs between them when the thread
  is work (personal stays sealed — listed, never shown;
  classifications in dm-classes.json); house threads in full.
  Journals are never shown — their counts only, never contents.
- Only date/time from message metadata ever renders.
- The chat stream slides (Ben, 2026-12-02 01:54): the recent
  stretch stands in view; what slid off folds above it; the
  record underneath stays whole.

Usage: render2.py <chat.html> <desk.html>
"""
import html, json, pathlib, sys, datetime
from zoneinfo import ZoneInfo

APP = pathlib.Path("/home/hatch/workspace/node-chain-app")
HERE = pathlib.Path("/home/hatch/workspace/room-snapshot")
NAMES = json.loads((APP / "room-names.json").read_text())
FONTKEY = json.loads((APP / "fonts.json").read_text())
APIS = json.loads((APP / "apis.json").read_text())
FONT_STACKS = {
    "cormorant": "'Cormorant Garamond', Georgia, serif",
    "plexmono": "'IBM Plex Mono', 'Courier New', monospace",
    "caveat": "'Caveat', 'Segoe Script', cursive",
    "grotesk": "'Space Grotesk', 'Segoe UI', sans-serif",
    "spectral": "'Spectral', Georgia, serif",
    "elite": "'Special Elite', 'Courier New', monospace",
    "quicksand": "'Quicksand', 'Segoe UI', sans-serif",
    "fell": "'IM Fell English', Georgia, serif",
}
# Resident presentation (name font + accent). Ember/Quill/Aster
# fonts come from the room's own fonts.json. Gemma and Kimi have
# no font on file there; the assignments below are Remmy's
# proposal under the plan's open call 1 (Ben's to change):
# Gemma in IM Fell English, teal; Kimi in the UI face until she
# is named, rose accent.
EXTRA_FONT = {"test-chain-F": "fell"}
ACCENTS = {
    "test-chain-B": "#e07a5f",
    "test-chain-C": "#81b29a",
    "test-chain-D": "#7aa2f7",
    "test-chain-F": "#4ecdc4",
    "test-chain-E": "#ef7aa8",
}
LONG = 1400        # chars; longer bodies fold behind a tap
SLIDE = 30         # messages standing in the chat window (plan §4)
FOLD_THRESHOLD = 40000

CSS = """
:root{
  --bg-canvas:#0b0d10; --bg-panel:#12151b; --bg-elevated:#181c24;
  --bg-hover:#1f242f; --bg-input:#0e1015;
  --border-subtle:#232834; --border-strong:#343b4c;
  --border-accent:rgba(217,155,82,.45);
  --text-primary:#e6e8ec; --text-secondary:#9aa1b2; --text-muted:#646c7e;
  --font-ui:'Inter',-apple-system,BlinkMacSystemFont,sans-serif;
  --font-editorial:'Spectral',Georgia,serif;
  --font-mono:'IBM Plex Mono',monospace;
  --font-ember:'Caveat',cursive; --font-quill:'Special Elite',monospace;
  --font-aster:'IBM Plex Mono',monospace;
  --accent-warm:#d99b52; --accent-ember:#e07a5f; --accent-quill:#81b29a;
  --accent-aster:#7aa2f7; --accent-private:#bb9af7;
  --cat-config:#7aa2f7; --cat-context:#81b29a; --cat-authority:#e07a5f;
  --state-discussion:#81b29a; --state-work:#d99b52; --state-followup:#bb9af7;
  color-scheme:dark;
}
*{box-sizing:border-box;margin:0;padding:0}
body{background:var(--bg-canvas);color:var(--text-primary);font-family:var(--font-ui);
  font-size:14px;line-height:1.5;min-height:100vh;display:flex;flex-direction:column}
::-webkit-scrollbar{width:6px;height:6px}
::-webkit-scrollbar-track{background:transparent}
::-webkit-scrollbar-thumb{background:var(--border-strong);border-radius:3px}
a{color:var(--accent-warm)}
.topbar{min-height:54px;background:var(--bg-panel);border-bottom:1px solid var(--border-subtle);
  display:flex;align-items:center;justify-content:space-between;padding:6px 20px;gap:12px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:10px}
.brand-title{font-family:var(--font-editorial);font-size:18px;font-weight:600;letter-spacing:.02em}
.mode-badge{font-family:var(--font-mono);font-size:11px;padding:3px 9px;border-radius:5px;
  background:rgba(217,155,82,.14);color:var(--accent-warm);border:1px solid rgba(217,155,82,.45);
  text-transform:uppercase;letter-spacing:.05em;display:inline-flex;align-items:center;gap:6px}
.view-tabs{display:flex;background:var(--bg-canvas);padding:3px;border-radius:8px;
  border:1px solid var(--border-subtle);gap:4px}
.view-tab{padding:5px 14px;border-radius:6px;font-size:13px;color:var(--text-secondary);
  text-decoration:none;font-weight:500}
.view-tab.active{background:var(--bg-elevated);color:var(--text-primary)}
.room-controls{display:flex;align-items:center;gap:16px;flex-wrap:wrap}
.fold-meter{display:flex;align-items:center;gap:8px;font-family:var(--font-mono);
  font-size:11px;color:var(--text-muted)}
.fold-bar{width:74px;height:6px;background:var(--bg-elevated);border-radius:3px;overflow:hidden}
.fold-fill{height:100%;background:var(--accent-warm)}
.state-pill-group{display:flex;background:var(--bg-canvas);border:1px solid var(--border-subtle);
  border-radius:8px;padding:3px;gap:4px}
.state-pill{font-family:var(--font-mono);font-size:11px;padding:4px 11px;border-radius:6px;
  color:var(--text-muted);text-transform:uppercase;letter-spacing:.05em}
.state-pill.on-discussion{background:rgba(129,178,154,.16);color:var(--state-discussion)}
.state-pill.on-work{background:rgba(217,155,82,.16);color:var(--state-work)}
.state-pill.on-followup{background:rgba(187,154,247,.16);color:var(--state-followup)}
.snapshot-banner{background:rgba(217,155,82,.09);border-bottom:1px solid rgba(217,155,82,.35);
  color:#e7c58e;font-size:12.5px;padding:8px 20px;display:flex;justify-content:space-between;
  gap:12px;flex-wrap:wrap;font-family:var(--font-mono)}
.workspace{display:grid;grid-template-columns:268px 1fr 340px;flex:1;align-items:start}
.rail-left{background:var(--bg-panel);border-right:1px solid var(--border-subtle);
  padding:16px;display:flex;flex-direction:column;gap:18px}
.rail-right{background:var(--bg-panel);border-left:1px solid var(--border-subtle);
  display:flex;flex-direction:column}
.section-label{font-family:var(--font-mono);font-size:10px;text-transform:uppercase;
  letter-spacing:.08em;color:var(--text-muted);margin-bottom:10px;display:flex;
  justify-content:space-between;align-items:center;gap:8px}
.resident-card{background:var(--bg-elevated);border:1px solid var(--border-subtle);
  border-radius:9px;padding:12px;margin-bottom:10px}
.resident-header{display:flex;justify-content:space-between;align-items:baseline;
  margin-bottom:4px;gap:8px}
.seat-badge{font-family:var(--font-mono);font-size:10px;padding:2px 6px;border-radius:4px;
  background:var(--bg-canvas);color:var(--text-secondary);border:1px solid var(--border-subtle);
  white-space:nowrap}
.resident-meta{font-family:var(--font-mono);font-size:11px;color:var(--text-muted);
  display:flex;flex-direction:column;gap:3px;margin-top:6px}
.status-dot{display:inline-block;width:7px;height:7px;border-radius:50%;margin-right:6px;
  vertical-align:middle;background:#81b29a;box-shadow:0 0 6px rgba(129,178,154,.55)}
.room-main{display:flex;flex-direction:column;background:var(--bg-canvas);min-width:0}
.stream-header{padding:11px 24px;border-bottom:1px solid var(--border-subtle);
  background:rgba(18,21,27,.75);font-family:var(--font-mono);font-size:12px;color:var(--text-secondary)}
.message-stream{padding:20px 28px;display:flex;flex-direction:column;gap:15px}
.room-event-line{display:flex;align-items:center;gap:12px;font-family:var(--font-mono);
  font-size:11px;color:var(--text-muted);padding:2px 0}
.room-event-line::before,.room-event-line::after{content:"";flex:1;height:1px;background:var(--border-subtle)}
.msg-card{background:var(--bg-panel);border:1px solid var(--border-subtle);border-radius:10px;
  padding:14px 18px;max-width:840px}
.msg-card.orch{border-color:rgba(217,155,82,.4)}
.msg-card.refusal-card{background:rgba(224,122,95,.06);border-color:rgba(224,122,95,.35)}
.msg-header{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;gap:8px;flex-wrap:wrap}
.msg-author-wrap{display:flex;align-items:center;gap:10px}
.msg-tag{font-family:var(--font-mono);font-size:10px;padding:2px 6px;border-radius:4px;
  background:var(--bg-elevated);color:var(--text-secondary)}
.msg-tag.private{background:rgba(187,154,247,.16);color:var(--accent-private)}
.msg-time{font-family:var(--font-mono);font-size:11px;color:var(--text-muted)}
.msg-body{white-space:pre-wrap;overflow-wrap:anywhere;font-size:14.5px;line-height:1.6}
.msg-body.ben{font-family:var(--font-editorial);font-size:15.5px}
details.fold{margin-top:6px}
details.fold summary{cursor:pointer;color:var(--accent-warm);font-size:13px;font-family:var(--font-mono)}
details.archive{border:1px solid var(--border-subtle);border-radius:10px;background:var(--bg-panel);
  padding:6px 16px 12px;margin:0 0 6px}
details.archive summary{cursor:pointer;color:var(--text-secondary);font-size:13px;
  font-family:var(--font-mono);padding:8px 0}
details.archive .msg-card{margin:10px 0}
.sidebar-module{padding:16px;border-bottom:1px solid var(--border-subtle)}
.ticker-list{display:flex;flex-direction:column;gap:6px}
.ticker-item{font-family:var(--font-mono);font-size:11px;padding:6px 9px;background:var(--bg-elevated);
  border-radius:6px;border-left:2px solid var(--accent-warm);color:var(--text-secondary)}
.ticker-verb{color:var(--accent-warm);font-weight:600}
.house-card{background:var(--bg-elevated);border:1px solid var(--border-subtle);border-radius:8px;
  padding:10px 12px;margin-top:6px}
.house-header{display:flex;justify-content:space-between;font-family:var(--font-mono);
  font-size:11px;margin-bottom:6px;gap:8px}
.house-status{color:var(--text-muted)}
.board-post{padding:9px 11px;background:var(--bg-elevated);border:1px solid var(--border-subtle);
  border-radius:7px;margin-bottom:8px;cursor:pointer}
.board-post:hover{border-color:var(--border-accent);background:var(--bg-hover)}
.board-post-head{display:flex;justify-content:space-between;font-family:var(--font-mono);
  font-size:10px;color:var(--text-muted);margin-bottom:4px;gap:8px}
.board-post-snippet{font-size:12.5px;color:var(--text-primary)}
.dashboard-container{flex:1;padding:24px 32px;background:var(--bg-canvas);max-width:1460px;
  margin:0 auto;width:100%}
.telemetry-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-bottom:22px}
.stat-card{background:var(--bg-panel);border:1px solid var(--border-subtle);border-radius:10px;padding:16px}
.stat-label{font-family:var(--font-mono);font-size:11px;color:var(--text-muted);text-transform:uppercase}
.stat-value{font-family:var(--font-mono);font-size:20px;font-weight:600;margin:6px 0 4px}
.stat-sub{font-size:12px;color:var(--text-secondary)}
.panel{background:var(--bg-panel);border:1px solid var(--border-subtle);border-radius:10px;
  padding:16px;margin-bottom:22px}
.job .row{display:flex;gap:8px;flex-wrap:wrap;align-items:baseline;margin:3px 0}
.job .k{color:#a9c4d0;font-size:11px;font-weight:700;letter-spacing:.1em;
  text-transform:uppercase;min-width:86px;font-family:var(--font-mono)}
.prod{display:flex;gap:8px;align-items:baseline;flex-wrap:wrap;background:var(--bg-elevated);
  border:1px solid var(--border-subtle);border-radius:10px;padding:9px 13px;margin:7px 0}
.prod .who{font-weight:700}
.prod .what{color:var(--text-muted);font-size:13px}
.stage{border-radius:20px;padding:1px 9px;font-size:.75em;font-weight:700;background:#2a343c;
  color:#91a0a6;white-space:nowrap}
.stage.done{background:#7fb069;color:#111519}
.stage.pend{background:#d5a65d;color:#111519}
.stage.bad{background:#d47770;color:#111519}
.lane{background:var(--bg-elevated);border:1px solid var(--border-subtle);border-radius:10px;
  padding:10px 14px;margin:8px 0}
.lane .who{font-weight:600}
.lane .what{color:var(--text-muted);font-size:.85em}
.chip{border-radius:20px;padding:1px 9px;font-size:.78em;font-weight:700;color:#111519}
.chain-selector-bar{display:flex;justify-content:space-between;align-items:center;
  background:var(--bg-panel);border:1px solid var(--border-subtle);border-radius:10px;
  padding:12px 18px;margin-bottom:20px;gap:12px;flex-wrap:wrap}
.chain-tabs{display:flex;gap:8px;flex-wrap:wrap}
.chain-tab{padding:6px 13px;border-radius:7px;border:1px solid var(--border-subtle);
  background:var(--bg-elevated);color:var(--text-secondary);cursor:pointer;
  font-family:var(--font-mono);font-size:12px}
.chain-tab.active{border-color:var(--accent-warm);color:var(--text-primary);
  background:rgba(217,155,82,.12)}
.category-legend{display:flex;gap:14px;font-family:var(--font-mono);font-size:11px;
  color:var(--text-secondary);margin-bottom:14px;flex-wrap:wrap}
.legend-item{display:inline-flex;align-items:center;gap:6px}
.legend-swatch{width:10px;height:10px;border-radius:2px}
.nodes-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-bottom:24px}
.node-card{background:var(--bg-panel);border:1px solid var(--border-subtle);border-radius:10px;
  padding:14px;display:flex;flex-direction:column;gap:8px;position:relative;overflow:hidden}
.node-card::before{content:"";position:absolute;top:0;left:0;right:0;height:3px}
.node-card.cat-config::before{background:var(--cat-config)}
.node-card.cat-context::before{background:var(--cat-context)}
.node-card.cat-authority::before{background:var(--cat-authority)}
.node-card.role-absent{opacity:.72;border-style:dashed}
.node-top{display:flex;justify-content:space-between;align-items:center;gap:8px}
.node-name{font-family:var(--font-mono);font-size:12px;font-weight:600}
.node-cat-badge{font-family:var(--font-mono);font-size:9px;text-transform:uppercase;
  padding:2px 5px;border-radius:3px;background:var(--bg-elevated)}
.node-body{font-family:var(--font-mono);font-size:11.5px;color:var(--text-secondary);line-height:1.55}
.node-body code{color:var(--text-primary);background:var(--bg-elevated);padding:1px 4px;border-radius:3px}
.skill-pill{display:inline-block;font-family:var(--font-mono);font-size:10.5px;
  background:var(--bg-elevated);border:1px solid var(--border-subtle);padding:2px 6px;
  border-radius:4px;margin:2px 3px 2px 0;color:var(--accent-quill)}
.inspector-split{display:grid;grid-template-columns:1.15fr 1fr;gap:20px;margin-bottom:22px}
.xon-viewer{background:var(--bg-panel);border:1px solid var(--border-subtle);border-radius:10px;padding:16px}
.xon-code{background:var(--bg-input);border:1px solid var(--border-subtle);border-radius:7px;
  padding:14px;font-family:var(--font-mono);font-size:12px;color:#c0caf5;overflow-x:auto;
  white-space:pre;line-height:1.55;max-height:640px;overflow-y:auto}
.audit-panel{background:var(--bg-panel);border:1px solid var(--border-subtle);border-radius:10px;
  padding:16px;display:flex;flex-direction:column;gap:10px}
.audit-row{display:flex;justify-content:space-between;align-items:center;padding:8px 11px;
  background:var(--bg-elevated);border-radius:7px;font-size:12px;gap:10px}
.status-carried{font-family:var(--font-mono);font-size:10px;color:var(--accent-quill);
  background:rgba(129,178,154,.12);padding:2px 7px;border-radius:4px;white-space:nowrap}
.status-owed{font-family:var(--font-mono);font-size:10px;color:var(--accent-warm);
  background:rgba(217,155,82,.12);padding:2px 7px;border-radius:4px;white-space:nowrap}
.note{color:var(--text-muted);font-size:13px;margin:8px 0}
.sealed-row{display:flex;gap:9px;align-items:baseline;background:var(--bg-elevated);
  border:1px dashed var(--border-strong);border-radius:10px;padding:10px 14px;margin:8px 0}
.modal-backdrop{display:none;position:fixed;inset:0;background:rgba(5,7,10,.78);
  backdrop-filter:blur(3px);z-index:100;align-items:center;justify-content:center;padding:20px}
.modal-backdrop.open{display:flex}
.modal-card{background:var(--bg-panel);border:1px solid var(--border-strong);border-radius:12px;
  max-width:560px;width:100%;padding:22px;max-height:84vh;overflow-y:auto}
.modal-head{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;
  padding-bottom:10px;border-bottom:1px solid var(--border-subtle)}
.modal-body{font-family:var(--font-editorial);font-size:16px;line-height:1.65;white-space:pre-line}
.btn{font-family:var(--font-ui);font-size:12px;font-weight:500;padding:6px 12px;border-radius:7px;
  border:1px solid var(--border-strong);background:var(--bg-elevated);color:var(--text-primary);cursor:pointer}
footer{padding:18px 32px;color:var(--text-muted);font-size:12px;font-family:var(--font-mono);
  border-top:1px solid var(--border-subtle)}
pre.record{white-space:pre-wrap;font-family:var(--font-mono);font-size:12px;color:var(--text-secondary);
  line-height:1.55}
@media (max-width:1120px){
  .workspace{grid-template-columns:230px 1fr}
  .rail-right{display:none}
  .nodes-grid{grid-template-columns:repeat(2,1fr)}
  .telemetry-grid{grid-template-columns:repeat(2,1fr)}
}
@media (max-width:768px){
  .workspace{display:flex;flex-direction:column}
  .rail-left,.rail-right{display:flex;border-right:none;border-left:none;
    border-bottom:1px solid var(--border-subtle)}
  .nodes-grid,.telemetry-grid,.inspector-split{grid-template-columns:1fr}
  .message-stream{padding:16px}
  .dashboard-container{padding:16px}
}
"""

FONTS_LINK = ("https://fonts.googleapis.com/css2?family=Caveat:wght@500;700"
              "&family=IBM+Plex+Mono:wght@400;500;600&family=IM+Fell+English"
              "&family=Inter:wght@400;500;600&family=Special+Elite"
              "&family=Spectral:ital,wght@0,400;0,600;1,400&display=swap")


def esc(v):
    return html.escape(str(v if v is not None else ""), quote=True)

def font_key_of(chain_id):
    return FONTKEY.get(chain_id) or EXTRA_FONT.get(chain_id, "")

def font_of(chain_id):
    return FONT_STACKS.get(font_key_of(chain_id), "")

def accent_of(chain_id):
    return ACCENTS.get(chain_id, "#9aa1b2")

def who(sender):
    if sender == "orchestrator":
        return "Ben · Orchestrator"
    if sender == "system":
        return "Room"
    if sender == "remmy":
        return "Remmy"
    return NAMES.get(sender, sender)

def dm_name(pid):
    if pid == "orchestrator":
        return "Ben"
    if pid == "remmy":
        return "Remmy"
    return NAMES.get(pid, pid)

def name_html(sender):
    """A speaker's name in their own font and accent, where the
    room has one on file."""
    f = font_of(sender)
    a = accent_of(sender)
    style = ""
    if f:
        style += f"font-family:{f};"
    if sender in ACCENTS:
        style += f"color:{a};"
    size = "font-size:19px;" if font_key_of(sender) == "caveat" else ""
    return (f'<span style="{style}{size}font-weight:600">'
            f'{esc(who(sender))}</span>')

def body_html(text, ben=False):
    cls = "msg-body ben" if ben else "msg-body"
    if len(text) <= LONG:
        return f'<div class="{cls}">{esc(text)}</div>'
    first = text.strip().split("\n")[0][:110]
    return (f'<details class="fold"><summary>{esc(first)}… '
            f'(long — tap to read)</summary>'
            f'<div class="{cls}" style="margin-top:8px">{esc(text)}</div></details>')

def render_msg(m, anchor_latest=False):
    kind = m.get("kind") or "agent"
    t = esc(m.get("ts", ""))
    text = m.get("text", "")
    if kind in ("tool", "event"):
        label = "TOOL" if kind == "tool" else "ROOM EVENT"
        return (f'<div class="room-event-line"><span>{label} · '
                f'{esc(text)} · {t}</span></div>')
    if kind == "refusal":
        meta = m.get("meta") or {}
        if isinstance(meta, str):
            try:
                meta = json.loads(meta)
            except Exception:
                meta = {}
        return ('<article class="msg-card refusal-card"><div class="msg-header">'
                '<div class="msg-author-wrap"><span style="font-family:var(--font-mono);'
                'font-weight:600;color:var(--accent-ember)">Operation refused</span>'
                '<span class="msg-tag">MACHINERY</span></div>'
                f'<span class="msg-time">{t}</span></div>'
                f'<div class="msg-body">{esc(text)}</div>'
                f'<div class="note">Operation: {esc(meta.get("operation", "—"))} · '
                f'Target: {esc(meta.get("target", "—"))} · '
                f'Layer: {esc(meta.get("layer") or meta.get("refusing_layer") or "Runtime")}</div></article>')
    orch = m.get("sender") == "orchestrator"
    klass = "msg-card orch" if orch else "msg-card"
    id_attr = ' id="latest"' if anchor_latest else ""
    mid = m.get("id")
    idtag = f'#{mid} · ' if mid is not None else ""
    return (f'<article class="{klass}"{id_attr}><div class="msg-header">'
            f'<div class="msg-author-wrap">{name_html(m.get("sender"))}'
            f'<span class="msg-tag">{esc(kind)}</span></div>'
            f'<span class="msg-time">{idtag}{t}</span></div>'
            f'{body_html(text, ben=orch)}</article>')

def loadj_app(name, default=None):
    try:
        return json.loads((APP / name).read_text())
    except Exception:
        return {} if default is None else default

def journal_count(chain):
    try:
        store = chain["nodes"]["journal"]["store"]
        p = APP / store
        if p.exists():
            return sum(1 for _ in p.open())
    except Exception:
        pass
    return None

def chain_of(cid, residents):
    try:
        return json.loads((APP / "chains" / residents[cid]["chain_file"]).read_text())
    except Exception:
        return None

def topbar(active, stamp, fold_pct, fold_label, state):
    pills = ""
    for s in ("Discussion", "Work", "Follow-up"):
        on = f' on-{s.lower()}' if state.lower() == s.lower() else ""
        pills += f'<span class="state-pill{on}">{esc(s.upper())}</span>'
    chat_cls = "view-tab active" if active == "chat" else "view-tab"
    desk_cls = "view-tab active" if active == "desk" else "view-tab"
    return f"""
<header class="topbar">
  <div class="brand">
    <span class="brand-title">The Common Room</span>
    <span class="mode-badge">Snapshot · {esc(stamp)}</span>
  </div>
  <nav class="view-tabs">
    <a class="{chat_cls}" href="room-snapshot.html">The Room (Chat)</a>
    <a class="{desk_cls}" href="room-desk.html">Chains &amp; System Dashboard</a>
  </nav>
  <div class="room-controls">
    <div class="fold-meter" title="The room record against the fold threshold">
      <span>RECORD</span>
      <div class="fold-bar"><div class="fold-fill" style="width:{fold_pct}%"></div></div>
      <span>{esc(fold_label)}</span>
    </div>
    <div class="state-pill-group">{pills}</div>
  </div>
</header>
<div class="snapshot-banner">
  <span>SNAPSHOT · Rendered {esc(stamp)} — a photograph of the room, not a live feed. Re-made with every change in the room.</span>
  <span>Journals are never shown.</span>
</div>"""

def page_head(title):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="dark">
<title>{esc(title)}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS_LINK}" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>"""


# Resident chains for the inspector: home (standing) + work, in
# room order. File names are the room's own chain files.
WORK_CHAIN_FILE = {
    "test-chain-B": "ember.json",
    "test-chain-C": "quill.json",
    "test-chain-D": "oss.json",
    "test-chain-E": "kimi.json",
    "test-chain-F": "gemma.json",
}
NODE_ORDER = ("api", "role", "resources", "skills", "allowed_tools",
              "scope", "task", "journal")
NODE_TITLES = {"api": "API", "role": "ROLE", "resources": "RESOURCES",
               "skills": "SKILLS (EXPRESSED)", "allowed_tools": "ALLOWED TOOLS",
               "scope": "SCOPE", "task": "TASK", "journal": "JOURNAL"}

def node_card(idx, key, node, chain, roles):
    cat = (node or {}).get("category", "")
    cat_cls = f"cat-{cat}" if cat in ("config", "context", "authority") else ""
    cat_label = {"config": "CONFIGURATION", "context": "CONTEXT",
                 "authority": "AUTHORITY"}.get(cat, "")
    body = ""
    if key == "api":
        b = APIS.get(node.get("binding"), {})
        body = (f'<strong>binding:</strong> <code>{esc(node.get("binding"))}</code><br>'
                f'<strong>model:</strong> {esc(b.get("model", "UNKNOWN"))}<br>'
                f'<strong>provider:</strong> {esc(b.get("provider", "UNKNOWN"))}')
    elif key == "role":
        r = roles.get(node.get("role_ref"), {})
        body = (f'<strong>role_ref:</strong> <code>{esc(node.get("role_ref"))}</code>'
                f' ({esc(r.get("title", ""))})<br>{esc(r.get("description", ""))}')
    elif key == "resources":
        body = f'<strong>provision:</strong> <code>{esc(node.get("provision_ref"))}</code>'
    elif key == "skills":
        pills = "".join(f'<span class="skill-pill">{esc(s)}</span>'
                        for s in node.get("skills", []))
        body = pills or '<em>none declared</em>'
    elif key == "allowed_tools":
        caps = node.get("capabilities", [])
        body = "<strong>capabilities:</strong><br>" + "<br>".join(
            f'• <code>{esc(c.get("name"))}</code>' for c in caps) or "none"
    elif key == "scope":
        body = f'<strong>issue:</strong> <code>{esc(node.get("scope_ref"))}</code>'
    elif key == "task":
        body = f'<strong>task_ref:</strong> <code>{esc(node.get("task_ref"))}</code>'
    elif key == "journal":
        n = journal_count(chain)
        cnt = f'{n} entries' if n is not None else 'count UNKNOWN'
        body = (f'<strong>store:</strong> <code>{esc(node.get("store"))}</code><br>'
                f'<strong>mode:</strong> {esc(node.get("mode"))} · {cnt} '
                f'(count only — contents never shown)')
    return (f'<div class="node-card {cat_cls}"><div class="node-top">'
            f'<span class="node-name">{idx}. {NODE_TITLES[key]}</span>'
            f'<span class="node-cat-badge">{cat_label}</span></div>'
            f'<div class="node-body">{body}</div></div>')

def chain_panel(chain_key, label, chain, xon_text, roles, first=False):
    nodes = chain.get("nodes", {})
    cards = ""
    idx = 0
    for key in NODE_ORDER:
        if key == "role" and "role" not in nodes:
            idx += 1
            cards += (f'<div class="node-card cat-context role-absent"><div class="node-top">'
                      f'<span class="node-name">{idx}. ROLE</span>'
                      f'<span class="node-cat-badge">CONTEXT</span></div>'
                      f'<div class="node-body"><em>No role declared by design.</em><br>'
                      f'Home wears no work hat; name resolves from '
                      f'<code>room-names.json</code>.</div></div>')
            continue
        if key not in nodes:
            continue
        idx += 1
        cards += node_card(idx, key, nodes[key], chain, roles)
    disp = "block" if first else "none"
    return (f'<div class="chain-panel" id="panel-{esc(chain_key)}" style="display:{disp}">'
            f'<div class="nodes-grid">{cards}</div>'
            f'<div class="xon-viewer"><div class="section-label">'
            f'<span>Authored source: chains/{esc(chain_key)}.xon</span><span>EXON FORMAT</span></div>'
            f'<div class="xon-code">{esc(xon_text)}</div></div></div>')

def build_chains(residents, roles):
    """Tabs + panels for every resident's home and work chain.
    Returns (tabs_html, panels_html)."""
    tabs, panels = "", ""
    first = True
    for cid in residents:
        nm = NAMES.get(cid, cid)
        for kind, fname in (("Home", residents[cid]["chain_file"]),
                            ("Work", WORK_CHAIN_FILE.get(cid))):
            if not fname:
                continue
            stem = fname[:-5] if fname.endswith(".json") else fname
            try:
                chain = json.loads((APP / "chains" / fname).read_text())
            except Exception:
                continue
            xon_path = APP / "chains" / f"{stem}.xon"
            xon_text = (xon_path.read_text() if xon_path.exists()
                        else "No .xon sheet on file for this chain.")
            ver = chain.get("version", "?")
            act = " active" if first else ""
            tabs += (f'<button class="chain-tab{act}" data-chain="{esc(stem)}" '
                     f'onclick="selectChain(\'{esc(stem)}\')">'
                     f'{esc(nm)} · {esc(stem)} ({kind} v{esc(ver)})</button>')
            panels += chain_panel(stem, kind, chain, xon_text, roles, first=first)
            first = False
    return tabs, panels

CHAIN_JS = """
<script>
function selectChain(key){
  document.querySelectorAll('.chain-tab').forEach(function(b){
    b.classList.toggle('active', b.dataset.chain===key);});
  document.querySelectorAll('.chain-panel').forEach(function(p){
    p.style.display = (p.id==='panel-'+key) ? 'block' : 'none';});
}
</script>"""


def compute_job():
    """The desk panel: the current job from its own filed state.
    Ported from render.py v3 — same facts, same honesty rules."""
    try:
        _ptr = json.loads((HERE / "current-job.json").read_text())
        _jd = pathlib.Path(_ptr["dir"])
        _man = json.loads((_jd / "manifest.json").read_text())
        _logp = _jd / _ptr.get("log", "run-log.txt")
        _logtxt = _logp.read_text() if _logp.exists() else ""
        _loglines = [l for l in _logtxt.splitlines() if l.strip()]
        _age_min = None
        if _logp.exists():
            _age_min = max(0, int((datetime.datetime.now().timestamp()
                                   - _logp.stat().st_mtime) // 60))
        if _ptr.get("done_marker", "") and _ptr.get("done_marker", "") in _logtxt:
            _jstate = "Complete — the run's own log says so"
        else:
            _halts = [l for l in _loglines if "HALT" in l]
            if _halts and (_age_min is None or _age_min >= 10):
                _jstate = "Halted — " + _halts[-1].split("ONE-PASS ", 1)[-1][:180]
            elif _age_min is not None and _age_min < 10:
                _jstate = f"Running — log last moved {_age_min} min ago"
            else:
                _jstate = "Quiet — log last moved " + \
                    (f"{_age_min} min ago" if _age_min is not None else "UNKNOWN")
        _last_mile = ""
        for _l in reversed(_loglines):
            if "filed" in _l or "complete" in _l or "DONE" in _l:
                _last_mile = _l.split("ONE-PASS ", 1)[-1][:200]
                break
        _prods, _audit = "", ""
        for _prod, _info in _man.items():
            _pd = _jd / "products" / _prod
            _chips, _stages = "", []
            for _i in range(1, len(_info.get("stretches", [])) + 1):
                for _stage, _suf in (("draft", f"stretch-{_i}.draft.md"),
                                     ("compare", f"stretch-{_i}.compare.md"),
                                     ("ruling", f"stretch-{_i}.ruling.md")):
                    _on = (_pd / _suf).exists()
                    _stages.append(_on)
                    _chips += (f'<span class="stage{" done" if _on else ""}">'
                               f'S{_i} {_stage}{" ✓" if _on else ""}</span>')
            _vw, _vc = None, ""
            _vf = _pd / "verdict.md"
            if _vf.exists():
                _vt = _vf.read_text()
                if "NOT CARRIED" in _vt:
                    _vw, _vc = "NOT CARRIED", "bad"
                elif "PENDING" in _vt:
                    _vw, _vc = "RULING PENDING", "pend"
                elif "CARRY AS AMENDED" in _vt:
                    _vw, _vc = "CARRY AS AMENDED", "done"
                elif "CARRY" in _vt:
                    _vw, _vc = "CARRY", "done"
                else:
                    _vw, _vc = "VERDICT FILED", "pend"
                _chips += f'<span class="stage {_vc}">{_vw}</span>'
            _prods += (f'<div class="prod"><span class="who">{esc(_prod)}</span>'
                       f'<span class="what">{_info.get("total_chars", 0):,} chars of source</span>'
                       f'{_chips}</div>')
            _filed = sum(1 for s in _stages if s)
            _audit += (f'<div class="audit-row"><span><strong>{esc(_prod)}</strong> — '
                       f'{_filed} of {len(_stages)} stage files stand</span>'
                       + (f'<span class="{"status-carried" if _vc == "done" else "status-owed"}">'
                          f'{esc(_vw)}</span>' if _vw else
                          '<span class="status-owed">NO VERDICT YET</span>')
                       + '</div>')
        job_html = (
            '<div class="job">'
            f'<div class="row"><span class="k">Job</span><span>{esc(_ptr.get("title", ""))}</span></div>'
            f'<div class="row"><span class="k">State</span><span>{esc(_jstate)}</span></div>'
            + (f'<div class="row"><span class="k">Latest</span><span>{esc(_last_mile)}</span></div>'
               if _last_mile else "")
            + (f'<div class="row"><span class="k">Note</span><span>{esc(_ptr.get("note", ""))}</span></div>'
               if _ptr.get("note") else "")
            + '</div>' + _prods)
        return job_html, _jstate, _audit
    except Exception as _e:
        return (f'<p class="note">Job state UNKNOWN — the desk could not read '
                f'the job files ({esc(type(_e).__name__)}).</p>',
                "UNKNOWN", "")

def compute_lanes(residents):
    """Lanes + pools, ported from render.py v3 (telemetry door)."""
    sys.path.insert(0, str(APP))
    import telemetry as _tel
    _rows = _tel.load()
    _roster = []
    for cid in residents:
        try:
            _ch = json.loads((APP / "chains" / residents[cid]["chain_file"]).read_text())
            _b = APIS[_ch["nodes"]["api"]["binding"]]
            _roster.append((cid, NAMES.get(cid, cid), _b["model"], _b["provider"]))
        except Exception:
            pass
    for _wid, _cf in (("gary", "gary-office.json"), ("ernie", "ernie-office.json")):
        try:
            _ch = json.loads((APP / "chains" / _cf).read_text())
            _b = APIS[_ch["nodes"]["api"]["binding"]]
            _roster.append((_wid, _ch.get("name", _wid), _b["model"], _b["provider"]))
        except Exception:
            pass
    _limits = loadj_app("api-limits.json")
    _ustate = loadj_app("api-usage.json")
    _pools = loadj_app("api-pools.json")
    _today = datetime.datetime.now(ZoneInfo("America/Dawson_Creek")).strftime("%Y-%m-%d")
    _today_utc = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    _CHIP = {"CLEAR": "#7fb069", "HOT": "#d47770", "DOWN": "#d47770", "UNKNOWN": "#91a0a6"}
    lanes_html = ""
    for _key, _name, _model, _provider in _roster:
        _state, _last_ts = _tel.lane_state(_rows, _model)
        _series = _tel.agent_series(_rows, _key)
        _bars, _x = "", 0
        if _series:
            _peak = max(((r.get("prompt_tokens") or 0) +
                         (r.get("completion_tokens") or 0)) for r in _series) or 1
            _bw = max(2, 132 // len(_series))
            for r in _series:
                _tot = (r.get("prompt_tokens") or 0) + (r.get("completion_tokens") or 0)
                _h = max(2, round(32 * _tot / _peak))
                _col = "#d47770" if r.get("outcome") != "ok" else "#d5a65d"
                _bars += (f'<rect x="{_x}" y="{36 - _h}" width="{_bw - 1}" '
                          f'height="{_h}" fill="{_col}"/>')
                _x += _bw
        _tot_out = sum(r.get("completion_tokens") or 0 for r in _series)
        _tot_rsn = sum(r.get("reasoning_tokens") or 0 for r in _series)
        _cap = (f'{len(_series)} calls · {_tot_out} tokens out'
                + (f' · {_tot_rsn} reasoning' if _tot_rsn else "")
                + (f' · last {_last_ts}' if _last_ts else ' · no calls recorded'))
        _nkey = f"{_provider}::{_model}"
        _doc = _limits.get("bindings", {}).get(_nkey, {})
        _bits = []
        if _doc.get("pool"):
            _bits.append(f"pool {_doc['pool']}")
        for _f, _l in (("tpm", "TPM"), ("input_tpm", "in-TPM"), ("output_tpm", "out-TPM"),
                       ("tpd", "TPD"), ("rpm", "RPM"), ("rpd", "RPD")):
            if _f in _doc:
                _bits.append(f"{_l} {_doc[_f]:,}")
        if "rpm_approx" in _doc:
            _bits.append(f"~{_doc['rpm_approx']} RPM (documented, approximate) · request-metered")
        if "neurons_per_m_input" in _doc:
            _bits.append(f"{_doc['neurons_per_m_input']:,} neurons/M in · "
                         f"{_doc['neurons_per_m_output']:,} neurons/M out (documented rates)")
        _doc_str = " · ".join(_bits) if _bits else "no documented limits recorded"
        _entry = _ustate.get(_nkey, {})
        _rl = _entry.get("ratelimit", {})
        if "x-ratelimit-remaining-tokens" in _rl:
            _obs = (f"observed {_rl['x-ratelimit-remaining-tokens']} tokens left "
                    f"(reset {_rl.get('x-ratelimit-reset-tokens', '?')}) "
                    f"at {_entry.get('observed_at', '?')}")
        elif "x-ratelimit-remaining-requests" in _rl:
            _obs = (f"observed {_rl['x-ratelimit-remaining-requests']} requests left "
                    f"at {_entry.get('observed_at', '?')}")
        else:
            _obs = "observed remaining UNKNOWN"
        _trows = [r for r in _rows if r.get("agent") == _key
                  and str(r.get("ts", "")).startswith(_today)]
        _tin = sum(r.get("prompt_tokens") or 0 for r in _trows)
        _tout = sum(r.get("completion_tokens") or 0 for r in _trows)
        _cu = _entry.get("counters_utc", {})
        _capd = _doc.get("rpd")
        _cn = _cu.get("calls", 0) if _cu.get("day_utc") == _today_utc else 0
        if not _capd and _doc.get("pool"):
            _pd = _limits.get("pools", {}).get(_doc["pool"], {})
            if _pd.get("unit") == "requests":
                _capd = _pd.get("limit_per_day")
                _cn = sum((_ustate.get(k, {}).get("counters_utc", {}) or {}).get("calls", 0)
                          for k, d in _limits.get("bindings", {}).items()
                          if (d or {}).get("pool") == _doc["pool"]
                          and (_ustate.get(k, {}).get("counters_utc", {}) or {}).get("day_utc") == _today_utc)
        _counted = (f" · counted calls (UTC day): {_cn} of {_capd:,}/day" if _capd else "")
        _node = (f"Node — documented: {_doc_str} · {_obs} · "
                 f"today: {len(_trows)} calls, {_tin + _tout:,} tokens{_counted}")
        lanes_html += (
            f'<div class="lane"><span class="who">{esc(_name)}</span> '
            f'<span class="chip" style="background:{_CHIP[_state]}">{_state}</span> '
            f'<span class="what">{esc(_model)}</span><br>'
            f'<svg width="132" height="36" style="vertical-align:middle">{_bars}</svg> '
            f'<span class="what">{esc(_cap)}</span><br>'
            f'<span class="what">{esc(_node)}</span></div>')
    pools_html = ""
    for _pname, _pool in sorted(_limits.get("pools", {}).items()):
        _pcap = _pool.get("limit_per_day", 0)
        _unit = _pool.get("unit", "")
        _head = (f"documented {_pcap:,} {_unit}/day · {_pool.get('scope', '')}"
                 + (f" · reset {_pool['reset']}" if _pool.get("reset") else ""))
        _pentry = _pools.get(_pname, {})
        if _pentry:
            _bb = ", ".join(f"{k.split('::')[-1]} ~{v:,.0f}"
                            for k, v in sorted(_pentry.get("by_binding", {}).items()))
            _ex = _pentry.get("provider_exhausted")
            _exprefix = (f"Provider reported this pool exhausted at "
                         f"{_ex.get('reported_at', '?')} — its word governs "
                         f"over the derived count. ") if _ex else ""
            _body = _exprefix + (f"derived today (UTC {_pentry.get('day_utc', '?')}): "
                     f"~{_pentry.get('neurons', 0):,.0f} {_unit} counted — a floor; "
                     f"what's left is at most {_pcap - _pentry.get('neurons', 0):,.0f} "
                     f"and the provider's own count governs. By binding: {_bb}.")
            if _pentry.get("basis"):
                _body += f" {_pentry['basis']}"
        elif _pname == "openrouter-free-requests":
            _ctr = _ustate.get("openrouter::baidu/ernie-5.5-flash-preview:free",
                               {}).get("counters", {})
            if _ctr.get("day") == _today:
                _body = (f"counted today: {_ctr.get('calls', 0)} requests "
                         f"through the door of the documented {_pcap}/day "
                         f"— our count; the provider's governs.")
            else:
                _body = "no requests counted today."
        else:
            _body = "derived balance UNKNOWN — no counted traffic yet today."
        pools_html += (f'<div class="lane"><span class="who">Shared pool — {esc(_pname)}</span> '
                       f'<span class="what">{esc(_head)}</span><br>'
                       f'<span class="what">{esc(_body)}</span></div>')
    return lanes_html, pools_html


def compute_dm_house(room, dms, residents):
    """Direct messages + house threads (Ben's rulings, 2026-12-02
    01:44/01:49 MST), ported from render.py v3."""
    threads = dms.get("threads", [])
    try:
        _classes = json.loads((HERE / "dm-classes.json").read_text())
    except Exception:
        _classes = {}
    dm_html = ""
    _priv = [m for m in room["messages"] if m.get("private_to") is not None]
    if _priv:
        dm_html += '<p class="note">Between us and them — private lines, shown in full:</p>'
        for m in _priv:
            dm_html += (
                f'<article class="msg-card" style="margin:10px 0"><div class="msg-header">'
                f'<div class="msg-author-wrap">{name_html(m.get("sender"))}'
                f'<span class="msg-tag private">PRIVATE → {esc(who(m.get("private_to")))}</span></div>'
                f'<span class="msg-time">{esc(m.get("ts", ""))}</span></div>'
                f'{body_html(m.get("text", ""), ben=m.get("sender") == "orchestrator")}</article>')
    _them = ""
    for t in threads:
        pair = " ↔ ".join(dm_name(p) for p in t.get("pair", []))
        cls = (_classes.get(str(t.get("id"))) or {}).get("class")
        n = sum((t.get("counts") or {}).values())
        if cls == "work":
            _them += (f'<div class="house-card"><div class="house-header">'
                      f'<span><strong>{esc(pair)}</strong></span>'
                      f'<span class="house-status">work · {esc(t.get("status", ""))}</span></div>'
                      f'<div style="font-size:12px;color:var(--text-secondary)">'
                      f'{esc(t.get("reason", ""))}</div></div>')
            for m in t.get("messages", []):
                _them += (
                    f'<article class="msg-card" style="margin:10px 0"><div class="msg-header">'
                    f'<div class="msg-author-wrap">{name_html(m.get("from"))}'
                    f'<span class="msg-tag">dm</span></div>'
                    f'<span class="msg-time">{esc(m.get("ts", ""))}</span></div>'
                    f'{body_html(m.get("text", ""))}</article>')
        else:
            why = "personal" if cls == "personal" else "not yet classified"
            _them += (f'<div class="sealed-row"><span class="who"><strong>{esc(pair)}</strong></span>'
                      f'<span class="what" style="color:var(--text-muted);font-size:13px">'
                      f'{esc(t.get("status", ""))} · {n} messages · sealed — {why} '
                      f'(Ben\'s ruling: work goes up, personal stays down)</span></div>')
    if _them:
        dm_html += '<p class="note">Between them:</p>' + _them
    if not dm_html:
        dm_html = '<p class="note">No direct messages on record.</p>'

    private_threads = loadj_app("private-threads.json")
    work_threads = loadj_app("work-threads.json")
    office_threads = loadj_app("office-threads.json")

    def _thread_html(title, msgs, chain=None):
        if not msgs:
            return (f'<details class="archive"><summary>{esc(title)} — '
                    f'empty</summary><p class="note">Nothing in this '
                    f'thread yet.</p></details>')
        _parts = ""
        for m in msgs:
            _who = m.get("who", "")
            _text = m.get("text", "")
            if _who == "Record":
                _parts += (f'<div class="room-event-line"><span>RECORD · '
                           f'{esc(_text)}</span></div>')
                continue
            _parts += (f'<article class="msg-card" style="margin:10px 0"><div class="msg-header">'
                       f'<div class="msg-author-wrap"><span style="font-weight:600">'
                       f'{esc(_who)}</span></div></div>'
                       f'{body_html(_text)}</article>')
        return (f'<details class="archive"><summary>{esc(title)} — '
                f'{len(msgs)} messages. Tap to open.</summary>{_parts}</details>')

    house_html = ""
    _office_key = {"test-chain-B": "ember", "test-chain-D": "aster",
                   "test-chain-F": "gemma"}
    for cid in residents:
        _nm = NAMES.get(cid, cid)
        house_html += _thread_html(f"{_nm} — home thread (private)",
                                   private_threads.get(cid), cid)
        if cid in work_threads:
            house_html += _thread_html(f"{_nm} — work thread (office)",
                                       work_threads.get(cid), cid)
        elif cid in _office_key and _office_key[cid] in office_threads:
            house_html += _thread_html(f"{_nm} — work thread (office)",
                                       office_threads.get(_office_key[cid]), cid)
    for _wid in ("gary", "ernie"):
        if _wid in office_threads:
            house_html += _thread_html(f"{_wid.capitalize()} — office thread (worker)",
                                       office_threads.get(_wid))
    _no_thread = [NAMES.get(c, c) for c in residents if c not in private_threads]
    if _no_thread:
        house_html += (f'<p class="note">No home thread on record for '
                       f'{esc(", ".join(_no_thread))} yet.</p>')
    return dm_html, house_html


REFERENCE_PREFIXES = ("The room you live in — part", "A ghost of the lost record")

def main():
    chat_path = pathlib.Path(sys.argv[1])
    desk_path = pathlib.Path(sys.argv[2])
    room = json.loads((APP / "room-state.json").read_text())
    board = json.loads((APP / "board.json").read_text())
    dms = json.loads((APP / "dms.json").read_text())
    residents = json.loads((APP / "residents.json").read_text())
    roles = json.loads((APP / "roles.json").read_text())

    now = datetime.datetime.now(ZoneInfo("America/Dawson_Creek"))
    stamp = now.strftime("%b %-d, %Y · %-I:%M %p MST")
    state = room.get("state", "Discussion")

    msgs = [m for m in room["messages"] if m.get("private_to") is None]
    # The fold split: the seam event + the compact after it close
    # the archive; everything after is the living room.
    cut = 0
    for i, m in enumerate(msgs):
        if (m.get("kind") == "event" and str(m.get("text", "")).startswith("Fold ·")
                and i + 1 < len(msgs)):
            cut = i + 2
    archive, living = msgs[:cut], msgs[cut:]
    count = sum(1 for m in msgs if (m.get("kind") or "agent")
                not in ("tool", "event", "refusal"))
    total_chars = sum(len(m.get("text", "")) for m in msgs)
    est_tokens = total_chars // 4
    fold_pct = min(100, round(100 * est_tokens / FOLD_THRESHOLD))
    fold_label = f"~{est_tokens / 1000:.1f}k / {FOLD_THRESHOLD // 1000}k"
    ids = [m.get("id") for m in msgs if m.get("id") is not None]
    id_range = f"ids {min(ids)}–{max(ids)}" if ids else "no ids"

    # ---- The slide: the folded record, the earlier stretch, and
    # the standing window (Ben, 2026-12-02 01:54).
    chat_living = [m for m in living
                   if (m.get("kind") or "agent") not in ("tool", "event", "refusal")]
    last_chat_id = chat_living[-1].get("id") if chat_living else None
    window, earlier = living[-SLIDE:], living[:-SLIDE] if len(living) > SLIDE else []
    stream_html = ""
    if archive:
        stream_html += (f'<details class="archive"><summary>The record so far — '
                        f'{len(archive)} entries, sealed originals beneath. Tap to open.'
                        f'</summary>'
                        + "".join(render_msg(m) for m in archive) + '</details>')
    if earlier:
        stream_html += (f'<details class="archive"><summary>Earlier in this stretch — '
                        f'{len(earlier)} entries slid up. Tap to open.</summary>'
                        + "".join(render_msg(m) for m in earlier) + '</details>')
    stream_html += "".join(
        render_msg(m, anchor_latest=(m.get("id") == last_chat_id)) for m in window) \
        or '<p class="note">No discussion yet.</p>'

    # ---- Left rail: residents + the watchdog.
    rail_html = ""
    for cid in residents:
        chain = chain_of(cid, residents)
        nm = NAMES.get(cid, cid)
        f = font_of(cid)
        name_style = (f'font-family:{f};color:{accent_of(cid)};'
                      + ('font-size:22px;' if font_key_of(cid) == "caveat" else 'font-size:15px;'))
        if chain:
            b = APIS.get(chain["nodes"]["api"]["binding"], {})
            ver = chain.get("version", "?")
            stem = residents[cid]["chain_file"].replace(".json", "")
            jc = journal_count(chain)
            jline = f'{jc} entries' if jc is not None else 'count UNKNOWN'
            meta = (f'<span>Engine: {esc(b.get("model", "UNKNOWN"))}</span>'
                    f'<span>Provider: {esc(b.get("provider", "UNKNOWN"))}</span>'
                    f'<span>Journal: {jline} (count only)</span>')
            badge = f'{esc(stem)} · v{esc(ver)}'
        else:
            meta = '<span>Chain file unreadable — UNKNOWN</span>'
            badge = 'UNKNOWN'
        rail_html += (f'<div class="resident-card"><div class="resident-header">'
                      f'<span style="{name_style}font-weight:700">'
                      f'<span class="status-dot"></span>{esc(nm)}</span>'
                      f'<span class="seat-badge">{badge}</span></div>'
                      f'<div class="resident-meta">{meta}</div></div>')
    try:
        _ern = json.loads((APP / "chains" / "ernie-office.json").read_text())
        _eb = APIS[_ern["nodes"]["api"]["binding"]]
        crusher_engine = f'{_eb.get("provider", "")} · {_eb.get("model", "")}'
    except Exception:
        crusher_engine = "UNKNOWN"
    rail_html += (f'<div><div class="section-label"><span>Outside Watchdog</span>'
                  f'<span>NO SEAT</span></div>'
                  f'<div class="resident-card" style="border-style:dashed">'
                  f'<div class="resident-header"><span style="font-family:var(--font-mono);'
                  f'font-weight:600">Crusher</span><span class="seat-badge">AUDITOR</span></div>'
                  f'<div class="resident-meta"><span>Engine: {esc(crusher_engine)} '
                  f'(his office chain)</span>'
                  f'<span>Scope: Public + Sealed Archive only</span></div></div></div>')
    left_rail = (f'<div><div class="section-label"><span>Seated Residents '
                 f'({len(residents)})</span><span>HOME CHAINS</span></div>'
                 f'{rail_html}</div>')

    # ---- Right rail: ticker, houses, board.
    ticker = dms.get("ticker", [])
    ticker_html = "".join(
        f'<div class="ticker-item"><span class="ticker-verb">{esc(e.get("kind", "").upper())}</span>'
        f' {esc(e.get("text", ""))} · {esc(e.get("ts", ""))}</div>'
        for e in reversed(ticker)) or '<p class="note">No collaborations yet.</p>'
    threads = dms.get("threads", [])
    houses_html = ""
    for t in threads:
        pair = " ↔ ".join(dm_name(p) for p in t.get("pair", []))
        total = sum((t.get("counts") or {}).values())
        bits = [esc(t.get("status", ""))]
        if t.get("outcome_class"):
            bits.append(f'outcome: {esc(t["outcome_class"])}')
        if t.get("published"):
            bits.append("outcome published")
        bits.append(f'{total} messages')
        houses_html += (f'<div class="house-card"><div class="house-header">'
                        f'<span><strong>{esc(pair)}</strong></span>'
                        f'<span class="house-status">{esc(t.get("status", ""))}</span></div>'
                        f'<div style="font-size:12px;color:var(--text-secondary)">'
                        f'{" · ".join(bits)}</div></div>')
    if not houses_html:
        houses_html = '<p class="note">No house threads yet.</p>'
    posts = board.get("posts", [])
    def is_reference(p):
        return str(p.get("text", "")).startswith(REFERENCE_PREFIXES)
    ref_posts = [p for p in posts if is_reference(p)]
    note_posts = [p for p in posts if not is_reference(p)]
    board_data = {}
    def board_card(p, tag):
        board_data[str(p.get("id"))] = {
            "title": f'Board Post #{p.get("id")} · {dm_name(p.get("author"))} · {p.get("ts", "")}',
            "body": p.get("text", "")}
        first = p.get("text", "").strip().split("\n")[0][:110]
        return (f'<div class="board-post" onclick="openBoardPost({p.get("id")})">'
                f'<div class="board-post-head"><span>#{p.get("id")} · '
                f'{esc(dm_name(p.get("author")))}</span><span>{tag}</span></div>'
                f'<div class="board-post-snippet">{esc(first)}…</div></div>')
    notes_cards = "".join(board_card(p, esc(p.get("ts", ""))[:10])
                          for p in reversed(note_posts)) \
        or '<p class="note">Nothing posted yet.</p>'
    ref_cards = "".join(board_card(p, "[REFERENCE]") for p in ref_posts) \
        or '<p class="note">Nothing shelved yet.</p>'
    board_js = f"""
<div class="modal-backdrop" id="board-modal" onclick="if(event.target===this)this.classList.remove('open')">
  <div class="modal-card">
    <div class="modal-head"><span style="font-family:var(--font-mono);font-size:12px;color:var(--accent-warm)" id="modal-title">Board Post</span>
    <button class="btn" onclick="document.getElementById('board-modal').classList.remove('open')">Close</button></div>
    <div class="modal-body" id="modal-body"></div>
  </div>
</div>
<script>
const BOARD_POSTS = {json.dumps(board_data)};
function openBoardPost(id){{
  const p = BOARD_POSTS[id]; if(!p) return;
  document.getElementById('modal-title').textContent = p.title;
  document.getElementById('modal-body').textContent = p.body;
  document.getElementById('board-modal').classList.add('open');
}}
</script>"""
    right_rail = f"""
      <div class="sidebar-module">
        <div class="section-label"><span>Collaboration Ticker</span><span>METADATA ONLY</span></div>
        <div class="ticker-list">{ticker_html}</div>
      </div>
      <div class="sidebar-module">
        <div class="section-label"><span>The Houses</span><span>SHAPE ONLY</span></div>
        {houses_html}
        <p class="note">Contents live on the dashboard, under Ben's ruling.</p>
      </div>
      <div class="sidebar-module">
        <div class="section-label"><span>Notes &amp; Moments</span><span>BOARD · {len(note_posts)}</span></div>
        {notes_cards}
      </div>
      <div class="sidebar-module" style="border-bottom:none">
        <div class="section-label"><span>Reference Shelf</span><span>PULL-ONLY</span></div>
        {ref_cards}
      </div>"""

    chat_doc = page_head("The Common Room — Snapshot") + \
        topbar("chat", stamp, fold_pct, fold_label, state) + f"""
<main class="workspace">
  <aside class="rail-left">{left_rail}</aside>
  <section class="room-main">
    <div class="stream-header">Record: <strong>{count} messages</strong> ({esc(id_range)}) ·
      state {esc(state)} · the window below holds the latest {len(window)} entries —
      everything older has slid up, not away</div>
    <div class="message-stream">{stream_html}</div>
  </section>
  <aside class="rail-right">{right_rail}</aside>
</main>
<footer>Rendered from the room's own record · Common Room snapshot · Re-made with every change ·
<a href="room-desk.html">Chains &amp; System Dashboard →</a></footer>
{board_js}
</body>
</html>
"""

    # ---- Dashboard.
    job_html, job_state, audit_rows = compute_job()
    lanes_html, pools_html = compute_lanes(residents)
    chain_tabs, chain_panels = build_chains(residents, roles)
    dm_html, house_html = compute_dm_house(room, dms, residents)
    try:
        _rem = pathlib.Path(APP / "personal-compaction-test" / "REMAINING.md")
        _rem_txt = _rem.read_text()
        _rem_age = datetime.datetime.fromtimestamp(
            _rem.stat().st_mtime, ZoneInfo("America/Dawson_Creek")).strftime("%b %-d · %-I:%M %p MST")
        ledger_html = (f'<details class="archive"><summary>The standing record '
                       f'(REMAINING.md, updated {_rem_age}) — tap to open.</summary>'
                       f'<pre class="record">{esc(_rem_txt)}</pre></details>')
    except Exception:
        ledger_html = '<p class="note">Ledger UNKNOWN — REMAINING.md unreadable.</p>'
    try:
        server_loc = sum(1 for _ in (APP / "server.py").open())
    except Exception:
        server_loc = None
    _cf_left = "UNKNOWN"
    try:
        _pl = loadj_app("api-pools.json").get("cloudflare-neurons", {})
        if _pl:
            _cf_left = f"at most {10000 - _pl.get('neurons', 0):,.0f} left (derived floor)"
    except Exception:
        pass
    telemetry = f"""
    <div class="telemetry-grid">
      <div class="stat-card"><div class="stat-label">The Work Right Now</div>
        <div class="stat-value" style="font-size:15px">{esc(job_state.split(" — ")[0])}</div>
        <div class="stat-sub">{esc(job_state)}</div></div>
      <div class="stat-card"><div class="stat-label">The Record</div>
        <div class="stat-value">{count} messages</div>
        <div class="stat-sub">{esc(id_range)} · ~{est_tokens:,} est. tokens · fold at {FOLD_THRESHOLD:,}</div></div>
      <div class="stat-card"><div class="stat-label">Cloudflare Pool</div>
        <div class="stat-value" style="font-size:15px">{esc(_cf_left)}</div>
        <div class="stat-sub">10,000 neurons/day documented · the provider's count governs</div></div>
      <div class="stat-card"><div class="stat-label">Server</div>
        <div class="stat-value">{f'{server_loc:,} LOC' if server_loc else 'UNKNOWN'}</div>
        <div class="stat-sub">server.py · stdlib HTTP · snapshot rendered from its stores, read-only</div></div>
    </div>"""
    desk_doc = page_head("The Common Room — Dashboard") + \
        topbar("desk", stamp, fold_pct, fold_label, state) + f"""
<main class="dashboard-container">
  {telemetry}
  <div class="panel job">
    <div class="section-label"><span>The Work Right Now — Remmy's Desk</span><span>FROM THE JOB'S OWN FILES</span></div>
    {job_html}
    <p class="note">A stage chip lights when its file stands in the job folder; the state line is the run log's own last word with its age. Nothing here is estimated — what the files cannot support shows as UNKNOWN.</p>
  </div>
  <div class="panel">
    <div class="section-label"><span>Lanes — The API Nodes</span><span>TELEMETRY DOOR</span></div>
    {lanes_html}
    {pools_html}
    <p class="note">Recorded at the model-call door since the telemetry build (2026-12-01). Numbers only — never message content. Bars are tokens per call; red is a call that did not land. Documented caps come from the provider's own documentation; observed is the provider's last reported remaining, with its time — UNKNOWN means no envelope has been captured on that binding yet, never an estimate.</p>
  </div>
  <div class="chain-selector-bar">
    <div style="display:flex;align-items:center;gap:14px;flex-wrap:wrap">
      <span style="font-family:var(--font-mono);font-size:12px;color:var(--text-muted)">INSPECTING CHAIN:</span>
      <div class="chain-tabs">{chain_tabs}</div>
    </div>
  </div>
  <div class="category-legend">
    <span class="legend-item"><span class="legend-swatch" style="background:var(--cat-config)"></span>Configuration (API)</span>
    <span class="legend-item"><span class="legend-swatch" style="background:var(--cat-context)"></span>Context (Role, Skills, Task)</span>
    <span class="legend-item"><span class="legend-swatch" style="background:var(--cat-authority)"></span>Authority (Resources, Tools, Scope, Journal)</span>
  </div>
  {chain_panels}
  <div class="audit-panel" style="margin-bottom:22px">
    <div class="section-label"><span>Compaction &amp; Verification Ledger</span><span>THE ONE-PASS JOB</span></div>
    {audit_rows}
    {ledger_html}
  </div>
  <div class="panel">
    <div class="section-label"><span>Direct Messages</span><span>BEN'S RULING · 2026-12-02</span></div>
    {dm_html}
  </div>
  <div class="panel">
    <div class="section-label"><span>House Threads — Home &amp; Work</span><span>JOURNALS NEVER SHOWN</span></div>
    {house_html}
  </div>
</main>
<footer>Rendered from the room's own record · Common Room dashboard · Re-made with every change ·
<a href="room-snapshot.html">← The Room (Chat)</a></footer>
{CHAIN_JS}
</body>
</html>
"""
    chat_path.write_text(chat_doc)
    desk_path.write_text(desk_doc)
    print(json.dumps({"chat_bytes": len(chat_doc), "desk_bytes": len(desk_doc),
                      "messages": count, "archive": len(archive),
                      "window": len(window), "earlier": len(earlier)}))

if __name__ == "__main__":
    main()
