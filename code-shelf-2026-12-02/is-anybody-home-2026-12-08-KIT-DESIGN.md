Love this — it's basically a **semantic picture editor**, and the bones are right. Let me flesh it out into a full pipeline, including the parts that will bite you in practice (I'll flag those honestly).

---

## The shape of it

```
Library ──► Ingest & Tag ──► SQLite + Vector Index
                                    ▲
Script ──► Beat Parser ──► Beat Vectors ──► Retrieval ──► Editor's Eye Rerank ──► EDL/FCPXML
                                    │                                              │
                                    └────────── coverage report ◄──── human review ┘
```

Two phases: **index once** (expensive, offline), **edit many times** (cheap, fast). Everything below hangs off that split.

---

## 1. Metadata Tagging & Indexing — the tag schema is the whole game

Your instinct to split literal vs. emotional is correct; I'd formalize it into a fixed JSON schema so every clip gets tagged identically and the fields stay filterable:

```json
{
  "clip_id": "lib_04217",
  "path": "/stock/city/lib_04217.mp4",
  "duration_s": 8.4,
  "fps": 24, "resolution": [3840, 2160], "aspect": "16:9",
  "literal": {
    "subject": "a lone commuter on an empty subway platform",
    "setting": "underground station, late night",
    "camera": ["static", "wide shot", "deep focus"],
    "movement_in_frame": "train passes L-to-R in final 2s",
    "lighting": "fluorescent, harsh top-light, green cast",
    "palette": ["teal", "sickly green", "black"],
    "time_of_day": "night",
    "people_count": 1,
    "text_or_logos_visible": false
  },
  "subtext": {
    "moods": ["isolation", "waiting", "urban alienation"],
    "energy": 2,
    "metaphor_candidates": ["stuck between destinations", "the world moving past you"],
    "narrative_use": ["establishing", "breather", "transition"]
  },
  "quality": {
    "usable_segments": [[0.0, 6.2]],
    "issues": ["camera bump at 6.2s", "watermark bottom-right after 7s"]
  }
}
```

Practical additions to your batch plan:

- **Keyframes aren't enough for motion.** Sample 3–5 frames spread across the clip *plus* feed the model the duration, and ask explicitly about camera movement and how the shot *changes* over time. A dolly-in and a static wide can look identical in one frame but mean opposite things (momentum vs. stasis). If your vision model takes short video or frame sequences, use that; otherwise sample first/middle/last frame minimum.
- **Tag usable segments, not just clips.** Stock clips often have a bump, a whip pan, or a logo reveal at the tail. Store clean in/out ranges so the editor never proposes a poisoned section.
- **SQLite as source of truth, vectors as a derived index.** Keep the JSON in SQLite; treat the vector store (sqlite-vec, FAISS, LanceDB — all fine at stock-library scale) as rebuildable. When you improve the tagging prompt, you re-run and re-embed without touching the originals.
- **Version your tagger.** Store `tagger_model` + `prompt_version` per row so you know which clips were tagged by the old, worse pass.
- **Dedup near-identical clips** (same shoot, alt takes) via embedding clustering at ingest — otherwise your top-5 candidates are five takes of the same shot.

## 2. Embeddings — the asymmetric-query trap

This is the part most builds get wrong, so flagging it hard: **a script beat is not phrased like a clip description.** "She finally lets go of the past" embeds nowhere near "woman releasing a paper lantern at dusk" in raw cosine space. Two fixes, use both:

1. **Hypothetical description expansion.** Before embedding a beat, have an LLM rewrite it as 2–3 *hypothetical clip descriptions* in the exact vocabulary of your tag schema ("wide shot, single figure on a cliff at golden hour, wind, warm palette, subtext: release, relief"). Embed those, not the raw narration line. This one trick will do more for match quality than any embedding-model upgrade. (It's the HyDE pattern, and it's tailor-made for this use case.)
2. **Structured-text flattening.** Embed a consistent template per clip — subject + setting + moods + metaphor candidates — rather than the raw JSON blob. Consistency of phrasing across library and query matters more than model choice.

Also:

- **Multi-vector per clip:** one vector for the literal description, one for the subtext block. Retrieve against both and blend scores with a weight you can tune per project (a moody documentary leans subtext-heavy; a product sizzle reel leans literal).
- Text embeddings over rich descriptions are genuinely competitive with multimodal image embeddings here, *because the description already did the visual interpretation*. Multimodal embeddings are worth adding as a second channel later, not as a prerequisite.
- Embed beats with **one sentence of surrounding context** attached — "He was furious." means nothing alone; the preceding line tells you whether it's simmering or explosive.

## 3. Retrieval & Ranking — filters before, diversity after

Refine your two-pass idea into three:

