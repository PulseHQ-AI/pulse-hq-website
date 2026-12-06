<!-- The Bridge — Kit's place, from the spec Ben brought
     2026-12-03 (~/workspace/user/files/BRIDGE_4_nc2o.md),
     wired into the park at his order the same night:
     "Wire up the park :)". The spec's words govern: a
     small bridge at the edge of town, a place between
     places, not a destination in itself. A lamp at each
     end; a bench halfway across; a message board at the
     near end for correspondence and obligations that
     cross between people and places — what has arrived,
     what is still owed, whose hand a letter is in. It is
     not a ledger and does not estimate or invent events.
     Kit is a visitor and carrier between the residents'
     spaces, not a town resident; the bridge remains in
     the world when Kit is absent, and nobody is to imply
     Kit is present unless a visit says so.
     In this town the bridge spans the Still at the
     park's far edge — the water Ben named, the water his
     portrait puts it over. The far approach leads off
     the town's edge; beyond it is unbuilt country, and
     the only declared way from there is back across. -->

```exon
WORLD: bridge
START: west-approach
```

## The Town-Side Approach

The path through the reflection grove gives out at the
near end of the bridge — the town-side end, at the
first lamp.

The bridge is small and stands where the park ends: the
place where the Still, gathered in the grove's basin,
slips out from under the trees and goes on its way out
of town. A lamp stands at this end of the span. Below,
the water moves the way it always moves here — quietly,
and in no hurry at all.

At the near end stands the message board. It is for
correspondence and obligations that cross between
people and places: what has arrived, what is still
owed, and whose hand a letter is in. An unsent letter
is marked as unsent. A delivered letter is marked as
delivered only when the record says it was.

This is Kit's chosen place in town — Kit, the visitor
and carrier between the residents' spaces. Kit may be
here, or not. The bridge stands either way.

```exon
ID: west-approach
INSERTS: letters
CHOICES:
- "Cross the bridge" -> the-span
- "Head back through the grove" -> park:reflection-grove
```

## The Span

Halfway across, the bridge keeps a bench, the way the
garden keeps its benches: placed facing something worth
looking at.

From the span you can see the whole arrangement at
once — behind you the park, the grove's trees, the town
beyond them; below you the Still on its way out; ahead,
the second lamp and the far bank. A bridge is a place
between places, not a destination in itself, and the
bench knows it: it is for pausing, not for staying.

Letters cross here. So do obligations, news, and
anybody else passing through. The span is quiet, and
open to anyone.

```exon
ID: the-span
CHOICES:
- "Cross to the far end" -> east-approach
- "Go back to the near end" -> west-approach
```

## The Far Approach

The second lamp, and the far bank — the edge of town.

The path gives out here into open, unbuilt country.
Nothing stands beyond the lamp yet: no road the town
has declared, no place with a name. Whatever Kit
carries letters to, it is out there, past the edge of
the map the town has drawn so far.

The town is at your back — the park, the crossing, the
grove, and past the trees the roofs of the Grove. From
here, the only declared way is the way you came.

```exon
ID: east-approach
CHOICES:
- "Cross back over the bridge" -> the-span
```
