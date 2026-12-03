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