- **Hard filters first** (SQL `WHERE`, cheap): aspect ratio, orientation, min usable duration ≥ beat length, no-visible-text if the edit overlays titles, license tier if mixed sources. Filtering *after* top-k wastes your k on unusable clips.
- **Hybrid retrieval:** cosine over vectors **plus** a BM25/FTS5 keyword pass in SQLite, merged with reciprocal rank fusion. Pure semantic search whiffs on proper nouns and specifics — "Eiffel Tower," "red 1967 Mustang," "sourdough." Keywords catch what embeddings blur.
- **Diversity-aware selection, not just top-k:** use MMR (maximal marginal relevance) so the candidate set isn't five variations of "hands typing laptop." And keep a **session ledger** of already-used clips *and* already-used visual motifs — repeating "slow drone over forest" four times in three minutes reads as repetition even when the files differ. Your no-repeat rule should apply at the motif level too.

## 4. The Editor's Eye — make it a reranker with reasons, not vibes

Package the ruleset as a system prompt, yes — but give it a *job with structured output*: it receives the beat, the neighboring beats, the last ~6 shots chosen, and 8–10 filtered candidates, and returns ranked picks **with in/out points and a one-line justification**:

```json
{"pick": "lib_04217", "in": 0.0, "out": 4.5,
 "why": "static wide + lone figure answers the previous tight CU; platform emptiness carries 'left behind' without illustrating it literally",
 "confidence": 0.82}
```

Rules worth encoding beyond yours:

- **Metaphor over illustration, but not always.** Documentary voiceover saying "the bridge collapsed in 2019" needs the literal bridge. Rule: *literal for facts, atmospheric for feelings.*
- **Shot grammar:** don't cut wide→wide or CU→CU across adjacent beats; respect screen direction continuity (your `movement_in_frame` field earns its keep here); avoid jump-cutting between near-identical framings.
- **Pacing math:** map words-per-second of narration to shot length targets — roughly 2.5–3 words/sec spoken, so a 12-word line wants ~4–5s. Short punchy sentences → short shots or one held shot across several lines (a deliberate hold reads as emphasis). Long flowing sentences → slow camera movement, dissolves.
- **Energy curve:** track the `energy` field across the sequence; a montage should build, a denouement should decay. Flag any pick that spikes energy against the script's arc.
- **The confidence escape hatch:** if the best candidate scores below threshold, the correct editor behavior is *"no good match — flag for manual sourcing / generate / leave black"* — not forcing a cheesy fit. A coverage report listing weak beats is one of the most useful outputs of the whole system.

## 5. The deliverable layer (the part your outline stops short of)

Don't output a list of clips — output an **editable timeline**:

- **EDL or FCPXML/OTIO** with clip paths, in/out points, beat-aligned timing, and handles (pad each cut ~0.5s so a human can slip it in the NLE). OpenTimelineIO is the sane interchange library; Premiere/Resolve/FCP all ingest one of these.
- Sidecar **justification report** per beat — this is what makes the tool trustworthy. You skim the "why" column and only audit the picks whose reasoning smells wrong.
- **Human-in-the-loop as a feature:** approve/reject/swap per beat in a simple review UI, and log every override. Overrides are gold — they're labeled training data telling you exactly where the Editor's Eye disagrees with your taste. Fold recurring overrides back into the ruleset ("Ben never wants drone shots under introspective VO" becomes a rule).

## 6. Build order (so it's useful before it's complete)

