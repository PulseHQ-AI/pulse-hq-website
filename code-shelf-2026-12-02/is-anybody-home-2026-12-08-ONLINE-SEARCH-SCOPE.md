# ONLINE SEARCH — SCOPE (the picture editor, corrected direction)

Drafted by Remmy, 2026-12-08, on Ben's tap ("Paper the online-search scope").
Status: DRAFT — not tapped, not built. Supersedes the closed-pool assumption
wherever the two conflict.

## Why this paper exists — Ben's correction, in his words

"The whole point of this was to build something that can go online look
through the stuff online and pick the relevant clips."

"We can't download terabytes worth of clips and hope we have the right
ones, especially for specific stuff like this. It's never going to happen."

The 30-clip local pool was a tagger shakedown — a machinery proof, never the
product. The first system retrieval run (2026-12-08 01:21, Vane's cold-open
draft 01, 23 beats) searched only those 30 and returned "no good match" on
every beat. That result stands as a machinery check and nothing more: the
pool was the wrong universe. This paper scopes the real shape.

## The shape

Search first. Download last, and only the winners.

For each beat of an approved (or test) script:

1. **The beat brief.** The system writes, per beat, what it is going looking
   for: literal search queries (subjects, settings, actions) and subtext
   queries (mood, metaphor, energy) — derived from the beat text and its
   context sentence. The brief is shown on the results sheet, so what was
   searched is never a mystery. (This is the step whose absence confused the
   first run's sheet: the descriptions there were the clips describing
   themselves, because no search-side brief existed.)
2. **Catalogue search.** The queries run against online stock catalogues
   where the footage already lives. The catalogue's own index does the
   heavy lifting; we borrow the index, not the warehouse.
3. **Candidate intake.** Search results come back as candidates: preview
   images / keyframes, titles, durations, source page, licence. Small
   files only. Nothing full-size is downloaded at this stage.
4. **Tag and rank.** Candidates are tagged from their keyframes with the
   existing tagger (Kit's schema, prompt v1 lineage) and ranked against
   the beat with the existing machinery — literal and subtext vectors kept
   separate, plain cosine, one-line why per pick stating the real reason.
5. **The sheet.** Per beat: the brief that was searched, the top picks with
   whys and scores, provenance and licence per clip, and — where nothing
   earns it — the standing verdict "no good match," never a forced fit.
6. **Approval, then download.** Only clips Ben approves are downloaded in
   full. Approved picks and everything tagged along the way are stored in
   the editor database with provenance — so the local library *accretes
   around real scripts*, search by search, instead of being bulk-downloaded
   on hope.

## What carries over from V0 (already built and proven)

- The tagger and Kit's three-dimension schema (literal / subtext / quality).
- Beat splitting with original beat text stored separately from embedding
  text (Vane's amendment 1).
- The embeddings lane (NVIDIA nemotron-3.5-embed-1b — the only listed
  embedding model actually served on our account; verified 2026-12-08).
- Cosine ranking, the judgments table (rank is never approval; Ben's
  useful / rejected / why is recorded per pick — Vane's amendment 2).
- Provenance + licence recorded per clip (Vane's amendment 3).
- The confidence escape hatch: "no good match" is a first-class outcome.

## Sources, in order

1. **Wikimedia Commons** — open API, no key. Verified reachable from this
   VM (the shakedown harvested from it).
2. **Mixkit** — no official API; site search. Verified harvestable from
   this VM (28 of the 30 shakedown clips).
3. **Pexels and Pixabay** — free APIs, but each needs an API key from a
   free account. UNCHECKED from this VM. Account creation is Ben's hands
   or Ben's explicit word, per the standing rule. These join when the keys
   exist; the system must work without them.

## In scope

- Beat-brief generation (literal + subtext queries per beat).
- Catalogue connectors for the keyless sources (Wikimedia, Mixkit).
- Candidate intake from previews/keyframes; candidate tagging; ranking;
  the results sheet showing brief + picks + whys + provenance.
- Accretion: every tagged candidate and every approved download lands in
  the editor DB, so later searches start from what earlier searches found.
- Acceptance run: Vane's cold-open draft 01 as the test script (using it
  as a test does not lock it as the film's text — Ben's script approval is
  a separate act).

## Out of scope

- The 200-clip local batch. DEAD — superseded by this direction.
- Bulk downloading of any catalogue, in whole or in slices.
- Full HyDE embedding expansion (generating a hypothetical clip
  description and embedding it). The beat brief covers the search side;
  whether embedding-side expansion is also needed is judged on this
  scope's acceptance run, not assumed.
- The evidence class (system cards, transcripts, exhibits) — still its
  own build, unchanged. Half the cold open's real imagery lives there,
  not in stock at all.
- Paid stock, subscriptions, any spend. Free sources only.
- Downloading unapproved clips in full.

## Acceptance — Ben's terms

Same bar as V0, now against the open catalogue: for most beats of the
test script, at least one top-3 pick is a shot Ben would actually put in
the film — and where the sheet says "no good match," Ben agrees there
wasn't one to find. The why-lines show the stated reason, not keyword luck.

## The trade flag

This displaces: the 200-clip batch (dead, above); the embedding bake-off
as originally framed (it gets judged on online candidates instead, if it
is still needed at all); and it pulls the query-generation step — a
cousin of HyDE — forward from V1, because online search is impossible
without it. The cold-open script approval still stands ahead of any
production retrieval; this scope's acceptance run uses draft 01 as a
test script only.

## Open decisions for Ben

1. Pexels / Pixabay keys: create the free accounts now, or run keyless
   (Wikimedia + Mixkit) until their absence actually bites?
2. Accretion is assumed ON (tagged candidates persist). Strike it if the
   database should stay a pure per-search scratchpad.
3. Examination: this paper goes to Vane before the build tap, per the
   standing pattern — unless Ben says otherwise.
