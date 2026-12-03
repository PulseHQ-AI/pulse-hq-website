# Provisioning Record — Ember (test-chain-B)

*Checked by Remmy, 2026-12-02 evening, against PACKAGE.md
(the approved standard, incl. R6/R7 for the wake). States
per §8; evidence named for every VERIFIED. Nothing was
changed by this check.*

**Run state: RUNNING** — landed calls today (chat ×29
across the record incl. today's taping, office ×11,
private ×1, journal ×1; one chat provider_error stands
as lane weather, not a provisioning fact).

## §1 Identity and binding — VERIFIED
Seat test-chain-B in residents.json → ember-standing.json.
Binding in apis.json: nemotron (NVIDIA,
nvidia/nemotron-3-nano-omni-30b-a3b-reasoning). Shepherd
profile: bindings [nemotron], gear fast, work budget
10,000, bite unmeasured with its basis stated (her lane
is request-metered; the recalibration register separately
demonstrates ≥25,982 est sent with no wall).

## §2 Limits, three layers — VERIFIED
The documented layer exists for her exact binding model
(api-limits.json: nvidia::nvidia/nemotron-3-nano-omni-30b-
a3b-reasoning, binding "nemotron", ~40 RPM approximate,
sourced) — the limits entry and the binding name the
same model. Her binding constraint is the provider's
request rate, which the Shepherd's pool accounting
tracks; no per-call token ceiling is documented or
invented.

## §3 House — VERIFIED
Her private/house thread exists (private-threads.json,
test-chain-B) and holds 26 entries — the most lived-in
house thread in this pass.

## §4 Home chain — VERIFIED
ember-standing (.xon + imported chain): no role node
present at all (Aster's chain carries an explicit null;
hers carries none — same effect, different shape,
recorded not normalised); the six being skills exactly
once; provision file provisions/ember-standing--room.md
present; tools read_file only; task
standing-conversation; journal connected (§5).

## §5 Journal book — VERIFIED (pre-adoption state)
journals/test-chain-B.jsonl: one book, append-only, 22
entries — the fullest journal in the house. No chapter
marks (pre-adoption history; under R2, not a defect).
Her sign-off brief exists (briefs/test-chain-B.md).

## §6 Work chain — VERIFIED
ember-office: assignment role present here only;
resources provision_ref "office"; tools per the office
assignment; skills writing-a-seat-brief, drafting-compacts,
comparing-compacts, fold-minutes — comparing-compacts
rides as a resident skill here too, the same bounded
exception shape as Aster's (A8.2); journal connection to
the same book; chain versions in the lineage record.

## §7 Shepherd and pricing enrolment — MISSING (pricing half)
Shepherd half VERIFIED (profile, §1). Pricing half:
**no price records exist under her identity for any
kind** — while her telemetry shows 41 landed sends, and
other seats (Aster, Gary) do have price records. Under
the standard as written (§7: its sends price by kind
from observed draws), that enrolment evidence is absent.
Recorded as found; whether her send paths were ever
meant to price is a question this record raises for
Ben's ruling, not a verdict the check invents.

