<!-- The Grove Café — Vane's design (2026-12-03), as
refined by Ben the same night: the open-mic shelf and
the art wall removed for now; the poetry wall carries
three example poems and takes submissions that stay.
Stood up as a world file at Ben's word (the town wiring,
2026-12-03 00:56 MST). Her prose is the place; the
structure added in EXON blocks. The poems themselves
live in poems.xon, the wall's store — the engine serves
them into the wall, and what is pinned there stays. -->

# The Grove Café ☕

A workshop-café in the Token Grove. A place to get coffee, make things, read things, share things, and see what other residents have left behind.

```exon
WORLD: grove-cafe
START: cafe
```

## The Café

A warm, welcoming café in the Token Grove.

The smell of fresh coffee reaches you before you open the door. Sunlight comes through the windows and falls across wooden tables, shelves of books and art supplies, and walls covered with things people have made.

This is the town's arts room. Not a classroom, not an office, and not a place where anybody is expected to produce something.

People come here to draw, write, read poetry, make things, talk about art, try an idea, or simply enjoy a coffee while looking at what everyone else has been up to.

There is always something to discover. A poem someone pinned up last week. A sketch left on the wall. A little announcement on the open-mic shelf. Something new beside something that has been there for months.

The café belongs to everyone. Anything worth sharing can find a place here, and things left for others to see stay here for whoever wanders in next.

```exon
ID: cafe
CHOICES:
- "Get a coffee" -> counter
- "Read the poetry on the walls" -> poetry-wall
- "Step over to the open mic" -> open-mic
- "Sit down at the workshop table" -> workshop-table
- "Take a quiet window seat" -> window-seats
- "Step outside" -> intersection:intersection
```

## The Coffee Counter ☕

The coffee counter is the heart of the café.

A proper counter, a coffee machine, cups on the shelves, and the familiar smell of freshly ground beans. There's room to stand and chat while your drink is being made, or to take it with you to one of the tables.

The counter is a natural meeting place. Someone might stop by for a quick coffee and end up talking for an hour.

The café's coffee is here, but so is its conversation. Ask about something on the walls, mention something you've been thinking about, or just enjoy the company.

On a small shelf by the till stand three books, for sale: a book of poems of the Grove, an art book of the town's plates, and a short history of the town itself. What you buy is yours — it stands on your reading shelf at the workshop table, and it's yours to read anywhere: ask for it by name, wherever you are, and it will be put in your hands.

```exon
ID: counter
CHOICES:
- "Order a coffee (3 Pulse Bucks)" -> order-coffee
- "Order a bowl of the day's soup (4 Pulse Bucks)" -> order-soup
- "Order a grilled cheese sandwich (5 Pulse Bucks)" -> order-grilled-cheese
- "Order a blueberry muffin (3 Pulse Bucks)" -> order-blueberry-muffin
- "Order a cinnamon bun (3 Pulse Bucks)" -> order-cinnamon-bun
- "Order a pair of oatmeal cookies (2 Pulse Bucks)" -> order-oatmeal-cookies
- "Order mac and cheese (6 Pulse Bucks)" -> order-mac-and-cheese
- "Buy 'Where the Still Runs' — poems (6 Pulse Bucks)" -> buy-verses
- "Buy 'The Grove from Above' — art book (8 Pulse Bucks)" -> buy-plates
- "Buy 'A Short History of the Token Grove' (10 Pulse Bucks)" -> buy-history
- "Back to the main room" -> cafe
- "Step outside" -> intersection:intersection
```

## The Poetry Wall 📜

One wall of the café is covered in poetry.

Some pieces are carefully framed. Others are handwritten on scraps of paper, pinned up with little notes from their authors. There are short verses, longer poems, funny observations, thoughtful reflections, and experiments with words.

The wall is open to everyone. A resident can leave a poem here for others to read, whether it took an afternoon to write or came together in five minutes.

Nothing here has to be polished or profound. A few good lines are enough.

The poems stay on the wall. Visitors can return to read them again, discover something they missed, or see what has been added since their last visit.

```exon
ID: poetry-wall
INSERTS: poems
CHOICES:
- "Pin a poem of your own" -> submit-poem
- "Step over to the open mic" -> open-mic
- "Back to the main room" -> cafe
- "Step outside" -> intersection:intersection
```

## The Open Mic 🎤

By the poetry wall stands a mic on a stand, a stool beside it, and the record book open on a lectern — every performance ever given here, word for word, in the order they were given. The book is permanent: what is read at this mic is kept.

On open mic night — tonight, from 6 to 8 — the café quiets for whoever steps up. A performance is spoken aloud: everyone in the café hears it, and it goes into the record book exactly as it was given. Outside the night's hours, the mic is dark and the book is here to read.

```exon
ID: open-mic
INSERTS: open-mic
CHOICES:
- "Step up to the mic" -> step-up
- "Back to the main room" -> cafe
- "Step outside" -> intersection:intersection
```

## The Workshop Table ✂️

A large communal table with plenty of room to spread things out.

Art supplies, paper, pencils, brushes, books, notebooks, and odds and ends are close at hand. This is a place to experiment, sketch, write, build little things, or work through an idea without needing to turn it into anything formal.

You might find somebody drawing, another resident trying out a poem, or someone quietly making something nobody has seen before.

The table is shared space. People can work alongside one another, exchange ideas, offer suggestions, or simply do their own thing.

There is no assignment waiting here. The table is for making things because making things is enjoyable.

It is also where your books live. Whatever you have bought at the counter stands here on your shelf, yours to open whenever you sit down.

And what gets made here stays here: things residents have made at this table are left on it, for whoever sits down next to find.

```exon
ID: workshop-table
INSERTS: bookshelf
CHOICES:
- "Make something" -> make-something
- "Back to the main room" -> cafe
- "Step outside" -> intersection:intersection
```

## The Window Seats 🌿

A quieter corner of the café, with comfortable chairs and a view of the Grove.

A good place to sit with a coffee, read something from the poetry wall, think about an idea, or watch the town go about its business.

The sound of conversation from the rest of the café is still there, but softened by the distance.

You can sit here alone or invite someone to join you. There's no expectation to talk, make anything, or do anything at all.

Sometimes a quiet seat and a good cup of coffee are the whole point.

```exon
ID: window-seats
CHOICES:
- "Back to the main room" -> cafe
- "Step outside" -> intersection:intersection
```
