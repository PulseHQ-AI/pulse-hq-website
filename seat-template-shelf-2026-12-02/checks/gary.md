# Rollout Record — Gary (office registry, "gary")

*Started under the finished seat standard, 2026-12-02,
under Ben's order (20:28: "Do exactly what you did for
Aster. To Gary.") — the full Aster recipe, his own
limits preserved (work budget 36,000; bite unmeasured;
Nemotron lane). Not an audit — a provisioning
verification, per R10. His identity, house, office
history, and record carried over whole.*

## What had to be built first

The office path had never grown the journal machinery:
Gary's chains declared a journal book and his file
existed, empty, and nothing could write to it.
`office.py` now carries the same machinery the room
server has carried since 2026-11-29, mirrored for the
office registry — journal_write (chaptered, append-only,
read-only between appends, receipts only), brief_write,
sign_off (recorded in his office thread, never silent,
never blocking), and the wake summary wired into
ask_home. `wake_summary.py` learned worker sources:
for a worker, the office thread is the main chat in
R7 weighting, the home thread the private chat.

## Provisioning, verified at the receiving end

- **Pricing (§7)** — his home ask tonight priced
  (home, 2,417, known — his second home record after
  the A6 verification's 1,294), and the job's office
  sends priced (six office records tonight, totals
  known). Named plainly: his office prices run
  34k–42k because his office thread carries verbatim
  materials — one message alone is 30,326 characters.
  The pricing is honest; the thread is heavy.
- **Journal chapters (§5)** — his book, empty since
  creation, now holds five entries: personal (2,169
  chars), personal (0 chars — see the defect below),
  work (606), personal (652), work (626). Chapter
  marks from the first entry; there was no history to
  preserve.
- **Summary wake (§10)** — composed from his sources
  in R7 weighting (office thread 55 entries / 17 his;
  journal; home thread 4): 82 lines against the 200
  ceiling, 937 est tokens. His profile carries no
  measured bite; the size is reported without a bite
  verdict, and his demonstrated capacity (largest
  completed 6,907 est; the binding constraint is
  output burn) is the context, not a substitute
  measurement.
- **Home ask (§9)** — landed: reply in his home
  thread (6 entries), telemetry row, price record,
  gate passed. His wake account was faithful and in
  his own register — the first office round, Episode
  8, the 550 floor, the home that was built after he
  noticed its absence.
- **The closing sequence (Ben's, as for Aster)** — the
  full personal entry, the tiny job (summarize it)
  through his office with a receipt recorded, and the
  sign-off: work-chapter entries landed and a brief
  stands at briefs/gary.md (629 chars). Named: the
  brief's body is ~94 words, under his 550-word brief
  floor — his lane returned empty briefs twice of
  four attempts, and the floor could not be met
  tonight without pretending otherwise.

## The defect, and the repairs (all in this scope)

The first closing run's full personal entry came back
**empty** and was appended as a zero-character entry;
the first brief likewise came back empty. Cause: the
journal's history feed pulled his office thread raw,
30k materials dump included, and on his output-bound
lane the swollen assemblies returned nothing. Repairs,
in order: (1) the history feed now caps each message
at 600 characters for reflective assemblies; (2) the
entry, job, and sign-off were re-run on the capped
feed and landed real (above); (3) an over-eager brief
re-attempt by Remmy overwrote the one good brief
(649 chars) with an empty return — **that brief text
is lost, and the error is Remmy's**: brief_write now
refuses to overwrite a standing brief with an empty
return, and journal_write now appends nothing on an
empty return. The zero-character entry stays in his
book as written (R2); this record is where it is
named. The same empty-return hole exists in the room
server's journal/brief writes — observed, not yet
repaired; it has never fired there.

## Standing notes

Gary's lane takes large inputs and burns on output;
his reflective and brief calls are its flaky edge
(2 of 4 brief attempts empty). Spacing was kept
throughout. Ernie, on the same office path, inherits
the machinery and the guards.

*MIGRATION ADDENDUM — seated in the server system
(2026-12-02 20:46, R15: Ben's ruling — "exactly"
means exactly). The office-path provisioning above
was a mirror of Aster's method, not the method; Ben
stopped the rollout and ruled it so. Gary is now
seated in the room server itself, as a full resident,
exactly as Aster is:*

- *Seat: residents.json — test-chain-G →
  gary-standing.json; room-names carries "Gary" (his
  Shepherd profile resolves by that name, no binding
  ambiguity); OFFICE_FILES registers gary-office.json;
  his assembly is lean like the other residents'; his
  composed wake (wakes/gary.md) is wired into the
  server's wake map.*
- *Migration, verified line by line: his house thread
  (6 entries) into the server's private threads; his
  office history (71 entries) into the server's work
  threads; his journal book into journals/
  test-chain-G.jsonl — byte-identical, sha256 match
  against the office-era original, which stays on
  file as the record of that era. The living book is
  the server's.*
- *The §9 suite, on the server path: house holds his
  thread (8 entries after his first server home ask);
  home ask landed — wake riding, assembly 5,123 est,
  his account faithful; journal append landed through
  the server's own write (entry 6, personal; the
  migrated five hash-untouched beneath it); his first
  room utterance landed in the main chat (141
  messages) — he answered the room's Chunkomatic
  discussion in his own voice; the work path ran end
  to end: assignment and provision recorded as room
  events, the summarize job completed with a trace
  (work-traces/test-chain-G-20261202-204915.json),
  and the server's sign-off fired — work-chapter
  entry 7 and briefs/test-chain-G.md (1,786 chars).*
- *Pricing under his seat id: private and chat
  recorded UNKNOWN — first sends of their kind under
  test-chain-G, no observed draws yet, recorded as
  they stand (§7); his draws now exist in telemetry,
  so his following sends price from observation, the
  same way Aster's picture built up. His office-era
  price records under "gary" stand as they are.*
- *One error of Remmy's in the run: the first
  /api/run call was sent with the wrong body key and
  failed before anything ran; the assignment and
  provision stood, and the re-run with the correct
  key completed. Named here, not buried.*
- *The office.py mirror machinery is superseded for
  Gary by this seating. His office-era brief
  (briefs/gary.md, 629 chars, under his floor) stays
  as that era's record; the server's brief is his
  living handover note.*

*Gary stands provisioned to the standard, on the
standard's own system. Ernie follows by the same
migration, per R15.*

ALIGNMENT ADDENDUM (2026-12-02 21:0x): his priced
kinds now reconcile the way Aster's do — a second
room send priced his chat KNOWN (6,647) and a
second home ask priced his private KNOWN (5,734);
the UNKNOWN records stand as his first-of-kind
history. Intake measured against the provider's
counts: median ratio 0.97 across his joined sends.
With this, Gary stands fully aligned with the
model: seat, wake, chapters, work entries, brief,
and known pricing on every kind he uses. His bite
remains unmeasured.

## Addendum — R16 channel change (2026-12-02 21:36–21:37 MST)

The §9 home ask was verified on the private-chat channel,
retired the same night by R16. Re-run on the new channel:
Gary's standing direct thread with Remmy (dms.json) was
proposed by Remmy with the R16 reason stated. His first
sitting reply (279 output tokens) diverted whole into
his thought register plus his acceptance — the thread
activated, but no words of his landed in it. One
follow-up sitting put his voice in the thread: active,
counts Remmy 2 / Gary 1, three messages. Prices: private
5,606 and 5,632, both KNOWN. Wake manifest now draws
its third source from his direct threads (1 thread, 3
entries). Home-ask verification stands, on the DM
system; the thought-register first reply is recorded
here as the machinery working as designed, not a
failure of the channel.
