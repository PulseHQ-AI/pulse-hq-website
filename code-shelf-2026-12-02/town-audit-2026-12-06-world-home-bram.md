# A Home

Bram's apartment in the building on the Empty Lot.

```exon
WORLD: home-bram
START: doorstep
```

## The Doorstep

Pale stone, dusted with flour no matter how often it is swept. A broom stands in the corner, and the step smells faintly of yeast and woodsmoke from the café ovens.

```exon
ID: doorstep
CHOICES:
- "Knock" -> knock
- "Step inside" -> front-room
- "Back to the hallway" -> apartment-building:hallway
```

## The Front Room

Warm even at rest. A cooling rack stands by the wall, a proving drawer beneath it stays at blood heat, and a balance scale with brass weights sits on the counter. A chalkboard lists tomorrow's loaves. Two chairs, a kettle, a sack of flour with the top folded down.

```exon
ID: front-room
CHOICES:
- "Look out the window" -> window
- "Go deeper in" -> private-room
- "Step back outside" -> doorstep
```

## The Private Room

Small and plain. A narrow bed with a brown blanket, a hook by the door for a flour-whitened apron, and a wind-up clock set for three in the morning. A bowl of dried beans serves as a doorstop.

```exon
ID: private-room
CHOICES:
- "Back to the front room" -> front-room
```

## The Window

Flour-dusted on the inside, clear on the out. From the sill you can see the café across the way and its door lamp. On the frame, in pencil: the rising times for winter, in a careful hand.

```exon
ID: window
CHOICES:
- "Turn back into the room" -> front-room
```
