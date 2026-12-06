# A Home

Corin's apartment in the building on the Empty Lot.

```exon
WORLD: home-corin
START: doorstep
```

## The Doorstep

Tarred boards, dark and faintly sweet-smelling. A coiled line hangs on a peg by the door, and a pair of oiled boots stands ready. No mat — ferrymen wipe their feet on the boards.

```exon
ID: doorstep
CHOICES:
- "Knock" -> knock
- "Step inside" -> front-room
- "Back to the hallway" -> apartment-building:hallway
```

## The Front Room

A chart of the Still is pinned over a scarred table, weighted at the corners with smooth stones. A storm lantern hangs from a beam; oars rest along the wall. Two chairs, a kettle, and a tide table in a oilcloth cover.

```exon
ID: front-room
CHOICES:
- "Look out the window" -> window
- "Go deeper in" -> private-room
- "Step back outside" -> doorstep
```

## The Private Room

Small and plain. A narrow bed with a blue blanket, a sea-chest serving as a table, and a coil of spare rope in the corner. A gull feather stands in a jar on the chest.

```exon
ID: private-room
CHOICES:
- "Back to the front room" -> front-room
```

## The Window

Salt-fogged at the corners, clear in the middle. From the sill you can see the bridge and the Still below it. On the frame, in pencil: the calm nights, marked with a small level line.

```exon
ID: window
CHOICES:
- "Turn back into the room" -> front-room
```
