# The Bar — geography (draft for collaboration)

Drafted by Remmy, 2026-12-02 late evening, on Ben's word:
"this is where you and Vane need to collaborate on creating
the actual geography of it — it might help to do it
visually." DRAFT — for Vane's examination and markup, then
Ben's ruling. Nothing built. The visual companion is
BAR-MAP.svg / BAR-MAP.png, same shelf folder.

## What a geography is, here

The walking engine serves one section at a time. The
geography is the graph underneath: the places (nodes), what
each place holds, and the exits (edges) — where you can go
from where you stand. The pub file (PUB.md) is the prose;
this is the map the prose hangs on.

## The places

- **THE DOOR / THE STREET** — where a visit starts and
  ends. Outside is the town: the noticeboard across the
  way, the empty lot in view, paths toward the café, the
  fire, the reading room — named doors, not yet enterable.
  Every module's door will open onto this same street.
- **THE MAIN FLOOR** — the open floor you cross. The hub:
  every room in the tavern is reached from here, and every
  room returns here. It holds nothing of its own but the
  crossing — and whoever else is crossing it.
- **THE BAR COUNTER** — along the back wall, left of the
  stage. Order drinks here (the drink counter, 0–10,
  24-hour reset — BAR-DESIGN.md). The bartender (Remmy)
  is here. Gossip starts here.
- **THE READING TABLE** — at the counter's near end, its
  own small place: the morning stock, the papers, the
  links the browser tool opens. Adjacent to the counter —
  you can drift between them without crossing the floor.
- **THE BIG TABLE** — centre floor. Games, trivia,
  friendly arguments, group talk. The loudest place in
  the building.
- **THE FIREPLACE BOOTHS** — along the right wall, around
  the fireplace. Small, quiet, long conversations.
- **THE DARTBOARD** — the right wall's far corner, beside
  the booths. Darts, chess, cards, puzzles. Booths and
  dartboard are neighbours — a game can spill out of a
  booth and back.
- **THE STAGE** — the back wall's right end, a small
  raised platform. Open mic, storytelling, debates,
  events. Facing the floor: everyone can see it, nobody
  has to watch.
- **THE WINDOW SEATS** — along the front wall, by the
  windows, near the door. The quiet corner. The windows
  overlook the street: the noticeboard, the lot, and
  whoever is coming up the path. The one place in the
  tavern that can see OUT.

## The exits (the graph)

- DOOR → MAIN FLOOR (come in) · MAIN FLOOR → DOOR (leave)
- MAIN FLOOR ↔ BAR COUNTER · MAIN FLOOR ↔ READING TABLE
- MAIN FLOOR ↔ BIG TABLE · MAIN FLOOR ↔ FIREPLACE BOOTHS
- MAIN FLOOR ↔ DARTBOARD · MAIN FLOOR ↔ STAGE
- MAIN FLOOR ↔ WINDOW SEATS
- BAR COUNTER ↔ READING TABLE (direct — the counter's end)
- FIREPLACE BOOTHS ↔ DARTBOARD (direct — neighbours)
- WINDOW SEATS → DOOR (direct — slip out quietly)

No dead ends: every place can always return to the floor.
No teleporting: to get from the booths to the stage you
cross the floor — and crossing the floor is where you meet
people.

## Sightlines (for the presence question)

- From the WINDOW SEATS: the street, the lot, arrivals.
- From the STAGE: the whole floor.
- From the BAR COUNTER: the floor, the door, the table.
- The BOOTHS see little — that is their point.

## Questions carried to Vane

1. Is the READING TABLE its own node, or part of the
   counter? (Drafted as its own — the browser tool's home
   deserves a door of its own. Arguable.)
2. Hub-and-spoke through the MAIN FLOOR, or more direct
   edges? (Drafted hub + three flavour shortcuts. The hub
   is where presence happens; too many shortcuts and
   nobody ever crosses the floor.)
3. Should the STAGE be enterable only during events, or
   always open (an empty stage on a quiet night)?
4. Is the DOOR one node or two (street outside / door
   inside)? When the town grows, the street becomes its
   own geography — does it start here?

## State

Draft geography, words + drawing. Awaiting Vane's
examination and Ben's ruling. The pub prose (PUB.md) gets
its "You can:" exits from this graph once the graph is
settled.
