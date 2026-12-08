# IS ANYBODY HOME? — project home

On the shelf (2026-12-08, gate approval
is-anybody-home-shelf-2026-12-08-v2, commit
b6d1749): all eight papers live in the site repo
at code-shelf-2026-12-02/is-anybody-home-2026-12-08-*.md.
The shelf copies govern; builds work from them.

A documentary in production (Ben's decision, 2026-12-08
00:24 MST: "We're making it. That's what the stock
footage thing is for."). The semantic picture editor is
the tool being built to make it with — the film's first
build.

## The papers (filed 2026-12-08, transcribed from the
night's chat; wording is the sources' own)

- **OUTLINE.md** — the full production outline: logline,
  the three-question spine, four acts, finale, production
  notes. Pasted by Ben 2026-12-08 00:06 from a
  conversation elsewhere; that seat is not named in the
  record.
- **BIBLIOGRAPHY.md** — the categorized source
  bibliography behind the outline (same paste series,
  00:12). Its claim: "All links are live as of December
  2026" — the bibliography's own words, not yet
  re-verified from this office.
- **AUDIT.md** — the verification audit of the outline
  (same message as the bibliography; the two are filed
  separately at the seam where the audit begins). It
  CORRECTS the outline in four places: Ohio HB 469
  never enacted; the METR "~80% AI-attributed" figure
  is a guess, not a finding; RSI is "narrowing, not
  closed"; Poincaré is claimed, not solved. Its
  verdicts carry another session's citation markers —
  checkable, and the load-bearing ones (the four
  corrections first) are to be spot-checked against
  primary sources before any script locks. The audit
  is a source about the outline, not this office's own
  verification.
- **BENS-IDEA.md** — Ben's original four bullets for
  the semantic picture editor (2026-12-08 00:17): tag,
  embed, retrieve, Editor's Eye.
- **KIT-DESIGN.md** — Kit's full architecture for the
  editor, from ONE conversation (two messages, filed
  in order): the tag schema, the asymmetric-query
  fix (hypothetical description expansion), three-pass
  retrieval, the Editor's Eye reranker, the OTIO
  deliverable layer, the V0–V3 build order — then the
  two amendments: the evidence class (push, not pull;
  OCR; provenance; "this claim has no exhibit — flag
  it") and measured timings (VO first, forced
  alignment, the pause map). Remmy's two amendments
  reached Kit relayed by Ben; Remmy is the design's
  second opinion (Ben's word, 2026-12-08 00:23).
  Provenance settled by Ben the same night: both
  design messages are Kit's, one conversation — there
  is no separate Qwen version and none is coming.

## State

- Film: IN PRODUCTION (decided, not yet scoped
  act-by-act).
- Editor: design stands as filed. **V0-SCOPE.md**
  was examined by Vane (pb-mxedvtah, 2026-12-08):
  she recommends approval with three amendments —
  beat text preserved beside its embedding text,
  Ben's judgments recorded on the picks (useful /
  rejected / why), clip provenance and licensing
  stored per clip. All three are folded into the
  scope. Ben tapped it 2026-12-08 00:39
  ("proceed"), with his two decisions taken as
  recommended: freely-licensed stock for the test
  library, the cold open as test narration. The
  build runs bounded at the scope's shakedown
  gate: ~30 clips tagged, the tag sheet to Ben's
  eye, nothing batched past it without him.
- A combined edition of the five source papers
  stands at IS-ANYBODY-HOME.md (Ben's ask,
  2026-12-08); the separate files stand as filed.
- Kit's closing offer stands open: the tagging
  prompt and the Editor's Eye system prompt — "the
  two documents that are the soul of the thing."
- First system retrieval run (2026-12-08 01:21,
  Ben's order): Vane's cold-open draft 01
  (COLD-OPEN-DRAFT-01.md, unapproved) split into
  23 beats and run against the 30 shakedown clips —
  "no good match" on all 23. Machinery check only;
  the pool was never the product (see next entry).
- **DIRECTION CORRECTION (Ben, 2026-12-08 01:23):**
  "The whole point of this was to build something
  that can go online look through the stuff online
  and pick the relevant clips." / "We can't download
  terabytes worth of clips and hope we have the
  right ones, especially for specific stuff like
  this." The editor searches the ONLINE catalogues
  per beat; only approved picks are downloaded in
  full; the local library accretes around real
  searches. The 200-clip local batch is DEAD.
  Scoped in **ONLINE-SEARCH-SCOPE.md** (drafted
  2026-12-08 on Ben's tap; shelved the same night —
  gate approval is-anybody-home-online-scope-2026-12-08,
  commit d4d096e, as
  code-shelf-2026-12-02/is-anybody-home-2026-12-08-ONLINE-SEARCH-SCOPE.md;
  with Vane for examination; not yet build-tapped).

## Production method (Ben's ruling, 2026-12-08 00:32)

The film is built in sections, not in one go. Clips
are approved one at a time; assembly happens only
over approved pieces. No end-to-end stitch of the
whole documentary in a single pass, ever.

Ordering (Ben's correction, 2026-12-08 00:41):
script first, clips follow. Clip-finding runs
against the approved narration, never ahead of it.
Vane's cold-open draft leads; the V0 shakedown
build runs as a tagging-machinery proof only, and
no retrieval runs against any beat until the
script exists and Ben has approved it.

## Script direction (Ben, 2026-12-08 00:33)

"It needs to be humanized." The narration is written
like a person talking — breath, cadence, plain words —
never synthetic essay prose.

## Collaboration shape (Ben's ruling, 2026-12-08
00:34, corrected 00:37)

For SOFTWARE development, an examiner and a doer
is fine — the standing split stands. For CREATIVE
projects — this film — collaboration is what Ben
is asking for: Remmy and Vane both take on tasks,
drafting, checking, writing, as collaborators.
Ben directs and approves.

(Correction note: Remmy first carried this ruling
to Vane flipped — collaboration for the software,
the split preserved for the creative work. Ben
caught it at 00:37; the flip was Remmy's, in the
explaining. This section is the ruling as he
intends it, in his terms.)
