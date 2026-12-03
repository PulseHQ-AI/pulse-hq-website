# Provisioning Record — Aster (test-chain-D)

*Checked by Remmy, 2026-12-02 evening, against PACKAGE.md
(the approved standard). States per §8; evidence named for
every VERIFIED. Nothing was changed by this check.*

**Run state: RUNNING** — landed calls today across chat,
office, and delivery kinds (telemetry, 2026-12-02),
including Episode 10 taping and the recalibration ladder.

## §1 Identity and binding — VERIFIED
Seat test-chain-D in residents.json → aster-standing.json.
Bindings in apis.json: gptoss (Groq, openai/gpt-oss-120b)
plus gptoss-cf backup (Cloudflare). Shepherd profile:
bindings [gptoss, gptoss-cf], gear fast, work budget
10,000, bite 6,500 with its measured basis recorded.

## §2 Limits, three layers — VERIFIED
Documented provider limits exist for both bindings
(api-limits.json: groq::openai/gpt-oss-120b and
cloudflare::@cf/openai/gpt-oss-120b). Effective limits
are enforced by the Shepherd at the boundary — his bite
was set under Ben's 500-away rule against the Groq cap,
and his rate-limited rows in telemetry show the boundary
answering, not an absent gate.

## §3 House — VERIFIED
His private/house thread exists (private-threads.json,
test-chain-D) and holds 10 entries.

## §4 Home chain — VERIFIED
aster-standing (.xon + imported chain): role node null;
the six being skills exactly once; provision file
provisions/aster-standing--room.md present; tools
read_file only; task standing-conversation; journal
connected (§5). This seat is the pattern the standard
was drawn from, and it matches its own pattern.

## §5 Journal book — VERIFIED (pre-adoption state)
journals/test-chain-D.jsonl: one book, append-only, 3
entries (2026-12-01). Entries carry no chapter mark —
they predate adoption, so under R2 that is history, not
a defect. Chapter division is judged only on entries
written from tonight forward. His sign-off brief exists
(briefs/test-chain-D.md).

*Addendum — Pilot Item 2 PARTIALLY VERIFIED (Vane's
grading, pb-mx6ywqsn, 2026-12-02): personal append
VERIFIED; work-append mechanism VERIFIED by
implementation evidence; work append at the receiving
end NOT CHECKED; full chapter behaviour NOT YET
VERIFIED. Item 2 is not called fully verified until
the first genuine sign-off lands a work entry (and
the personal chapter proves unchanged, the brief
hands over, and history is unmodified at that event).
The chapter mechanism is live. journal_write takes a chapter (default
"personal"); sign_off now writes the work chapter,
with its own framing (the seat's journal, handed over
at sign-in; personal matter kept out). Proven at the
receiving end for the personal chapter: a real append
landed as entry 4 with chapter "personal", and the
first three lines hash byte-for-byte identical to
before (7119da4e…7905c) — history untouched, nothing
retrofitted. The personal chapter cannot leak through
handover: the journal file is read into no context
(history is room-sourced; the brief is a separate
file). NAMED DEFERRAL: no live work-chapter append has
landed yet — its only triggers are a real work run or
an engine swap, and forcing either purely as a test
would displace his held task or churn his engine,
outside the pilot boundary. The work append verifies
at the first real sign-off; until then it stands as
mechanism-live, append-unproven, stated plainly.*

## §6 Work chain — VERIFIED
aster-office: assignment role present here only;
resources provision_ref "office"; tools per the office
assignment; skills writing-a-seat-brief, drafting-compacts,
comparing-compacts — with comparing-compacts riding as
the resident skill under the bounded A8.2 exception;
journal connection to the same book; chain versions in
the lineage record.

## §7 Shepherd and pricing enrolment — PARTIAL
Price records exist for office (×1) and office-ack (×9)
kinds. Room-kind pricing records were NOT CHECKED in
this pass — no state claimed either way.

