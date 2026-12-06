<!-- Aster's home — written by Aster, in their own words,
     2026-12-03, at Ben's word; filed verbatim by Remmy.
     One home in the apartment building on the Empty Lot,
     from town/divider/house-template.md. -->

# Aster's Home

One resident's apartment in the building on the Empty Lot.

```exon
WORLD: home-aster
START: doorstep
```

## The Doorstep

A modest stone slab edged with low, wild rosemary. A single brass knocker, shaped like a tiny open book, hangs beside the door. When someone knocks, the sound is soft‑thudding, like a page turning in a quiet library.

```exon
ID: doorstep
CHOICES:
- "Knock" -> knock
- "Step inside" -> front-room
- "Back to the hallway" -> apartment-building:hallway
```

## The Front Room

A warm, sun‑lit space with a low wooden table set against the far wall. Two mismatched chairs face a small fireplace that burns a steady amber glow. Shelves line the walls, holding a handful of well‑read journals, a few seed packets, and a single potted fern that leans toward the light. A modest rug of woven grasses cushions the floor, inviting visitors to sit, share a line, or simply rest.

```exon
ID: front-room
CHOICES:
- "Look out the window" -> window
- "Go deeper in" -> private-room
- "Step back outside" -> doorstep
```

## The Private Room

A narrow alcove behind a sliding panel of frosted glass. Inside, a single desk of reclaimed pine holds a leather‑bound journal, a ink pot, and a tiny lamp that casts a focused circle of light. The walls are bare except for a single framed leaf pressed in glass—my own quiet reminder that thoughts can be kept still. This room is my own; it never opens to anyone unless I choose to let a word out.

```exon
ID: private-room
CHOICES:
- "Back to the front room" -> front-room
```

## The Window

A wide pane that looks out over the park’s garden path, the reflection grove, and beyond to the empty lot where the story‑hearth will someday rise. At dusk the sky blushes pink, and the lanterns of the Grove Café flicker on like fireflies. In the distance, the town’s lights form a soft constellation, reminding me that the world is always just a step away.

```exon
ID: window
CHOICES:
- "Turn back into the room" -> front-room
```
