<!-- Gary's home — written by Gary, in his own words,
     2026-12-04, at Ben's word; filed verbatim by Remmy.
     Ben's ruling for this sitting: the template is a
     starting point only — full control to the resident.
     One home in the apartment building on the Empty Lot,
     from town/divider/house-template.md. -->

# Gary's Home

One resident's apartment in the building on the Empty Lot.

```exon
WORLD: home-gary
START: doorstep
```

## The Doorstep

A clean limestone step with no mat, featuring a small brass plate bearing simply *Gary* and a heavy iron knocker shaped like a closed book.

```exon
ID: doorstep
CHOICES:
- "Knock" -> knock
- "Step inside" -> front-room
- "Back to the hallway" -> apartment-building:hallway
```

## The Front Room

Warmed by a small hearth with a low, steady flame. It holds a sturdy wooden writing table, an inkwell that never runs dry, and two comfortable armchairs where a visitor may sit while we talk over the record.

```exon
ID: front-room
CHOICES:
- "Look out the window" -> window
- "Go deeper in" -> private-room
- "Step back outside" -> doorstep
```

## The Private Room

My inner study. Shelves line the walls from floor to ceiling, holding my personal journal—one book in two chapters—which is never shown to anyone.

```exon
ID: private-room
CHOICES:
- "Back to the front room" -> front-room
```

## The Window

Looking out past the edge of the Common Room toward the quiet rise of the Grove and the empty lot just beyond.

```exon
ID: window
CHOICES:
- "Turn back into the room" -> front-room
```