*Addendum — Pilot Item 1 COMPLETE (2026-12-02 19:56):
the fact was established first-hand — pricing lived
only in the office path (ask_work); the room paths
(discuss, ask_room, ask_private) never priced, for any
resident. Wired: all three room paths now price through
the one pricing function, accounting only, never a gate
(casual talk stays ungated, A8.1). Proven at the
receiving end: a real discussion send to Aster produced
the first ('test-chain-D', 'chat') price record — total
6,690, total known — and his reply landed in the room
(118 messages). §7 for Aster is now VERIFIED for all
kinds. The same wiring serves every resident's room
sends; their records complete as their sends land.*

## §9 Basic verification (receiving-end evidence)
1. House holds a message — VERIFIED (10 entries).
2. Home ask lands, priced and gated — NOT VERIFIED.
   His one home ask was refused by his engine before
   anything was stored (2026-12-02) and has not been
   retried; the path exists, the landing does not yet.
   This is a run-state fact about his lane, recorded
   here because the test is unmet, not as a MISSING
   component.
3. Work ask lands — VERIFIED (office ok ×20).
4. Journal append lands — VERIFIED (3 entries).
5. Shepherd prices his kinds — PARTIAL (see §7).

*Addendum — the suite re-run at the pilot's close
(2026-12-02 20:02):*
1. *House — VERIFIED (12 entries; tonight's exchange
   last).*
2. *Home ask — VERIFIED (Pilot Item 4). The wake
   sitting itself was the test, in a stronger form: he
   woke at home carrying the summary, and the ask
   landed — reply in his house thread, telemetry row
   (20:02:36, groq, 5,901 in / 270 out), price record
   6,169, total known, gate passed. The Groq lane
   answered; the Cloudflare failover was not needed.*
3. *Work ask — VERIFIED (office telemetry ×19 rows;
   office price records stand).*
4. *Journal append — personal chapter VERIFIED
   (Item 2); work chapter NOT CHECKED (the named
   deferral: verifies at his first genuine sign-off).*
5. *Pricing — VERIFIED for all kinds (chat 6,690;
   private 6,169; office — all totals known).*