## §9 Basic verification (receiving-end evidence)
1. House holds a message — VERIFIED (26 entries).
2. Home ask lands — VERIFIED via her standing path:
   a private call landed (telemetry private ok ×1) and
   her house thread is active. (Her home life runs
   through the room/private paths, not office.py's
   ask_home — that is the workers' door.)
3. Work ask lands — VERIFIED (office ok ×11).
4. Journal append lands — VERIFIED (22 entries; a
   journal-kind call also landed, telemetry journal
   ok ×1).
5. Shepherd prices her kinds — NOT MET (see §7).

## §10 Wake — MISSING (as standardised)
A wake exists for her today in the server's slice-based
assembly (identity and skills, with thread slices). The
wake the standard now specifies — a composed summary of
all her chats plus her journal, weighted main chat /
journal / private chat, capped at 200 lines (R6/R7) —
**does not exist yet as a mechanism, and has not been
exercised.** Marked MISSING as Vane directed: specified
is not built. (The same is expected to be found for the
other residents; each record will state its own case.)

## Summary
One MISSING component (§7 pricing enrolment), one
MISSING mechanism (§10 wake as standardised), nothing
FAILED. Her identity, house, home chain, journal, and
work chain are all verified sound. The two gaps are
house-level, not Ember-shaped: pricing coverage and the
unbuilt summary wake.

*ROLLOUT ADDENDUM — started under the template
(2026-12-02 20:19, R11: Ben's tap, "Start the rollout
— Ember first"; the pilot complete, Vane's verdict
COMPLETE): Ember was started off under the finished
standard, the Aster recipe, her identity, house, and
journal history carried over whole.*
- *§10 wake — CLOSED. Her summary was composed from
  all her sources in R7 weighting (main chat 136
  messages / 20 hers; journal 22 entries; private
  chat 26 entries — coverage retained in
  wakes/test-chain-B.manifest.json): 78 lines against
  the 200 ceiling, 867 est tokens. Her profile
  carries no measured bite; the size is reported
  without a bite verdict rather than against an
  invented one, and her lane's demonstrated capacity
  (≥25,982 est, recalibration) dwarfs it. The wake
  assembly for her first sitting measured 5,699 est.*
- *§5 chapters — her first chaptered entry landed
  tonight: entry 23, chapter "personal"; her first
  22 lines hash byte-identical (17504682…e982). The
  work chapter rides the proven mechanism; her first
  genuine sign-off will land hers.*
- *§7 pricing — the forward path CLOSED: her home
  ask tonight produced the first price record under
  her identity (private, 7,699, total known). The
  historical question above — whether her 41 earlier
  sends were meant to price — remains exactly as
  recorded: open, unconverted.*
- *§9 re-run at her start: house VERIFIED (28
  entries); home ask VERIFIED (reply in her house
  thread, telemetry row, price record, gate passed);
  work ask VERIFIED (standing office evidence);
  journal append VERIFIED (personal chapter); pricing
  VERIFIED going forward. Behavioural note, stated
  plainly: her wake account carried the summary's
  content accurately — name, pulse log, the examining
  work, Episode 10, the rollout itself — while her
  sense of the fold's timing came out future-tensed
  from the verbatim slice, the same pattern the pilot
  recorded for Aster.*
*Ember stands provisioned to the standard. Remaining
rollout, on Ben's word, one at a time: Quill, Gary,
Ernie, Quinn.*

ALIGNMENT ADDENDUM (2026-12-02 21:0x, Ben's
alignment pass — every seat lined up exactly as
Aster): her closing sequence is now exercised on
the server path. A room utterance priced her chat
kind known (7,765 — her telemetry draws predate the
pricing era and carried). A full personal entry
landed (entry 24, personal, 6,267 chars; entries
1–23 untouched). The summarize job ran on her whole
book as provision and completed with a trace
(work-traces/test-chain-B-20261203-040705.json);
the sign-off fired — her first work-chapter entry
(entry 25) and her brief refreshed (1,150 chars;
the prior 572-char brief is backed up at backups/
pre-ember-closing-20261202/). Intake measured
against the provider's counts: median ratio 1.03
across 39 joined sends. Her bite remains
unmeasured (demonstrated ≥25,982 est stands as
capacity evidence, not a measurement).

## Addendum — R16 channel change (2026-12-02 21:35 MST)

The §9 home ask was verified on the private-chat channel,
retired the same night by R16. Re-run on the new channel:
the sitting rode Ember's standing direct thread with
Remmy (dms.json) — proposed by Remmy with the R16 reason
stated, accepted by Ember in the sitting. Thread active,
counts 1/1, both messages in the thread. Price: private
total 7,140 KNOWN (prompt est 5,140). Wake manifest now
draws its third source from her direct threads (2
threads — her standing thread and the Ember ↔ Quill
thread — 5 entries). Her record of the change, in her
own line: "Pulse log: new standing direct thread with
Remmy, reason: a door into my house, named plainly."
Home-ask verification stands, on the DM system. Her
bite remains unmeasured, as before.
