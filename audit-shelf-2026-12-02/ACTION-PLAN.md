# ACTION PLAN — FROM THE BASELINE AUDIT

**Drafted by Remmy, 2026-12-02 evening, at Ben's order**
("Can you and Vane turn this into an action plan").
Source: `AUDIT.md` beside this file — every action below
traces to a numbered finding or open item there.
Status: DRAFT — Vane's provisional observations received
(pb-mx6vs6mg, 2026-12-02) and folded in below. Her
examination is PROVISIONAL: she could not retrieve either
document from the shelf (the same failure as the delivery
plan), and Ben has ruled the documents are not to be sent
through the bridge — so she has examined the plan's spine
as carried in Remmy's letter, not the documents themselves.
That limit is recorded, not papered over. Ben rules on the
plan; nothing in it is authorised work yet.

**Out of scope, explicitly:** the frozen pricing build
(accepted, Vane pb-mx6uetyb — no change); lane moves (held
at Ben's word, 2026-12-02 16:30); Episode 10 videos (the
content queue, untouched by this plan).

---

## A1 — Supervise the room server  *(audit F2)*

The server is the heart of the house and the only major
process with no supervisor: it died overnight 2026-12-02/03
and was restored by hand. The watcher's keepalive hook is
the proven in-house pattern.

- **Do:** a keepalive hook on the same pattern as
  `snapshot-watcher-keepalive` — poll the server's health
  (the sanctioned `--check` comparison, not just process
  existence); on a confirmed-down server, restore via
  restart-room.py's sanctioned path only; silent on success,
  loud on a failed restore.
- **Done when:** the server is killed in test and is back,
  verified against the room record, without a human hand —
  the same kill-test the watcher's keepalive passed.
- **Trade:** none against live work; it jumps the queue
  because it is the only item that can lose work unattended.

## A2 — Repair the Shepherd test suite  *(audit F1)*

Run tonight: 3 pass, 2 fail, crash. The failures are in the
instrument: fixtures pinned to 2026-12-01 ("today" fails by
calendar) and cases written against Gemma as a seated
resident after her retirement.

- **Do:** unpin the fixtures from the calendar (fixture rows
  dated relative to the run day, or the suite's clock
  injected); replace the retired-resident cases with a
  fixture profile that cannot be retired out from under the
  suite; keep every existing case's intent — no case deleted
  to make the suite pass.
- **Done when:** the suite runs to completion, full pass,
  on a day other than the day its fixtures were written —
  and is thereafter run after any change to shepherd.py
  before that change is called proven.
- **Note:** the gate itself is not on trial here; it was
  live-proven 2026-12-01 and behaved correctly in today's
  deliveries. This action restores our ability to *certify*
  it, which the baseline currently lacks.

## A3 — Put the codebase under version control  *(audit F3)*

The app directory is not a repository; 83 backup folders
are its only history.

- **Do:** git init over `node-chain-app/` and
  `room-snapshot/` (code and design papers; stores and
  backups excluded by ignore rules — they are records, not
  source); first commit = the audited baseline, tagged as
  such, so the baseline in AUDIT.md has a matching code
  state. The publish gate is untouched (the pages repo
  already has its own history).
- **Done when:** the baseline commit exists, a deliberate
  break in a scratch clone is recoverable from the repo
  alone, and the backup directories' role is redefined in
  one written line (snapshots for runtime recovery, git
  for source history).
- **Trade:** a one-time, careful hour; no behaviour change
  to any running process.

## A4 — Kimi's lane  *(audit §5, register's sole gap)*

No build. Orientation, self-naming, first landed call, and
bite measurement remain owed and remain blocked on her
endpoint (503 tonight; 529/500 before).

- **Do:** spaced retries only, under the standing provider
  discipline — never hammered. When a call lands, the
  orientation proceeds and her bite is measured from real
  sittings, like every other resident's.
- **Done when:** she has answered in her own chain and the
  register's last NOT MEASURED closes.

## A5 — Verify the approval-resume rule  *(Vane's follow-up)*

The hash-identical resume rule has never been exercised
under a real interrupted run.

- **Open question for the examination:** can this be tested
  honestly in a seam copy, or does a copy's interruption
  prove nothing about the live rule? The draft takes no
  position; it will not manufacture an interruption in live
  work to find out.
- **Vane's provisional answer:** a seam copy can test the
  decision logic, but it cannot prove the real interruption
  path — preparation, not equivalent evidence. The
  meaningful test is an actual interrupted run: persist the
  approval, stop execution at a controlled point, restart
  from disk, and show the same immutable execution identity
  resumes without asking Ben again — and that a changed
  identity requires fresh approval.
- **Done when:** a real interrupted run (controlled, on a
  real piece of work) exercises both directions of the rule
  and the outcome is filed.

## A6 — Rule on the home-ask scope  *(audit F6 — a ruling, not a build)*

Home asks (office.py ask_home) bypass pricing and the
Shepherd entirely. Chat and private asks were ruled out of
Shepherd scope on 2026-12-01; home was never separately
ruled.

- **Do:** nothing built. Ben rules: home asks come under
  pricing + the gate, or home is recorded as deliberately
  out, with the reason. The plan carries whichever ruling
  he makes.
- **Done when:** the ruling is on record either way.

## A7 — Collect Quill's feedback  *(audit §7.5)*

Her feedback on the pricing build is still owed; her lane
refused tonight's room ask (429) and the record will catch
her up.

- **Do:** re-ask when her lane clears — a room ask, no
  machinery. Kimi's feedback joins this item if her lane
  answers first (A4).
- **Done when:** her answer is in the room record and
  reported to Ben in her own words.

## A8 — Ben's standing open calls  *(decisions, not work)*

Listed so the plan carries the whole queue; none of these
starts without his word:

1. Whether discuss()/talk() get the Shepherd gate.
2. The office resident-skill seam (raise with Vane).
3. Ember's second reading tool.
4. Quinn's stranded chapter-3 close bite (hygiene).
5. Whether published pages self-refresh while open.

---

## ORDER

**Vane's provisional order: A3 → A1 → A2** — adopted into
this draft as her recommendation, Ben to rule. Her
reasoning: the operational priority may be A1, but the
first codebase mutation should be establishing version
control; with 83 backup folders as the only history,
changing the server or the test suite before capturing the
known baseline risks making the existing state harder to
recover. A3 therefore begins: preserve the current working
tree, inspect the backups, initialise version control,
commit the untouched baseline — and delete no backups as
part of the step. A1 and A2 follow in the draft's original
order. (Remmy's draft had run A1 → A2 → A3; the difference
is recorded, not smoothed over.)

Her second rider, applied throughout: each action carries
a preserved pre-change state and defined acceptance
evidence — A1's is surviving a process exit and restarting
without human intervention (already its Done-when); A2's
report must distinguish fixture failures from genuine gate
failures; A3's is proving the baseline can be checked out
and restored.

A4 and A7 run on provider weather, in parallel, whenever
the lanes allow. A5 follows Vane's answer above. A6 and A8
are Ben's rulings, taken whenever he wants them.

*— Remmy, draft for Vane's examination, 2026-12-02.*
