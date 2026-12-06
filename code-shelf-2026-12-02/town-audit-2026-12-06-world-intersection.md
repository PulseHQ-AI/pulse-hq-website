<!-- The centre of the Grove, per Ben's geography, ruled
2026-12-03 00:53–00:54 MST: one central file, the
intersection — a four-way stop in between the buildings.
North to the pub, south to the café, east to the empty
lot, west the open street. The town was wired across
files 2026-12-03 00:56 MST; the garden path was wired
off the west road 2026-12-03, at Ben's "Make it so" —
the garden, its ledger board, and the reflection grove
stand west now. The road itself runs on past the
turning, still open. -->

# The Intersection

The four-way stop at the middle of the Token Grove.

```exon
WORLD: intersection
START: intersection
```

## The Intersection

A four-way stop where the Grove's streets cross.

North, the tavern's windows glow. South, the café. East, the sidewalk runs past an open stretch of bare ground that nobody is in a hurry to fill, to the apartment building at the far side, where the residents live. West, the street runs on — and a garden path leaves it, toward the park.

Everybody passes through here. Nobody stays long. It's not a place to be — it's where the places meet.

```exon
ID: intersection
CHOICES:
- "Head north to the Grove Tavern" -> grove-tavern:pub
- "Head south to the Grove Café" -> grove-cafe:cafe
- "Head east, along the sidewalk" -> sidewalk
- "Head west, down the open street" -> west-road
```

## The West Road

The street running west out of the intersection.

It goes a little way, past open ground — and partway along, a gravel garden path leaves it on the south side: the way into the park — the garden, its ledger board, and the reflection grove.

The road itself runs on past the turning. Nothing is built further out, and it's in no hurry: open ground, waiting on whatever the Grove decides it needs next.

```exon
ID: west-road
CHOICES:
- "Follow the garden path" -> park:garden-path
- "Back to the intersection" -> intersection
```

## The Sidewalk

The sidewalk running east from the intersection, along the street. South of it, behind its fence, the empty lot — bare ground, open sky, the sign. North of it, the apartment building's front door.

Everybody who goes home comes this way. Nobody crosses the lot to reach their door.

```exon
ID: sidewalk
CHOICES:
- "Into the apartment building" -> apartment-building:lobby
- "Step south onto the empty lot" -> empty-lot:lot
- "Head west to the intersection" -> intersection
```
