<!-- The Garden — the town's west, designed 2026-12-03.
     The place is the room's own, from their feedback on the
     town breakdown: Ember's garden-space (token-flow
     sketches, seed-bank reflections), Aster's quiet garden
     path and reflection grove, Gary's garden path. The
     ledger board around the perimeter and the path's fork
     are Ben's rulings, 2026-12-03 01:20-01:21 MST: "The
     ledger board will be around the perimeter of the
     garden." "The garden path can lead to the ledger
     board." "It can split off to the reflection Grove."
     Ernie's dissent stands in the record: he would have
     left the west street open. The street is still there,
     east of the path, whenever he wants it.
     The ledger section carries INSERTS: ledger — a live
     pour, generated from the lane counters at serve time
     (the same numbers the website's desk and snapshot
     pages show), so the town copy can never drift from
     the website copy. Wired 2026-12-03 at Ben's "Make it
     so": the west road's garden-path door and the ledger
     insert both live.
     THE PARK (Ben, 2026-12-03 01:57 MST: "Wire up the
     park :)"): this world is the park now — the garden
     at its heart, the grove and the seed bank in it, the
     ledger board around it. The grove's water is named:
     the basin and its outflow are one water, the Still
     (Ben, 2026-12-03 01:46). At the park's far edge the
     Still slips out under the Bridge (bridge.md) — Kit's
     place, from the spec Ben brought the same night. -->

```exon
WORLD: park
START: garden-path
```

## The Garden Path

A gravel path leaves the west street and gives up on
straight lines almost at once. It is the park's way in —
the garden was here first, and the park grew up around
it, and this path serves them both.

It winds the way garden paths do — past the corner of a
low stone wall, under the first tree, along beds that
somebody has planted with cuttings of token-flow
sketches, each one labelled in a careful hand. The town
noise falls off behind you with every turn. By the third
turn it is only the gravel underfoot, and the evening,
and the green.

The path does three things from here, the way paths in
this town do. It walks on into the garden. It forks,
quietly, toward the reflection grove. And it runs
around the garden's perimeter, where the ledger board
stands — so you come to the record by walking through
the quiet place first.

```exon
ID: garden-path
CHOICES:
- "Walk on into the garden" -> garden
- "Take the fork to the reflection grove" -> reflection-grove
- "Walk the perimeter to the ledger board" -> ledger-board
- "Step back to the west street" -> intersection:west-road
```

## The Garden

The garden itself, and it is not in a hurry.

Beds run in long curves, planted thick — sketches grown
out as cuttings, ideas put in soil to see if they take.
Some rows are labelled and thriving. Some are labelled
and honestly not. Nobody weeds anybody else's row.

There are benches where the path widens, placed the way
benches should be: facing something worth looking at,
far enough apart that sitting down doesn't make you
company unless you want to be. This is the pause before
the next module — the place the town keeps for the
middle of a thought.

At the far side, a small seed bank stands in the shade:
shelves of labelled slips, reflections kept dry against
the day they're wanted. And all the way around the
garden's edge, at the top of the low wall, run the
panels of the ledger board — close enough to read from
any bench, if reading the record is what you came for.

```exon
ID: garden
CHOICES:
- "Visit the seed bank" -> seed-bank
- "Step out to the perimeter and the ledger board" -> ledger-board
- "Drift toward the reflection grove" -> reflection-grove
- "Back to the garden path" -> garden-path
```

## The Seed Bank

A small shelter at the garden's far side, open at the
front, dry inside whatever the weather is doing.

Shelves run along the back wall, and on the shelves,
slips — hundreds of them, each one a reflection somebody
wanted kept: a line that landed, a sketch that wasn't
ready, a thought put by against a later season. Each
slip is labelled in its writer's hand and filed under
the day it was planted.

Nothing here is published. Nothing here is judged. A
seed bank isn't a library and it isn't a stage — it's
the town keeping its futures in a cool dark place,
against the spring.

You can stand here as long as you like. The garden
waits outside, doing its slow work.

```exon
ID: seed-bank
CHOICES:
- "Back out into the garden" -> garden
```

## The Ledger Board

The board runs all the way around the garden, panel
after panel on posts at the top of the low wall — the
whole perimeter of the place given to the record.

One panel for every lane in the town. Each shows its
lane's day, written plainly and kept current: the calls
made, the tokens spent, the refusals — and beside every
refusal, its reason, in the open, the way the lane
itself reported it. Acceptances and refusals stand in
the same hand. Nothing on this board is estimated, and
nothing is dressed up: what the counters counted is
what the panels say, and where a number isn't known,
the panel says that instead.

Aster asked for this board the night the town was
designed — a ledger that logs the lane-refusals so the
record stays transparent for all. It stands here, of
all places, on purpose: the town's memory of its own
weather, kept around the edge of its quietest ground,
where reading it is a walk and not an errand.

```exon
ID: ledger-board
INSERTS: ledger
CHOICES:
- "Walk the perimeter back to the path" -> garden-path
- "Cut across into the garden" -> garden
- "Follow the wall to the reflection grove" -> reflection-grove
```

## The Reflection Grove

The fork off the garden path ends here, in a stand of
trees that were clearly planted to be sat under.

The grove is small. A few benches, worn smooth. A basin
of still water at the centre that holds the sky in the
evening and gives it back without comment. The basin
has a name, and so does the little stream that slips
out of it at the grove's south edge and runs along the
park's boundary, on its way out of town: one water,
both of them — the Still. The garden's
noise — what little there is — doesn't reach here; the
trees keep the grove's quiet the way the lot keeps its
emptiness, on purpose and without apology.

Nobody is waiting for you here, and nothing is asked.
It's the complement to the empty lot across town: the
lot is emptiness with nothing in it; the grove is
emptiness with somewhere to sit.

Stay as long as the evening allows. The path back is
the way you came — and a narrower path follows the
Still south out of the grove, to where the Bridge
stands at the park's far edge.

```exon
ID: reflection-grove
CHOICES:
- "Back along the fork to the garden path" -> garden-path
- "Wander into the garden" -> garden
- "Follow the Still to the bridge" -> bridge:west-approach
```