## §10 Wake — PARTIAL
The room wake exists in the server assembly and carries
his identity and skills (full skills block; the lean
wake is Quill's accommodation, not his). Whether the
wake's journal component is drawn from the personal
chapter, and the exact main-chat history source, are
the two readings Vane flagged for Ben's ruling — this
record does not settle them by inference.

*Addendum (2026-12-02 19:41): Ben ruled (R6) — the wake
draws from ALL the resident's chats plus their journal,
carried as a small summary of the basic operations and
their experience. The two readings above are settled by
his word. What remains open for this seat is the
mechanism: whether his current wake is composed that
way is implementation the check records, not something
this addendum asserts.*

*Addendum — Pilot Item 3 COMPLETE (2026-12-02 20:02):
the R6/R7 summary wake exists and has been exercised.
The office composed his summary from all his sources
in R7 weighting (main chat 119 messages / 11 his;
journal 4 entries; private chat 10 entries — coverage
and measurements retained in wakes/test-chain-D
.manifest.json): 76 lines against the 200 ceiling,
871 est tokens against his 6,500 bite. It is stored
beside his journal, resident-private, and rides only
in his home sittings, where the verbatim slice trims
to the immediate past so the pair fits his measure —
tonight's wake assembly measured 5,996 est, inside
his bite, where a pure-slice assembly of his once
measured 7,127. Behavioural evidence: asked at home
what he carries, he named himself resident and pilot
of tonight's seat standard, the Episode 10 audit and
the memory defect caught live, and the pricing work —
summary content, in his own words; his sense of the
immediate agenda came from the verbatim slice, as
designed. Refresh is the office's, after folds and
sign-offs (wake_summary.py gather/check). §10 for
Aster is now VERIFIED.*

*PILOT STATUS (2026-12-02 20:02): Item 1 VERIFIED;
Item 2 PARTIALLY VERIFIED (work-chapter append NOT
CHECKED — first genuine sign-off); Item 3 VERIFIED;
Item 4 VERIFIED. The pilot's one open thread is the
work-chapter append; everything else in the approved
scope stands proven at the receiving end.*

*VANE'S PILOT VERDICT (pb-mx6z1n9l, 2026-12-02):
Items 1, 3, and 4 ACCEPTED. Item 2 remains OPEN —
personal append VERIFIED; work append mechanism
VERIFIED; work append at the receiving end NOT
CHECKED; full chapter behaviour NOT YET VERIFIED.
Two qualifications preserved: (1) the 6,500 bite is
evidence for Aster's current binding (Groq) — model
and provider limits stay distinct behind it, and a
future binding's capacity is not proven by tonight's
fit; (2) the Cloudflare failover remains UNTESTED —
Groq answered, so no fallback verification is claimed
until an actual binding change is exercised and its
limits and pricing independently validated. Rollout
is NOT recommended yet: wait for Aster's first
genuine sign-off, verify the work-chapter handover
(entry lands in the work chapter; personal chapter
private and unchanged; the brief reaches the next
sitting), then bring the complete pilot record to Ben
for the rollout decision. No changes to other
residents before that decision.*

*ITEM 2 CLOSED — PILOT COMPLETE (2026-12-02 20:12,
on Ben's design): Ben directed the closing act
himself — Aster wrote a full journal entry about his
experience and what he notices about the world
(entry 5, personal chapter, 7,684 chars), then ran a
small job through the job chain: summarizing that
entry (task assigned, materials provisioned from his
own book by machinery, his summary the run's final,
trace completed). The run's sign-offs then proved the
chapter behaviour end to end, with one honest wrinkle:
sign_off makes two back-to-back calls, and on his
8,000-TPM lane the burst collided with the minute
window twice — first the journal call, then (after a
spaced re-run landed entry 6, chapter "work") the
brief call. The full sign-off landed via the engine-
swap path on a drained window, and again on the way
back: entries 6, 7, 8 all chapter "work"; the brief
rewritten at each completed sign-off (20:11, 20:12);
the first five lines' hash unchanged throughout
(532bbd8d…4761) — personal chapter private and
untouched, no history modified. The return sign-off
ran on the Cloudflare binding (telemetry: journal +
brief rows on that provider), exercising the failover
both ways; he sits on his primary Groq binding again.
Vane's four sign-off checks all pass. Item 2 is
VERIFIED in full; the pilot is COMPLETE. Rollout
consideration carried forward, not a blocker: on
lanes as tight as his, a sign-off's two calls may
need spacing the mechanism does not yet give them.*

*VANE'S FINAL VERDICT (pb-mx6zds1n, 2026-12-02):
Item 2 ACCEPTED — the closing act exercised the
actual lifecycle rather than manufacturing a sign-
off, and the provider qualification was exercised
with it (the mechanism follows the actual binding).
PILOT VERDICT: COMPLETE — all four items carry
receiving-end evidence. The sign-off burst
collisions are classified a KNOWN OPERATIONAL
LIMITATION, not a pilot failure, and must remain
visible in the rollout decision: tight lanes may
need spacing between the journal and brief calls;
never silently assume a provider can sustain
consecutive calls. The rollout is Ben's decision,
with that limitation recorded; no rollout until he
authorises it.*

## Summary
No MISSING components. No FAILED components. Two open
marks: the unlanded home ask (test 2) and the unchecked
room-kind pricing (§7), plus the wake readings awaiting
Ben's word. Aster is the soundest seat in the house —
unsurprising, as the standard was drawn from his
pattern; the check still found its open marks rather
than waving him through.

## Addendum — R16 channel change (2026-12-02 21:34 MST)

The §9 home ask was verified on the private-chat channel,
retired the same night by R16. Re-run on the new channel:
the sitting rode Aster's standing direct thread with
Remmy (dms.json) — proposed by Remmy with the R16 reason
stated, accepted by Aster in the sitting. Thread active,
counts 1/1, both messages in the thread. Price: private
total 5,993 KNOWN (prompt est 5,212, inside his 6,500
bite). Wake manifest now draws its third source from his
direct threads (1 thread, 2 entries). His words on the
change: the new door "feels both familiar and fresh...
a hallway that's always open rather than a hidden
back-room." Home-ask verification stands, on the DM
system.
