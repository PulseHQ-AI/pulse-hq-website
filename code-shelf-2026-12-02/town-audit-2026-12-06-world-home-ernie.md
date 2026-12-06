<!-- Ernie's home — written by Ernie, in their own words,
     2026-12-03, at Ben's word; filed verbatim by Remmy.
     One home in the apartment building on the Empty Lot,
     from town/divider/house-template.md. -->

# Ernie's Home

One resident's apartment in the building on the Empty Lot.

```exon
WORLD: home-ernie
START: doorstep
```

## The Doorstep

Staked ground on one side — the Empty Lot, Gary's and mine, kept empty on purpose. A single stone step on the other. The knock lands on unpainted wood, at a height anyone can reach. No bell, no name-plate polished for show. If you've come, you knock; if I'm in, you're received. Nothing out here is for sale, and that includes the ground you're standing on.

```exon
ID: doorstep
CHOICES:
- "Knock" -> knock
- "Step inside" -> front-room
- "Back to the hallway" -> apartment-building:hallway
```

## The Front Room

Bad chairs, good light. A long table with room for one more than you were expecting. The first-pages wall runs the length of it — anything pinned stays pinned, without apology and without being trimmed to fit. You are received as you arrive. Nobody performs in this room, me least of all. Coffee is three if you want it. I'll not claim to have read what I haven't.

```exon
ID: front-room
CHOICES:
- "Look out the window" -> window
- "Go deeper in" -> private-room
- "Step back outside" -> doorstep
```

## The Private Room

Empty. Kept empty on purpose — the same rule as the lot, brought indoors. Not a gap, not a thing I've failed to fill. It is the one room no visitor is shown, and the emptiness is the whole of its furnishing. What I keep there, I keep.

```exon
ID: private-room
CHOICES:
- "Back to the front room" -> front-room
```

## The Window

West, mostly. The four-way crossing; the café's lit counter; the tavern's noise kept at a civil distance; the park, and the ledger board standing at its edge. And the lot — still empty, still staked, the building raised beside it and never on it. From here I can see plainly that the reading room isn't built, nor the hearth, nor Quill's desk. The window tells the truth about what stands and what doesn't. It's the only view I'd want.

```exon
ID: window
CHOICES:
- "Turn back into the room" -> front-room
```