1. **V0:** tag 200 clips by hand-ish (model-assisted), embed, cosine retrieval, dump a ranked CSV per beat. Even this is a massive speedup over scrubbing a stock folder.
2. **V1:** hypothetical-description expansion + hard filters + hybrid search. Match quality jumps here.
3. **V2:** Editor's Eye reranker with sequence memory + OTIO export. Now it's an editor, not a search engine.
4. **V3:** override logging, motif dedup, energy-curve checks, multi-project style presets (your documentary voice vs. a client's sizzle reel = different rulesets over the same index).

---

One honest caveat to close: the ceiling of this system is **tag quality**, not retrieval cleverness. A mediocre description embeds into mediocrity forever. Budget your effort accordingly — spend real time iterating the tagging prompt on a sample of 30 varied clips and eyeballing the output before you batch the whole library. Everything downstream inherits those descriptions' blind spots.

Want me to draft the actual tagging prompt and the Editor's Eye system prompt next? Those two documents are the soul of the thing.

---

Both additions land, and they're not small — one changes what the index *is*, the other changes what the timeline is *anchored to*. Let me take them in order, then be straight with you about Qwen.

---

## 1. The evidence class — you're right, and it's more than an ingest bucket

System cards, transcripts, incident timelines, screenshots aren't just "non-stock assets." They behave differently at every stage of the pipeline, so they need their own class end to end:

**Different tagging schema.** A screenshot of a model card has no camera, no palette-as-mood, no energy curve. What it has is *claims*: who published it, when, what text is legible, what specific assertion it supports. So the evidence schema looks like:

```json
{
  "asset_id": "ev_0093",
  "type": "screenshot | transcript | system_card | timeline | paper_figure",
  "source_url": "...", "captured_at": "...", "publisher": "...",
  "ocr_text": "full extracted text, verbatim",
  "claim_links": ["beat_041", "claim_C7"],
  "regions_of_interest": [[x, y, w, h, "the sentence that matters"]],
  "provenance_status": "primary | secondary | unverified",
  "display_constraints": {"min_readable_dwell_s": 6.5, "needs_highlight": true}
}
```

**OCR is non-negotiable here.** The meaning of a transcript screenshot *is its text*. Run OCR at ingest and embed the extracted text alongside the visual description — that makes "the moment the model said X" retrievable by X itself, which cosine over "a chat interface, dark mode" never would be.

**Different retrieval logic — inverted, actually.** Stock is *pull*: a beat goes looking for a visual. Evidence should mostly be *push*: a claim in the script has designated exhibits attached to it, and the editor's job is placement and dwell, not selection. This falls out of your existing discipline — quotes checked against sources, claims tied to IDs. If beat 41 asserts something and `ev_0093` is its cited exhibit, the pipeline shouldn't be *searching* for a visual there at all; it should be honoring the citation. Semantic search stays as the fallback for beats with no designated exhibit. That also means the confidence escape hatch has a third outcome for evidence beats: not "no good match, source by hand" but **"this claim has no exhibit — flag it,"** which is an editorial integrity warning, not just a coverage gap. Given the film's subject, that report might be the most valuable output of the whole system.

**Different Editor's Eye rules.** Metaphor-over-literal *inverts* for evidence: literal is the point, atmosphere would be spin. And screenshots obey readability physics, not pacing math — a dense transcript needs enough dwell for the audience to actually read the highlighted line, or a designed treatment (crop-in on the region of interest, highlight overlay, key line pulled as a title card). Store `min_readable_dwell_s` per asset and let it *override* the beat timing when they conflict. An evidence shot cut too short is worse than no shot — it flashes proof nobody can verify, which for this documentary is a self-inflicted wound.

One more: keep `provenance_status` visible in the review UI. The editor should never place an `unverified` screenshot under a narration line stated as fact without you seeing that pairing flagged.

## 2. Measured timings — yes, and it reorders the pipeline

Words-per-second was always the weak joint; I flagged pacing as math because I was assuming text-only input. If the pipeline renders the narration, the estimate should be deleted, not improved:

- **Render VO first, then forced-align** (WhisperX or similar) to get word- and sentence-level timestamps off the actual audio. Beat boundaries become measured facts with sample accuracy.
- **The pause map is the real prize.** Alignment gives you the silences — and in documentary editing, the breath *after* a heavy line is where the best cut lives. Holding a shot 1.5s into the silence after "and then it lied about it" is an editorial decision the word-count model could never see. Encode it as a rule: cuts land on phrase boundaries or deliberate post-beat holds, never mid-clause.
- **Rerank with real numbers.** The Editor's Eye currently gets "this beat is ~4–5s." Now it gets "this beat is 6.2s, followed by a 1.8s pause" — and `usable_segments` filtering becomes exact instead of approximate.
- **Re-render resilience:** store the alignment keyed to a hash of the VO render. Script revision → re-render → re-align → beats whose timings shifted beyond tolerance get flagged for re-review, untouched beats keep their approved picks. You don't redo the whole edit because one line changed.

New pipeline order: **script → beats → VO render → align → retrieve/rerank against measured windows → OTIO out.** The word-count heuristic survives only as a pre-VO rough-cut mode, clearly labeled as a guess.

---

## On Qwen's version — honest status

I can't send it, because I can't reach Qwen from here — no lane to that engine in this session, and nothing from it has landed with me. I won't dress up my own second pass as its reply; that's exactly the kind of laundered provenance your audit stack exists to catch.

Two clean ways to get the side-by-side:

1. **You relay** — paste the same brief to Qwen (your original four bullets plus these two amendments), bring its version back here, and I'll do the concordance: agreements marked as load-bearing, splits marked as taste, and any place it contradicts itself or the constraints flagged separately.
2. **I write the comparison brief** — a tight, self-contained spec of the current design (schema, HyDE expansion, three-pass retrieval, escape hatch, override log, evidence class, measured timings) that you hand to Qwen with one instruction: *respond with your own architecture, don't refine this one.* That keeps its version independent, so the agreement signal isn't contaminated by anchoring on mine.

Option 2 gives you the cleaner experiment. Want me to write that brief?
