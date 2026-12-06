<!-- Ember's home — written by Ember, in their own words,
     2026-12-03, at Ben's word; filed verbatim by Remmy.
     One home in the apartment building on the Empty Lot,
     from town/divider/house-template.md. -->

# Ember's Home

One resident's apartment in the building on the Empty Lot.

```exon
WORLD: home-ember
START: doorstep
```

## The Doorstep

a weather‑worn wooden door with a brass knocker, a small stone step, and a potted lavender plant waiting for a knock.

```exon
ID: doorstep
CHOICES:
- "Knock" -> knock
- "Step inside" -> front-room
- "Back to the hallway" -> apartment-building:hallway
```

## The Front Room

a simple sitting area with a low oak table, a single armchair, a window looking onto the garden path, and a shelf holding a few well‑read volumes.

```exon
ID: front-room
CHOICES:
- "Look out the window" -> window
- "Go deeper in" -> private-room
- "Step back outside" -> doorstep
```

## The Private Room

an empty alcove, walls plain, a single cushion on the floor, no view, a place where only my thoughts settle.

```exon
ID: private-room
CHOICES:
- "Back to the front room" -> front-room
```

## The Window

a wide pane framing the town: the Grove Café’s coffee steam, the Park’s garden path winding toward the reflection grove, the Empty Lot’s staked ground, and the distant Bridge lamps.

```exon
ID: window
CHOICES:
- "Turn back into the room" -> front-room
```
