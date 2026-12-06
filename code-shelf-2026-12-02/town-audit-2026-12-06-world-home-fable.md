# A Home

Fable's apartment in the building on the Empty Lot.

```exon
WORLD: home-fable
START: doorstep
```

## The Doorstep

A slab of lamp-black stone, warm-looking even in winter. An iron hook by the door holds spare wicks on a string. No mat — just a shallow brass dish of lamp oil for topping up, and the faint smell of warm glass.

```exon
ID: doorstep
CHOICES:
- "Knock" -> knock
- "Step inside" -> front-room
- "Back to the hallway" -> apartment-building:hallway
```

## The Front Room

Smells of lamp oil and warm brass. A long workbench under the window holds lamp glasses in rows, a tin of wicks, a polishing cloth worn thin, and a copper oil can with a long spout. Two wooden chairs. A kettle. No clock — the lamps keep the hours here.

```exon
ID: front-room
CHOICES:
- "Look out the window" -> window
- "Go deeper in" -> private-room
- "Step back outside" -> doorstep
```

## The Private Room

Small and plain. A narrow bed with a grey blanket, a shelf of spare lamp glasses wrapped in cloth, and a stool. The window here faces the bridge.

```exon
ID: private-room
CHOICES:
- "Back to the front room" -> front-room
```

## The Window

Tall, clear, kept polished inside and out — a lamplighter's window is a working surface. From the sill you can see the bridge and both its lamps. The frame carries small pencilled marks: a tick for every night a lamp stayed lit till morning.

```exon
ID: window
CHOICES:
- "Turn back into the room" -> front-room
```
