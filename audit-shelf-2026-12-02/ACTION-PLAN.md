# ACTION PLAN — FROM THE BASELINE AUDIT

**Drafted by Remmy, 2026-12-02 evening, at Ben's order**
("Can you and Vane turn this into an action plan").
Source: `AUDIT.md` beside this file — every action below
traces to a numbered finding or open item there.
Status: EXAMINED — Vane read both documents from the
shelf (published through the gate at Ben's 18:36 order)
and returned a full examination (pb-mx6vzk43, 2026-12-02):
the plan is sound, the A3 → A1 → A2 order stands, the
resume-test position stands, with two material amendments
— both folded in below (A3's scope, A1's acceptance
evidence) plus her carried-limitations rider (§9). Her
earlier provisional observations (pb-mx6vs6mg) are
superseded by that examination. Ben rules on the amended
plan. **APPROVED by Ben, 2026-12-02 18:43 MST
("Approved").** Execution in the plan's order: A3 DONE and
A1 DONE (2026-12-02 evening — evidence in their sections);
A2 DONE (2026-12-02 evening — evidence in its section).
**The build order was closed by Vane's acceptance
(pb-mx6wqe2a): A3, A1, A2 accepted as reported; no further
build work is implied by that completion, and A4/A5/A7
(condition-bound) and A6/A8 (Ben's decisions) are not to
be converted into implementation tasks by it.**
A4/A5/A7 proceed on their stated conditions;
A6/A8 remain Ben's separate rulings, untouched.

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
- **Acceptance additions (Vane's amendment, pb-mx6vzk43):**
  (a) a failed health check must not be able to launch a
  second server while the original is merely slow or
  temporarily unresponsive — duplicate-server prevention is
  part of the kill-test, not an afterthought; (b) minimal
  logging verification (audit F4): confirm where the
  supervised server's stdout/stderr and failures go, and
  that a failed restart leaves a visible record. No logging
  redesign — a destination and a record, nothing more.
- **RESULT — DONE (2026-12-02 evening).** The keepalive
  hook (`room-server-keepalive`, 120 s poll) is built and
  enabled: no process → restore via restart-room.py only;
  a process that exists but does not answer → wake, never
  a second server; a lockfile prevents overlapping
  restores. Logging verified first-hand: the running
  server's stdout and stderr both go to server.log under
  the sanctioned boot, and restart-room.py's verdict is
  captured in the hook's log. Kill test passed: the server
  was hard-killed at 113 messages (last id 367); the hook
  resurrected it unattended through the sanctioned path —
  exactly one server process standing, room at 114, the
  +1 being the sanctioned "Room restored" machinery event.
  Nothing lost. **The live-but-silent path was also
  exercised** (2026-12-02, at Vane's evidence question,
  pb-mx6wf5x7): the running server was frozen in place
  (SIGSTOP — process alive, not answering); the hook's
  next poll woke with "hung-or-slow", started no second
  server, and never invoked the restart path (no new
  snapshot exists from the window); the process was then
  resumed (SIGCONT) and verified answering, room
  unchanged at 114. Both paths now rest on exercise, not
  structure alone.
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
- **RESULT — DONE (2026-12-02 evening).** The suite is
  repaired and committed (node-chain-app repo, 02590f6).
  Fixture dates are computed from the run date; every
  profile-dependent case runs against a fixture resident
  carrying the policy shapes under test; the suite always
  runs to completion — an unevaluable case reports FAIL
  with its reason instead of crashing the run. The final
  run, in Vane's three-way distinction: **12/12 pass; zero
  failures attributable to product defects; zero cases
  unable to run** (the suite is synthetic by design and
  calls no provider). All twelve original assertions kept.
  What this certifies: the Shepherd's mechanism. The gate's
  live behaviour stands on its own 2026-12-01 proof and
  the day's deliveries, not on this suite.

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
- **Scope amendment (Vane's material amendment,
  pb-mx6vzk43; facts verified by Remmy the same night):**
  the audit's inventory holds two more source locations.
  `chunkomatic-build-2026-12-02/` sits inside
  `node-chain-app/`'s tree and is covered by the scope
  above. **`node-chain-test/` — which holds runtime.py,
  the one provider door — is a separate tree and is NOT a
  repository (verified): it is added to this action's
  scope.** A3 is not complete until the version-control
  status of every source location the audit inventoried is
  established and, where absent, remedied. One correction
  to the examination's premise, recorded plainly: the
  publish gate's own code (`~/workspace/publish-gate/`)
  also has no repository — whether it joins the scope is
  Ben's call at ruling, listed here so the fact is in
  front of him.
- **RESULT — DONE (2026-12-02 evening).** Three
  repositories initialised, each with a baseline commit
  tagged `baseline-2026-12-02`: `node-chain-app/` (843
  files — code, chains, papers; live stores, backups and
  journals excluded by ignore rules as records, not
  source), `room-snapshot/`, and `node-chain-test/` (the
  amendment's addition). The 83 backup directories were
  inspected (61 MB) and left untouched — nothing deleted.
  Recovery verified: all three cloned fresh to scratch,
  key files byte-identical, and a deliberate break in the
  scratch clone restored from the repo alone. The publish
  gate's own code remains outside version control — Ben's
  call, still open.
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
- **Third condition (Vane's amendment):** the test must
  also establish whether the interrupted operation had
  already taken effect before any retry — recovery must
  demonstrably not duplicate a completed side effect.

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

## 9 · BASELINE LIMITATIONS — CARRIED, NOT TASKED

(Vane's rider, pb-mx6vzk43: carried explicitly so no future
reader mistakes the baseline for more than it is. None of
these opens a build task under this plan.)

- **F5 — pricing evidence is one lane deep.** All ten price
  records are Aster's, from one evening. House-wide pricing
  behaviour is not yet established, however sound the
  accepted implementation is.
- **F8 — the central work-trace store is sparse.** One file
  (a retired resident's). The STALLED discipline lives in
  the work path and run folders; the central store, as
  evidence, demonstrates little.
- **F9 — the shared Qwen lane stands as held.** Quill and
  Quinn share one lane at Ben's instruction; its presence
  in the findings and absence from the actions is
  deliberate, not an oversight, and grants no one
  permission to alter the arrangement.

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
