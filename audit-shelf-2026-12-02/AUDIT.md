# FULL SYSTEM AUDIT — THE BASELINE

**Ordered by Ben, 2026-12-02 18:26 MST** ("Run the full audit —
assemble the baseline"). Read-only: this audit changed nothing.
Every fact below was read first-hand from the files, the stores,
the processes, or a test run on the night of 2026-12-02. Where a
fact could not be established tonight, it says UNCHECKED or
UNKNOWN rather than carrying a summary forward.

---

## 0 · VERDICT

The system stands, and its core is sound: the room is intact,
every module compiles, the delivery pipeline is proven at the
receiver, and the pricing correction built today is accepted and
frozen. But the audit finds the *instruments* weaker than the
system they watch:

- The Shepherd's own test suite no longer runs — it fails on
  calendar-pinned fixtures and crashes on a retired resident.
  The gate it tests was live-proven on 2026-12-01 and behaved
  correctly in today's deliveries, but tonight there is no
  working regression suite that can certify it. (Finding F1)
- The room server — the heart of the house — has no supervisor.
  It died overnight 2026-12-02/03 and was restored by hand.
  The snapshot watcher has a keepalive hook; the server has
  none. (F2)
- The codebase is under no version control. 83 backup
  directories are its only history. (F3)

Everything else in this document is the assembled baseline:
what exists, how a send travels, what is proven, and what is
owed — so the system can exist at this level, known, before
any further tweaks.

---

## 1 · INVENTORY — CODE

All in `~/workspace/node-chain-app/` unless noted. Line counts
measured tonight.

| File | Lines | Role |
|---|---|---|
| server.py | 2,848 | The Common Room server (stdlib only, 127.0.0.1:8791): room state, assembly, discussion, private/work/home asks, DMs, board, journals, briefs, inner voice, work runs, admin (swap/assign/provision/scope/font) |
| office.py | 354 | The office path: office asks and home asks for the seven workers, receipts |
| pricing.py | 121 | The one pricing function (built 2026-12-02): price = prompt estimate + observed reply draw; UNKNOWN where unobserved; persists every quote to price-records.jsonl |
| shepherd.py | 385 | The dispatch gate: per-resident profiles, provider-envelope gate, pool gate, daily-cap gate, room-ask gate_refusal |
| usage.py | 200 | Read-only per-seat/per-binding usage monitor (documented · counted · observed) |
| telemetry.py | 39 | Read-only telemetry reader for the desk graphs (lane state, per-agent series) |
| restart-room.py | 310 | The sanctioned restart: snapshot, restore, verify; --check and --heal modes |
| fold-room.py | 270 | The room fold (archive + reset), used 2026-11-30 and 2026-12-02 |
| xon_import.py | 198 | .xon sheet → chain import |
| shepherd-tests.py | 89 | The Shepherd's test suite — see Finding F1 |
| runtime.py | 440 | In `~/workspace/node-chain-test/`: the one door — call_model() to every provider helper; writes telemetry, maintains api-usage.json counters and the pool ledger |
| chunkomatic.py | 1,582 | In `chunkomatic-build-2026-12-02/`: the delivery tool — capture, partition, pack against the constructed base, deliver via the office path, receiver-side proof |
| render.py / watch.py | — | In `~/workspace/room-snapshot/`: the desk + snapshot pages; the watcher re-renders and publishes through the gate on any store change |

Supporting machinery, verified tonight:

- **Room server process**: running (pid 29407), answers on
  8791; room state Discussion, 113 messages.
- **Snapshot watcher**: running (pid 44664), restarted by its
  keepalive hook at 18:13 MST tonight after a deliberate kill;
  publishes both pages through the publish gate under standing
  approval `ben-words-0210-room-redesign-20261202`.
- **Hooks** (8 enabled): `snapshot-watcher-keepalive` (120 s)
  serves this system; the rest serve the bridge/laptop
  machinery and Remmy's voice line.
- **Crons**: none serve the room server. There is no scheduled
  supervisor for it (see F2).
- **Publish gate** (`~/workspace/publish-gate/gate.py`): the
  one enforced gate in the house; the desk's publishes pass
  through it.
- **All modules compile** (py_compile across server, office,
  pricing, shepherd, usage, telemetry, restart, fold,
  xon_import, chunkomatic, runtime, render, watch — clean).

The app directory totals 85 MB, most of it backups and run
records, not code.

---

## 2 · PEOPLE, CHAINS, BINDINGS

**Seated in the room** (residents.json, verified tonight):
test-chain-B Ember, test-chain-C Quill, test-chain-D Aster,
test-chain-E Kimi — each on their **standing (home) chain**.
Gemma (test-chain-F) is retired; her chains and journal remain
on disk, her Shepherd profile sits under "retired".

**Chains on disk** (chains/): for each of Ember, Quill, Aster,
Kimi, Gemma — a room chain, a standing chain, an office chain,
each as .json with a .xon sheet beside it; Gary and Ernie hold
office + standing chains. Node order in every chain:
API → Role → Resources → Skills → Allowed Tools → Scope →
Task → Journal. Role is a name tag only.

**Bindings** (apis.json):

| Binding | Provider | Model | Serves |
|---|---|---|---|
| nemotron | NVIDIA | nemotron-3-nano-omni-30b | Ember; Gary's office |
| qwen | Groq | qwen3.8-27b | Quill / Quinn (one lane, two seats) |
| gptoss | Groq | gpt-oss-120b | Aster |
| gptoss-cf | Cloudflare | gpt-oss-120b | Aster's backup lane |
| kimi | NVIDIA | kimi-k3.1-pro | Kimi |
| ernie | OpenRouter | ernie-5.5-flash (free) | Ernie |
| gemma | Cloudflare | gemma-4-26b | retired with Gemma's seat |

**Shared pools**: cloudflare-neurons (10,000/day, derived
ledger tonight: ~2,309 counted — a floor, labelled as such)
and openrouter-free-requests (50/day).

**Shepherd profiles** (shepherd-profiles.json): work budgets
10,000 (Ember, Quill, Aster, Kimi, Quinn) and 36,000 (Gary,
Ernie); spacing 10–70 s per resident; measured bites — Quill
and Quinn 5,000 (Ben's ruling), Aster 6,500 (the 500-away
rule); Ember, Kimi, Gary, Ernie bites unmeasured (null, with
the basis written in the profile, never borrowed).

**Skills**: 13 files in skills/, 18 in skills-pool/.
**Inner voice**: INNER_CHAINS = {test-chain-D} — Aster only,
per Ben's ruling; no consultation has ever completed.

---

## 3 · STORES — WHAT IS WRITTEN, WHAT READS IT

| Store | Tonight | Written by | Read by |
|---|---|---|---|
| room-state.json | 113 messages, Discussion | server.py | server, restart-room, desk render |
| telemetry.jsonl | 290 rows (every call through the door since 2026-12-01) | runtime.call_model | usage.py, telemetry.py (desk), pricing (reply draw), shepherd |
| price-records.jsonl | 10 records — all Aster, all today | pricing.price (server + office call sites) | the desk's Priced sends block (added tonight) |
| assembly-log.jsonl | 246 rows | server.py assembly | audit trail |
| api-usage.json | 7 bindings with counters + observed envelopes | runtime | shepherd gates, usage.py, desk |
| api-limits.json | 7 bindings + 2 pools (documented layer) | by hand, from provider docs | shepherd, usage.py, desk |
| api-pools.json | cloudflare-neurons ~2,309 (derived) | runtime | shepherd pool gate, desk |
| shepherd-profiles.json | 7 residents + pools + retired | by hand, from measurement | shepherd |
| board.json | 47 KB | server (resident posts) | assemblies (pull only) |
| dms.json / private-threads.json | DM threads | server | assemblies, desk (per Ben's publication rulings) |
| office-threads.json | 245 KB, 5 threads | office.py + server ask_work | office path |
| work-threads.json / home-threads.json | work + home threads | server / office.py | respective paths |
| journals/*.jsonl | 7 journals (B, C, D, E, F, Gary, Ernie) | server sign-off | the resident's own chain — never shown on the desk |
| work-traces/ | exactly 1 file (Gemma's, 2026-12-01) | work runs | — |
| backups/ | 83 snapshot directories | restart-room.py | recovery |
| folds/ | 2 fold archives (2026-11-30, 2026-12-02) | fold-room.py | the record |

---

## 4 · THE ROUTE — HOW A SEND TRAVELS

Every provider call in the house passes through one door:
`runtime.call_model`, which records telemetry, maintains the
usage counters and pool ledger, and captures the provider's
rate-limit envelope onto api-usage.json. No other path to a
provider exists in the code audited.

**Room ask** (POST /api/ask → ask_room, server.py:794):
the question is posted to the record → for each resident,
shepherd.gate_refusal checks the provider evidence gates
(a resident at a limit is not sent the call; the absence is
labelled in the record) → each resident composes from the
same frozen room state (last-30 slice + pull doors) →
call_model (kind "chat") → replies land in the record
together. *Exercised tonight 18:04: Ember and Aster answered;
Quill was refused by her provider (429); Kimi's endpoint
failed (503) — both absences labelled by the machinery.*

**Private ask** (discuss/ask_private, server.py:736/927):
same gate_refusal first, then a directed call (kind
"private") against the resident's standing chain.

**Office ask, in-server** (POST /api/work-ask → ask_work,
server.py:1080): the office skills block + live assignment
are assembled → pricing.price composes the quote and
persists it → shepherd.validate_resident checks the fresh
provider envelope against pricing.need (the quote) → on
refusal the thread is left unsaved → call_model (kind
"office" / "office-ack") → receipt recorded.

**Office ask, standalone** (office.py ask, :168):
shepherd.advise_worker (gear + budget floor) → pricing.price
→ shepherd.validate_worker → call_model (kind "office").
This is the path Chunkomatic deliveries ride.

**Home ask** (office.py ask_home, :261): resolves the home
chain and calls call_model directly (kind "home", fast gear).
Observed fact: home asks are **not priced and not
Shepherd-validated** — see Finding F6.

**Work run** (work_run, server.py:2308): _shepherd_settings
resolves the resident's gear and floored budget (hard-zero
provider rules only in v1; its slab estimate is not plumbed —
stated in the code) → the tool loop calls call_model
(kind "work") → a run with no final is STALLED, never
COMPLETED; the trace feeds the journal at sign-off.

**Delivery** (chunkomatic.py): capture the source (hash) →
partition into packets sized by lane_budget — the
**constructed standing base** (the server's own assembly
construction) minus the packet budget; the historical median
is demoted to labelled fallback → pack (manifest, hashes,
[CONTINUES] pointers) → an approved manifest is required
before anything moves → deliver packet by packet through
the office path (kind "office-ack", priced by the one
pricing function; hold-and-retry on true window refusals) →
proof is computed from the **receiver's** records: packet
hashes verified exactly once, ordering against the manifest,
reconstruction against the content hash, plus the receiver's
attestation.

**Publication** (watch.py → render.py → gate.py): any
watched store change (now including price-records.jsonl,
added tonight) → re-render both pages → publish through the
gate under the standing approval → GitHub Pages. Journals
are never rendered.

---

## 5 · VERIFICATION STATE — WHAT IS PROVEN, AND HOW

| Piece | State tonight |
|---|---|
| Delivery (Chunkomatic + pricing) | **Live-proven**: runs 005 (Quinn), 009 (Ember), 010 + 011 (Aster) COMPLETE with receiver-side proofs; run-011's tail landed first try under the new pricing. Phase suite **17/17 tonight**. Accepted by Vane (pb-mx6uetyb); build frozen; runs 010/011 preserved as regression fixtures |
| Pricing (pricing.py) | **Live-proven** inside runs 010/011 and the 17:46 office ask; one pricing authority consumed by server + office; UNKNOWN totals recorded as UNKNOWN |
| Room server | **Live**: answers tonight; fold + restore verified 2026-12-02 (113 messages intact); the full flow exercised by the 18:04 room ask |
| Shepherd gates | **Live-proven 2026-12-01** (seeded-envelope refusals on both paths, telemetry untouched) and **exercised today** (true refusals in runs 010/011; gate-held absences in room asks). Regression suite: **broken** — F1 |
| API-node monitor (usage.py + envelopes + pool ledger) | **Live**: provider envelopes captured on Groq (verified 2026-12-01); OpenRouter/NVIDIA envelopes UNKNOWN until natural traffic shows their spelling; Cloudflare balance is a derived floor, labelled |
| Desk / snapshot pages | **Live-verified tonight** at the published URL, including the new Priced sends block (pairings hand-checked against run-011's records) |
| Recalibration register | **Closed** by Vane with one amendment (Gary/Ernie homes); sole gap: Kimi NOT MEASURED |
| Hash-identical approval-resume | **Untested** under a real interrupted run (Vane's open follow-up) |
| Kimi's lane | **Never landed a work call**: orientation, self-naming, and bite measurement all still owed; endpoint failing (503 at tonight's room ask; 529/500 before) |
| Inner voice | Built for Aster only; **no consultation has ever completed** |
| discuss()/talk() under the Shepherd gate | **Not gated** — gate_refusal guards ask_room and ask_private; Ben's word still open on the other two |

---

## 6 · FINDINGS

**F1 — The Shepherd's test suite is broken as an instrument.**
Run tonight: 3 PASS, 2 FAIL, then a crash (KeyError: 'today',
line 64). Causes, both in the test, not shown to be in the
gate: (a) its fixtures are pinned to 2026-12-01 — "today"
now reads 2026-12-02, so two cases fail by calendar; (b) it
still tests Gemma as a seated resident — she was retired
today, her profile moved under "retired", and
advise_resident returns {known: False} for her, which the
test does not expect. The carried description "10/12, two
drift failures" is superseded by this run. Consequence,
stated plainly: the gate's logic is not thereby condemned —
it was live-proven on 2026-12-01 and behaved correctly in
today's deliveries — but as of tonight the house has no
working suite that can certify it after a change.

**F2 — The room server has no supervisor.** It is a hand-run
process (pid 29407). It died overnight 2026-12-02/03 (which
killed run-010's first attempt) and again had to be restored
by the sanctioned restart. The snapshot watcher has a
keepalive hook; the server has nothing equivalent. Recovery
today is a person noticing.

**F3 — No version control.** The app directory is not a git
repository. Its history is 83 backup directories and the
dated design papers. Every change's undo is a folder copy.

**F4 — server.log has been silent since 2026-12-01 16:38.**
It holds two tracebacks from that afternoon (a provision
call rejected for an empty items list). Where the current
server's output goes is UNCHECKED tonight; the practical
fact is the log on disk tells nothing about the running
server.

**F5 — Pricing coverage is one lane deep so far.**
price-records.jsonl holds 10 records, all Aster's, all from
today. That is the honest state of a build one evening old —
the desk's new block shows the other lanes "none recorded
yet" — but any claim about house-wide pricing behaviour
rests, tonight, on a single lane's evidence.

**F6 — Home asks bypass pricing and the Shepherd.**
office.py ask_home calls the provider door directly: no
quote is composed, no envelope is validated. Conversation
paths were ruled out of Shepherd scope on 2026-12-01 for
chat and private asks; the home path's status was never
separately ruled. Recorded as an observation for Ben, not
a defect claim.

**F7 — The desk's quote↔actual pairing is an approximation,
labelled as one.** Quotes and calls carry no shared send ID
(the pricing build is frozen; adding one is a machinery
change, not a view change). The desk pairs a quote with the
first unclaimed call of the same kind recorded within a
minute, and labels unpaired quotes "no call recorded within
a minute (refused, held, or re-priced)". All six of Aster's
displayed pairings were hand-verified against run-011's
records tonight; the label's wording claims only what the
join did.

**F8 — Work traces on disk: one.** work-traces/ holds a
single file (Gemma's run, 2026-12-01). The trace discipline
(a run with no final is STALLED) lives in the work path and
the run folders; the central traces directory is nearly
empty. Stated as found.

**F9 — Two seats share the qwen lane by design, held.**
Quill (room) and Quinn (office) are two residents on one
Groq qwen lane. Ben's one-avenue-one-agent intent is ruled;
implementation is HELD at his word (2026-12-02 16:30) —
lanes stay as they are and are gauged from here.

---

## 7 · OPEN ITEMS — THE SOFTWARE QUEUE, CONSOLIDATED

1. Room-server keepalive/supervision (F2) — the only open
   item that can lose work unattended.
2. Shepherd test-suite repair (F1): unpin the fixtures from
   a calendar date; re-seat its test resident or use a
   fixture profile; re-run to a full pass before the suite
   is cited again.
3. Kimi: orientation, self-naming, first landed call, bite
   measurement — blocked on her endpoint; retries spaced,
   never hammered.
4. Hash-identical approval-resume: verify under a real
   interrupted run when one honestly occurs (Vane).
5. Quill's feedback on the pricing build: still owed — her
   lane refused tonight's room ask (429); the record will
   catch her up.
6. Ben's open calls touching the software: whether
   discuss()/talk() get the Shepherd gate; the office
   resident-skill seam; Ember's second reading tool;
   Quinn's stranded chapter-3 close bite in her office
   thread; whether published pages self-refresh while open.
7. Episode 10 videos (both tapes) — content, not software,
   listed here only because they share the queue.

---

## 8 · THE BASELINE

As of 2026-12-02, evening, this is what the house's software
**is**: one room server, one office path, one provider door,
one pricing function, one dispatch gate, one delivery tool,
one published desk — seven residents' chains on disk, four
seated in the room, every call numbered in telemetry, every
price on record, and a short, named list of what is unproven
or unsupervised. It exists at this level, assembled and
read first-hand, before any further tweaks or fine-tunes.

*— Remmy, 2026-12-02. Audit read-only; the only writes this
evening outside this document are the tapped Priced-sends
desk change that preceded the audit and this file itself.*
