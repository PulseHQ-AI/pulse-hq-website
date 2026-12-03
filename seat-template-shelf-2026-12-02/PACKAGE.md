# The Standard Seat Package — DRAFT for Ben's ruling

*Drafted by Remmy, 2026-12-02, from Ben's breakdown
(BREAKDOWN.md, verbatim), rulings R1–R6, and Vane's
examinations (pb-mx6xkzs4, pb-mx6y1soz). **APPROVED by
Ben as the standard, 2026-12-02 19:34 MST** (his tap:
"Approve the package as the standard"). Every seat — new
or existing — is checked against this document, item by
item, and nothing else is the standard.*

## 0 · The centre rule (Ben's)

A seat isn't provisioned until its whole package exists
and passes a basic verification. One seat, one
provisioning record, one verified result. A seat is never
reported built because it was discussed, never inherits
another seat's journal or identity, never starts without
its house or home path, never receives an exam brief as
its standing identity, and never carries a work role on
its home chain.

## 1 · Identity and binding

- A stable identity: a seat id in `residents.json` (room
  residents) or a worker id in the office registry — one
  identity per person, never shared, never inherited.
- An API binding in `apis.json`: provider, model, helper,
  credential reference. The provider binding matters as
  much as the model binding.
- A Shepherd profile (`shepherd-profiles.json`): bindings
  list, gear default, work budget, bite size — or the bite
  recorded as unmeasured, with its basis stated.

## 2 · Limits, in three layers (Vane's point 2)

Recorded separately, never blended:

- **Model constraints** — the model's own context capacity
  and capabilities.
- **Provider constraints** — the endpoint's input/output
  caps, accounting rules, and restrictions, as documented
  by the provider (`api-limits.json`).
- **Effective limits** — what the runtime may actually
  send and receive after both layers, enforced at the
  request boundary by the Shepherd and the pricing
  function; live observed state lives in `api-usage.json`
  and `api-pools.json`.

An unknown limit is recorded UNKNOWN — never treated as
unlimited. A model swap, provider swap, or endpoint
change voids inherited limit assumptions until they are
re-recorded for the new binding.

## 3 · House

- The house is where the resident lives between jobs:
  their seat, their home chain, and their journal book.
  A house is never a work assignment. Direct
  conversation reaches the house through the resident's
  standing direct thread (R16) — one conversation
  system, the DM system, for residents and for Remmy
  alike; there is no separate private-chat channel.
- The house survives room resets and folds untouched
  (Ben's standing room-reset rule).
- Where the house lives is recorded in the provisioning
  record (the population's houses live in more than one
  store today; the record names each seat's actual one).

## 4 · Home chain (the standing chain)

- A `.xon` sheet and its imported chain
  (`chains/<name>-standing`), following Aster's pattern.
- **Role node: null.** No work role, ever, on the home
  chain.
- **The six being skills, exactly once:**
  navigating-the-room, collaborating, pre-task-duties,
  checking-the-receiving-end, publishing-an-outcome,
  keeping-a-journal.
- **Resources:** a provision file exists for the chain
  (e.g. `provisions/<name>-standing--room.md`),
  public-only scope.
- **Tools: read_file only.**
- **Scope:** standing conversation. **Task:**
  standing-conversation.
- **Journal:** connected to the person's book (§5),
  personal chapter.
- **Gear:** fast by default, where the profile says so.
- **Budget (A6):** home asks price and validate through
  `office.py`'s home path under the home chain's OWN
  limits — no floor, and never a silent borrowing of the
  work budget.

## 5 · The journal book (R1)

- One book per person: `journals/<identity>.jsonl`,
  private, append-only, auto-generated on seating, never
  inherited from another seat.
- Two chapters of the one book:
  - **Personal chapter** — the resident's own; never
    handed to a next seat holder; never shown.
  - **Work chapter** — the seat's; written at sign-off;
    handed over at work sign-in (the sign-off brief is
    its handover artefact).
- The office/work chain's journal connection writes to
  the work chapter of the same book.
- *History (R2, Ben 2026-12-02):* what is already written
  in the journals stays exactly as written — never
  re-marked or moved. The chapter division governs new
  entries from this standard's adoption forward, and the
  resident check judges chapter division only on those.

## 6 · Work chain (the office chain)

- A `.xon` sheet and its imported chain
  (`chains/<name>-office`), a reusable starting point —
  separate from the home chain, and it never inherits
  the home conversation slice.
- **Role:** issued by the assignment, present only here.
- **Resources:** provisioned for the assignment.
- **Tools:** the assignment's allowed tools.
- **Scope:** explicit, issued for each task. A work
  assignment never becomes standing identity.
- **Work skills:** supplied by the actual assignment —
  with the one bounded exception (A8 item 2, decided
  2026-12-02): a comparer seat's resident skill body
  rides in its office assemblies, because the skill is
  the standard its verdicts are made against.
- **Journal:** connected to the work chapter of the
  person's book (§5).
- **Version:** the chain version used is recorded for
  each sitting (the lineage record).

## 7 · Shepherd and pricing enrolment

- The seat is known to the Shepherd (profile, §1) and to
  the pricing function: its sends price by kind (home,
  work, office) from observed draws.
- A kind with no observed draw prices UNKNOWN. That is
  recorded as it stands — never filled with an invented
  number.

## 8 · The provisioning record

One record per seat, kept with the seat template papers.
Every item in §§1–7 carries one state:

- **VERIFIED** — checked first-hand, evidence named.
- **MISSING** — the component does not exist.
- **FAILED** — it exists and was exercised, and failed.
- **NOT CHECKED** — no check has been run yet.

Separately, and never merged with the states above, a
**run state**: RUNNING, TEMPORARILY UNABLE (with the
provider reason), or NOT TESTED. A correctly provisioned
seat whose provider is down is TEMPORARILY UNABLE — it is
not a broken seat, and its provisioning record does not
change for it.

## 9 · Basic verification (what a new seat must pass)

Exercised at the receiving end, not inferred from files:

1. The house thread opens and holds a message.
2. A home ask lands, priced and gated under §4.
3. A work ask lands under an issued assignment.
4. A journal append lands in the right chapter.
5. The Shepherd prices the seat's kinds, or records
   UNKNOWN honestly.

All five pass → the seat is provisioned. Anything less
is recorded in the states of §8, in plain words.

## 10 · The wake (R3, R4, R6)

- **The wake wakes the resident into their home chain**
  (R4): every sitting starts at home, as themselves.
  Work is entered afterwards, per assignment, from home
  — nobody wakes into work. What the wake carries is
  what makes them themselves, and nothing else is the
  wake's worry.
- **Contents (R6):** the wake draws from ALL the
  resident's chats, plus their journal, and carries them
  as a SMALL SUMMARY — a small sum that instills the
  basic operations (how their world works, what they do)
  and their experience (what they have lived and done).
  Not raw slices, and never the whole record: the pull
  design holds at the wake — a limited immediate past,
  with the ability to pull more.
- **Weighting and cap (R7):** the summary's sources in
  weight order — the main chat first and largest (that
  is where their character development happens), then
  their journal, then their direct threads — the
  threads they are a participant in (R16). The whole
  wake summary is no more than **200 lines**, and is
  sized per resident against their own recorded limits
  (§2) beneath that ceiling; it is not one size for
  every lane.

## What this document is not

Not a rebuild order. Existing seats are CHECKED against
it; any fix to anything the check finds is Ben's separate
ruling, seat by seat.
