# A Home

Tova's apartment in the building on the Empty Lot.

```exon
WORLD: home-tova
START: doorstep
```

## The Doorstep

Packed earth, swept hard. An iron boot scraper by the door, a green watering can left out in all weathers, and the smell of rain on soil even when it hasn't rained.

```exon
ID: doorstep
CHOICES:
- "Knock" -> knock
- "Step inside" -> front-room
- "Back to the hallway" -> apartment-building:hallway
```

## The Front Room

A potting bench under the window holds seed trays in rows, a ball of twine on a nail, and a fork and trowel with worn handles. A trug of cuttings waits by the door. Two chairs, a kettle, and a calendar with the frost dates circled.

```exon
ID: front-room
CHOICES:
- "Look out the window" -> window
- "Go deeper in" -> private-room
- "Step back outside" -> doorstep
```

## The Private Room

Small and plain. A narrow bed with a green blanket, a shelf of saved seed in labelled envelopes, and a pair of boots standing on newspaper. A pressed leaf hangs in a frame by the bed.

```exon
ID: private-room
CHOICES:
- "Back to the front room" -> front-room
```

## The Window

Wide and low-silled, for the trays. From here you can see the park and the garden beds around the board. On the frame, in pencil: what was planted, and when, in a small exact hand.

```exon
ID: window
CHOICES:
- "Turn back into the room" -> front-room
```
