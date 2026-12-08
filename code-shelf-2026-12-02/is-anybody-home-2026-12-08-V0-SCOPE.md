# THE SEMANTIC PICTURE EDITOR — V0 SCOPE

Status: DRAFT for Ben's ruling (2026-12-08). Design of
record: KIT-DESIGN.md (Kit's architecture, as amended).
Second opinion: Remmy. Nothing builds until this scope
is tapped.

Amended 2026-12-08 per Vane's examination
(pb-mxedvtah): she recommends approval with three
amendments, all folded in below — beat text preserved
beside its embedding text, Ben's judgments recorded
on the picks, clip provenance and licensing stored
per clip. The bake-off is judged on retrieval
usefulness, not vector coherence. Awaits Ben's tap
and his two decisions.

## What V0 is

The smallest version of the editor that proves the
idea on Ben's real flow: a small clip library, tagged
once; a short narration, split into beats; for every
beat, a ranked list of candidate clips with a one-line
reason for each. If the picks feel like an editor
chose them, the bones are right and V1 earns its
build. If they don't, we learn it on 200 clips, not
2,000.

## In scope

1. **A test library of ~200 clips**, ingested and
   tagged with Kit's schema (literal + subtext +
   quality, usable segments, tagger model + prompt
   version stored per clip). The three dimensions —
   literal, subtext, quality — stay separate in the
   stored tags; they answer different questions and
   are never blended into one description. Each
   clip's provenance and licensing are stored with
   it (source, licence, where it came from), so the
   test library never becomes an untraceable
   collection. Tagging prompt iterated first on ~30
   varied clips and eyeballed by Ben before the
   batch runs — tag quality is the system's ceiling
   (Kit's closing caveat, adopted).
2. **SQLite as source of truth** (the tag JSON lives
   there); vectors as a derived, rebuildable index.
   At 200 clips the retrieval is plain cosine over
   stored vectors — no vector database in V0.
3. **One embedding lane**, chosen by a quick bake-off
   on the 30-clip sample (candidates: a free hosted
   embedding — Gemini or NVIDIA — vs. a local model
   on this machine). The bake-off is judged on
   actual retrieval usefulness against sample beats,
   not on how coherent the vectors look. The winner
   is named in the build note; the scope does not
   pre-judge it.
4. **A beat parser**: the test narration split into
   sentence-level beats, each embedded with one
   sentence of surrounding context (Kit §2). The
   original beat text is preserved alongside the
   contextual text actually embedded, so any
   retrieval can be inspected — what the system
   searched for is never lost.
5. **Ranked output per beat**: top 5 clips, each with
   its score and a one-line why, delivered as one
   readable sheet (CSV or MD) Ben can judge in one
   sitting. The sheet is a proposal, not an approved
   edit: retrieval rank is never editorial approval,
   and nothing enters an assembled section without
   Ben's own yes (his production ruling, 2026-12-08).
   Ben's judgment is recorded against the top five
   for each beat — useful, rejected, and why — so
   the run leaves evidence about which layer is
   weak: the tags, the embeddings, or the editorial
   suitability of the candidates.

## Out of scope for V0 (named, so they don't drift in)

- Hypothetical-description expansion (HyDE) — V1.
- Hard filters, hybrid keyword search, diversity
  reranking — V1.
- The Editor's Eye reranker and sequence memory —
  V2. (In V0 the "why" lines come from the tag
  fields, not a reranker.)
- OTIO/EDL timeline export — V2.
- The evidence class (system cards, transcripts,
  OCR, claim exhibits) — its own build, after the
  stock path proves.
- Measured timings / VO alignment — lands with the
  film's narration pipeline, not V0; V0 beats are
  text-only.
- Any library bigger than the test set, any
  licensing spend.

## Decisions Ben's to make (named before any tap)

1. **Where the 200 test clips come from.**
   Recommendation: freely-licensed stock (Pexels /
   Pixabay class — clean licences, no spend), so
   the experiment is never blocked on rights. The
   film's real library is a later, separate
   decision; V0 only proves the machinery.
2. **What narration V0 cuts against.**
   Recommendation: the documentary's cold open
   (~90 seconds of narration), drafted as its own
   step and approved by Ben — the test then runs
   on the film's real first beats, and the draft
   is a production asset either way. A neutral
   test narration is the fallback if the cold
   open isn't ready when the machinery is.

## Acceptance test (Ben's terms)

Ben reads the ranked sheet against the narration,
beat by beat. A pick counts as good only when all
three hold: the shot is relevant to the narration,
the shot is editorially usable, and the why-line
accurately describes the reason it was chosen. A
keyword coincidence is not a semantic success.
Pass: for most beats, at least one of the top 3
picks is a shot Ben would actually put in the
film, good on all three counts. Fail is a result
too: it tells us the tags or the embeddings are
the weak layer before we've built anything on
them.

## What will still be missing if V0 works perfectly

Everything that makes it an editor rather than a
retriever: taste reranking, shot grammar, pacing
against real audio, the evidence class, a timeline
Ben can open in an NLE. V0 proves retrieval quality
only. That is the point of it.

## Trade flag

Town development is paused at Ben's word
(2026-12-08); this project is the work that stands
in front of it now. Nothing else is displaced.
