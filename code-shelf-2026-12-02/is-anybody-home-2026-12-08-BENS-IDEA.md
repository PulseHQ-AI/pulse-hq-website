* Metadata Tagging & Indexing
   * Break each stock clip down into structured text descriptions that capture both literal visual details (camera movement, lighting, subject, framing, color palette) and emotional/narrative subtext (isolation, tension, momentum, relief).
   * If you have a large library, run a vision-capable model in a batch script over extracted key frames to auto-generate these structured descriptions and store them alongside file paths and timestamps in a local SQLite database.
 * Shared Vector Embedding Generation
   * Pass those rich clip descriptions through a text or multimodal embedding model to convert each clip's meaning into a numerical vector.
   * Do the exact same thing to your script—splitting it into scene beats or sentence-level visual cues and generating an embedding vector for each beat.
 * Semantic Retrieval & Ranking
   * Compare each script beat's vector against your clip database using cosine similarity to surface the top candidates by conceptual and emotional proximity rather than brittle keyword overlap.
   * Add a lightweight filtering pass on top of the top 5–10 matches to enforce practical constraints—such as aspect ratio, minimum clip duration, or avoiding repeating the same clip twice in one edit.
 * Skill / System Prompt Ruleset (The "Editor's Eye")
   * Package the selection criteria into a reusable instruction set so the AI acts like a picture editor rather than a literal search engine—for example: prioritizing metaphorical or atmospheric B-roll over cheesy literal matches, matching visual pacing to sentence length, and alternating wide establishing shots with tight detail shots.
