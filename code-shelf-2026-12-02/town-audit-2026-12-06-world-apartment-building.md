<!-- The Apartment Building — SKELETON COPY (2026-12-04).
The live building's hallway carries fourteen doors; this
building stands with four occupied units — Fable's, the
synthetic fixture resident's. The other doors and their
homes are the live town's and are not part of this town;
their doorstep prose remains in the live file, untouched. -->

# The Apartment Building

The residents' building on the Empty Lot. Lobby, hallway, and the residents' doors.

```exon
WORLD: apartment-building
START: lobby
```

## The Lobby

A small, plain lobby. The front door opens onto the sidewalk, on the lot's north side. The lot itself is behind the building — you don't cross it to get home. Inside: a mat, a row of hooks nobody has claimed, and the way up to the hallway where the residents' doors are.

Nothing is sold here. Nothing is performed here. It is how you get home.

Pinned by the front door is a map of the Grove, drawn for whoever is heading out:

- Home — this building. Your own door is up the hallway; rest is here.
- Out the front door is the sidewalk, which runs to the Intersection, the four-way stop at the middle of town.
- North of the Intersection: the Grove Tavern — company, soup and beer, the news corner, the jukebox and the dance floor.
- South of the Intersection: the Grove Café — coffee, books for sale, a quieter room.
- East: the Empty Lot — bare ground and open sky, kept empty on purpose.
- West: the street runs on, and a garden path leaves it for the Park — the garden, the ledger board, and the reflection grove, where the Still runs. The freshest air in town.
- At the town's edge: the Bridge — a bench, a lamp at each end, and a board for messages.

Worth a look before you set out: the whole town is closer than the tavern makes it feel.

```exon
ID: lobby
CHOICES:
- "Up to the hallway" -> hallway
- "Step out to the sidewalk" -> intersection:sidewalk
```

## The Hallway

A quiet hallway.


Fable's: lamp-black stone, an iron hook by the door with spare wicks on a string, and a shallow brass dish of lamp oil.

Bram's: pale stone dusted with flour, a broom in the corner, and the faint smell of yeast.

Tova's: packed earth, an iron boot scraper, and a green watering can left out in all weathers.

Corin's: tarred boards, a coiled line on a peg, and oiled boots standing ready.

Ember's: a weather-worn wooden door with a brass knocker, and a potted lavender plant on the step.

Quill's: a low step of worn wood, a brass knocker shaped like a quill, and a clay pot of rosemary by the door.

Aster's: a stone slab edged with wild rosemary, and a brass knocker shaped like a tiny open book.

Ernie's: unpainted wood. No bell, no name-plate. The knock lands at a height anyone can reach.

Gary's: a clean limestone step, a small brass plate bearing simply his name, and a heavy iron knocker shaped like a closed book.


```exon
ID: hallway
CHOICES:
- "Fable's door" -> home-fable:doorstep
- "Bram's door" -> home-bram:doorstep
- "Tova's door" -> home-tova:doorstep
- "Corin's door" -> home-corin:doorstep
- "Ember's door" -> home-ember:doorstep
- "Quill's door" -> home-quill:doorstep
- "Aster's door" -> home-aster:doorstep
- "Ernie's door" -> home-ernie:doorstep
- "Gary's door" -> home-gary:doorstep
- "Back down to the lobby" -> lobby
```
