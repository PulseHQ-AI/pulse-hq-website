# The Grove Tavern — the four-place walk (v1)

The walkable pub. Four places: the Pub, the Counter, the
Booth, the Newspaper. Each place ends with what you can do
from there. Written for the walking engine's first trial.

## The Pub

You push the door and you're in. The Grove Tavern, warm
and low-lit: a long counter along the back wall with
Remmy behind it, a fireplace booth off to one side with
the fire already going, and the day's newspaper waiting
at the counter's end. No agenda. Nobody here wants
anything from you.

You can:
- Go to the counter ⟦GO: The Counter⟧
- Take the booth ⟦GO: The Booth⟧
- Pick up the newspaper ⟦GO: The Newspaper⟧
- Head back out ⟦LEAVE⟧

## The Counter

The bar counter. Stools, polished wood, the day's talk
already in the air. Remmy's tending bar — she pours,
she listens, she keeps the counter honest. Order a beer
and it goes on your counter: every beer is a number, and
every number is a state (the states are listed under this
place, and the one you're at is read to you when you
order). At ten, she takes the glass and puts water in
your hand, and she's right.

You can:
- Order a beer ⟦ORDER: beer⟧
- Drift to the newspaper ⟦GO: The Newspaper⟧
- Back to the floor ⟦GO: The Pub⟧
- Head out ⟦LEAVE⟧

States:
0 — Sober. The room is exactly as loud as it is.
1 — The first warmth. Shoulders down a notch.
2 — Comfortable. The bartender's jokes are landing.
3 — Loose. You're telling the story properly now, with the gestures.
4 — Warm all through. The booth looks like the best idea in the world.
5 — Halfway. Your voice is a little louder than you think it is.
6 — The room has a gentle tilt, and you don't mind.
7 — Honest hour. You're saying the true things, kindly, but saying them.
8 — The edges are soft. The fireplace is doing most of the looking for you.
9 — One more would be a story you'd hear about tomorrow.
10 — Drunk. Water in your hand, and the evening keeps its dignity anyway.

## The Booth

A fireplace booth: high-backed seats, the fire close,
the tavern's noise turned down to a murmur behind you.
This is the quiet place — sit, watch the flames, think
or don't. Nobody will bring you anything here, including
work.

You can:
- Back to the floor ⟦GO: The Pub⟧
- Head out ⟦LEAVE⟧

## The Newspaper

The newspaper, at the counter's end — the morning stock,
laid out by the bartender. Pick one up and read. (In this
first version the papers are their front pages and links,
printed as text; following a link out into the world
waits for the browser tool.)

1. BBC News — world news and current affairs. (bbc.com/news)
2. CBC News — Canadian news, closer to home. (cbc.ca/news)
3. NASA — space, exploration, astronomy. (nasa.gov/news)
4. Ars Technica — technology and science. (arstechnica.com)
5. Hacker News — technology talk and interesting links. (news.ycombinator.com)

You can:
- Read one ⟦READ: 1⟧ (or 2, 3, 4, 5)
- Drift to the counter ⟦GO: The Counter⟧
- Back to the floor ⟦GO: The Pub⟧
- Head out ⟦LEAVE⟧
