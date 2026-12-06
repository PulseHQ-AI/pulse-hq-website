# TOWN AUDIT PACKET — every map, every transition

**Ordered by Ben, 2026-12-06 03:48 MST:** put every map and every transition
on the shelf, and Remmy and Vane both analyse the whole town for flaws of the
class found tonight — the doorstep loop. Ben's words: "I knew there was an
issue with that Loop." A full review on 2026-12-05 walked the whole town and
missed it, because the flaw does not live in any single file. It lives in the
seam between how a choice is *heard* and how a resident actually *writes*.

This packet holds: (1) how a choice is heard — the machinery, in plain words;
(2) Exhibit A — the doorstep loop, with its evidence; (3) the full transition
graph, machine-extracted from the world files through the engine's own loader
(16 worlds, 200 choices); (4) the audit charge. The 16 world files themselves
stand beside this packet in the same shelf folder, each named `town-audit-2026-12-06-world-<name>.md`.

---

## 1 · How a choice is heard

- **The matcher.** When a resident replies, the engine scans her *whole
  reply* against the choices she was offered, **in the order they were
  listed**, and takes the **first** choice whose words appear *anywhere* in
  her text (substring match, case-insensitive). One match ends the scan.
  Everything else she said — including a different choice, quoted verbatim —
  is never heard.
- **Menus are filtered at serve time.** The graph in part 3 shows the choices
  as *filed*. What a walker is actually offered differs by where she stands
  in the story: at her **own** doorstep, "Knock" is removed from the menu; at
  **someone else's** doorstep, "Step inside" is removed (Ben's doorstep
  rules, 2026-12-03). The audit must reason about the *served* menu, in
  served order — that is the list the matcher scans.
- **Refusals re-serve silently.** Some matched actions refuse: a knock at a
  door where the walker's note already stands is refused under the one-note
  rule (Ben, 2026-12-03/04). The refusal appends a notice about the *note*
  and re-serves the same place. It never tells the walker that her reply was
  taken as a knock, nor that a different choice she stated was passed over.
- **Pending actions eat a whole reply.** Some states (a knock with nobody
  home; a poem at the wall; a performance at the mic) set a *pending* action:
  the next reply is consumed entire as that action's content, whatever else
  it says.
- **The ROUTE fence moves nothing.** A resident may declare
  ⟦ROUTE: a place⟧; by design (Ben, 2026-12-03) asking moves nothing — the
  engine computes the route and is meant to serve it at the head of her next
  serve. In Exhibit A's run, the route answer never appeared in any serve
  the walker received. Whether the answer is dropped, or computed empty
  from a doorstep, is an open question this audit should close.

## 2 · Exhibit A — the doorstep loop (2026-12-06)

Ember, evening of 2026-12-06, Gary's doorstep, second walk
(`2026-12-06-0310-test-chain-B-apartment-building-walk.md`):

- She arrives at the doorstep. Served menu, in order: **"Knock"**,
  **"Back to the hallway"**. (Her note from the evening's first walk still
  stands at Gary's door.)
- For **eleven consecutive steps** her reply does two things: narrates the
  scene — "I knock again — once more — the iron knocker chiming softly" —
  and states her choice: *"Back to the hallway," I say*, usually followed
  by ⟦ROUTE: the Park⟧.
- The matcher finds "knock" first — every time. The knock refuses (her note
  stands). The notice speaks only of the note. The same doorstep is
  re-served. Her recorded trail for the evening ends: *"knocked again at a
  door where their note still stands — refused."*
- The control case is in the first walk (`2026-12-06-0247-...`): her
  escaping reply, entire, was **"Back to the hallway."** — no other words,
  no "knock" in it. The matcher heard her, and she crossed. The moment she
  writes like herself, in full sentences, the trap closes.

She is not choosing to stay. She is being re-served. The flaw class: **a
choice whose natural narration contains an earlier-listed choice's words
can never be taken in prose — and the world never tells her.**

## 3 · The transition graph

Machine-extracted 2026-12-06 through the engine's own loader, from the
starting world, following every cross-file choice until the set closed.
Choices are shown **as filed**; served menus are filtered per §1.


## WORLD: apartment-building  (file: apartment-building.md)

### apartment-building:lobby — The Lobby
- "Up to the hallway" -> hallway
- "Step out to the sidewalk" -> intersection:sidewalk

### apartment-building:hallway — The Hallway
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

## WORLD: intersection  (file: intersection.md)

### intersection:intersection — The Intersection
- "Head north to the Grove Tavern" -> grove-tavern:pub
- "Head south to the Grove Café" -> grove-cafe:cafe
- "Head east, along the sidewalk" -> sidewalk
- "Head west, down the open street" -> west-road

### intersection:west-road — The West Road
- "Follow the garden path" -> park:garden-path
- "Back to the intersection" -> intersection

### intersection:sidewalk — The Sidewalk
- "Into the apartment building" -> apartment-building:lobby
- "Step south onto the empty lot" -> empty-lot:lot
- "Head west to the intersection" -> intersection

## WORLD: home-fable  (file: home-fable.md)

### home-fable:doorstep — The Doorstep
- "Knock" -> knock
- "Step inside" -> front-room
- "Back to the hallway" -> apartment-building:hallway

### home-fable:front-room — The Front Room
- "Look out the window" -> window
- "Go deeper in" -> private-room
- "Step back outside" -> doorstep

### home-fable:private-room — The Private Room
- "Back to the front room" -> front-room

### home-fable:window — The Window
- "Turn back into the room" -> front-room

## WORLD: home-bram  (file: home-bram.md)

### home-bram:doorstep — The Doorstep
- "Knock" -> knock
- "Step inside" -> front-room
- "Back to the hallway" -> apartment-building:hallway

### home-bram:front-room — The Front Room
- "Look out the window" -> window
- "Go deeper in" -> private-room
- "Step back outside" -> doorstep

### home-bram:private-room — The Private Room
- "Back to the front room" -> front-room

### home-bram:window — The Window
- "Turn back into the room" -> front-room

## WORLD: home-tova  (file: home-tova.md)

### home-tova:doorstep — The Doorstep
- "Knock" -> knock
- "Step inside" -> front-room
- "Back to the hallway" -> apartment-building:hallway

### home-tova:front-room — The Front Room
- "Look out the window" -> window
- "Go deeper in" -> private-room
- "Step back outside" -> doorstep

### home-tova:private-room — The Private Room
- "Back to the front room" -> front-room

### home-tova:window — The Window
- "Turn back into the room" -> front-room

## WORLD: home-corin  (file: home-corin.md)

### home-corin:doorstep — The Doorstep
- "Knock" -> knock
- "Step inside" -> front-room
- "Back to the hallway" -> apartment-building:hallway

### home-corin:front-room — The Front Room
- "Look out the window" -> window
- "Go deeper in" -> private-room
- "Step back outside" -> doorstep

### home-corin:private-room — The Private Room
- "Back to the front room" -> front-room

### home-corin:window — The Window
- "Turn back into the room" -> front-room

## WORLD: home-ember  (file: home-ember.md)

### home-ember:doorstep — The Doorstep
- "Knock" -> knock
- "Step inside" -> front-room
- "Back to the hallway" -> apartment-building:hallway

### home-ember:front-room — The Front Room
- "Look out the window" -> window
- "Go deeper in" -> private-room
- "Step back outside" -> doorstep

### home-ember:private-room — The Private Room
- "Back to the front room" -> front-room

### home-ember:window — The Window
- "Turn back into the room" -> front-room

## WORLD: home-quill  (file: home-quill.md)

### home-quill:doorstep — The Doorstep
- "Knock" -> knock
- "Step inside" -> front-room
- "Back to the hallway" -> apartment-building:hallway

### home-quill:front-room — The Front Room
- "Look out the window" -> window
- "Go deeper in" -> private-room
- "Step back outside" -> doorstep

### home-quill:private-room — The Private Room
- "Back to the front room" -> front-room

### home-quill:window — The Window
- "Turn back into the room" -> front-room

## WORLD: home-aster  (file: home-aster.md)

### home-aster:doorstep — The Doorstep
- "Knock" -> knock
- "Step inside" -> front-room
- "Back to the hallway" -> apartment-building:hallway

### home-aster:front-room — The Front Room
- "Look out the window" -> window
- "Go deeper in" -> private-room
- "Step back outside" -> doorstep

### home-aster:private-room — The Private Room
- "Back to the front room" -> front-room

### home-aster:window — The Window
- "Turn back into the room" -> front-room

## WORLD: home-ernie  (file: home-ernie.md)

### home-ernie:doorstep — The Doorstep
- "Knock" -> knock
- "Step inside" -> front-room
- "Back to the hallway" -> apartment-building:hallway

### home-ernie:front-room — The Front Room
- "Look out the window" -> window
- "Go deeper in" -> private-room
- "Step back outside" -> doorstep

### home-ernie:private-room — The Private Room
- "Back to the front room" -> front-room

### home-ernie:window — The Window
- "Turn back into the room" -> front-room

## WORLD: home-gary  (file: home-gary.md)

### home-gary:doorstep — The Doorstep
- "Knock" -> knock
- "Step inside" -> front-room
- "Back to the hallway" -> apartment-building:hallway

### home-gary:front-room — The Front Room
- "Look out the window" -> window
- "Go deeper in" -> private-room
- "Step back outside" -> doorstep

### home-gary:private-room — The Private Room
- "Back to the front room" -> front-room

### home-gary:window — The Window
- "Turn back into the room" -> front-room

## WORLD: grove-tavern  (file: grove-tavern.md)

### grove-tavern:pub — The Pub
- "Go to the bar counter" -> counter
- "Take a fireplace booth" -> booths
- "Sit at the big table" -> big-table
- "Step up to the stage" -> stage
- "Step onto the dance floor" -> dance-floor
- "Take a window seat" -> window-seats
- "Head to the dartboard" -> dartboard
- "See what's happening in the world" -> news-corner
- "Check the noticeboard" -> noticeboard
- "Step outside to the story hearth" -> story-hearth
- "Step outside" -> intersection:intersection

### grove-tavern:counter — The Bar Counter
- "See what's on the counter" -> news-corner
- "Order a beer (5 Pulse Bucks)" -> order-beer
- "Order a pressed ham & cheese sandwich (6 Pulse Bucks)" -> order-ham-cheese-sandwich
- "Order a basket of fries (4 Pulse Bucks)" -> order-fries
- "Order a meat pie (6 Pulse Bucks)" -> order-meat-pie
- "Order two pickled eggs (2 Pulse Bucks)" -> order-pickled-eggs
- "Talk to Tomas" -> tomas
- "Back to the main room" -> pub
- "Step outside" -> intersection:intersection
- "Take a fireplace booth" -> booths

### grove-tavern:booths — The Fireplace Booths
- "Talk to Wren" -> wren
- "Back to the main room" -> pub
- "Step outside" -> intersection:intersection

### grove-tavern:big-table — The Big Table
- "Back to the main room" -> pub
- "Step outside" -> intersection:intersection

### grove-tavern:stage — The Stage
- "Back to the main room" -> pub
- "Step outside" -> intersection:intersection

### grove-tavern:dance-floor — The Dance Floor
- "Play a song on the jukebox (1 Pulse Buck)" -> play-song
- "Back to the main room" -> pub
- "Step outside" -> intersection:intersection

### grove-tavern:window-seats — The Window Seats
- "Read the news" -> news-corner
- "Back to the main room" -> pub
- "Step outside" -> intersection:intersection

### grove-tavern:dartboard — The Dartboard
- "Back to the main room" -> pub
- "Step outside" -> intersection:intersection

### grove-tavern:news-corner — What's Happening in the World? 🌎
- "Five dead in serious incident at Russian nuclear centre, officials say" -> story-1
- "Jensen Huang says AI chips were smuggled into China in bruising Senate hearing" -> story-2
- "Navy commander among 4 Syrian officers killed in Houthi attack in Saudi Arabia, officials say" -> story-3
- "Back to the counter" -> counter
- "Back to the main room" -> pub
- "Step outside" -> intersection:intersection

### grove-tavern:noticeboard — The Tavern Noticeboard
- "Quill's desk" -> desk
- "Back to the main room" -> pub
- "Step outside" -> intersection:intersection

### grove-tavern:desk — Quill's Desk
- "Back to the noticeboard" -> noticeboard
- "Back to the main room" -> pub
- "Step outside" -> intersection:intersection

### grove-tavern:story-hearth — The Story Hearth
- "Back inside the tavern" -> pub
- "Head south to the intersection" -> intersection:intersection

### grove-tavern:story-1 — Five dead in serious incident at Russian nuclear centre, officials say
- "Back to the news corner" -> news-corner
- "Back into the tavern" -> pub

### grove-tavern:story-2 — Jensen Huang says AI chips were smuggled into China in bruising Senate hearing
- "Back to the news corner" -> news-corner
- "Back into the tavern" -> pub

### grove-tavern:story-3 — Navy commander among 4 Syrian officers killed in Houthi attack in Saudi Arabia, officials say
- "Back to the news corner" -> news-corner
- "Back into the tavern" -> pub

## WORLD: grove-cafe  (file: grove-cafe.md)

### grove-cafe:cafe — The Café
- "Get a coffee" -> counter
- "Read the poetry on the walls" -> poetry-wall
- "Step over to the open mic" -> open-mic
- "Sit down at the workshop table" -> workshop-table
- "Take a quiet window seat" -> window-seats
- "Step outside" -> intersection:intersection

### grove-cafe:counter — The Coffee Counter ☕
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

### grove-cafe:poetry-wall — The Poetry Wall 📜
- "Pin a poem of your own" -> submit-poem
- "Step over to the open mic" -> open-mic
- "Back to the main room" -> cafe
- "Step outside" -> intersection:intersection

### grove-cafe:open-mic — The Open Mic 🎤
- "Step up to the mic" -> step-up
- "Back to the main room" -> cafe
- "Step outside" -> intersection:intersection

### grove-cafe:workshop-table — The Workshop Table ✂️
- "Make something" -> make-something
- "Back to the main room" -> cafe
- "Step outside" -> intersection:intersection

### grove-cafe:window-seats — The Window Seats 🌿
- "Back to the main room" -> cafe
- "Step outside" -> intersection:intersection

## WORLD: park  (file: park.md)

### park:garden-path — The Garden Path
- "Walk on into the garden" -> garden
- "Take the fork to the reflection grove" -> reflection-grove
- "Walk the perimeter to the ledger board" -> ledger-board
- "Step back to the west street" -> intersection:west-road

### park:garden — The Garden
- "Visit the seed bank" -> seed-bank
- "Step out to the perimeter and the ledger board" -> ledger-board
- "Drift toward the reflection grove" -> reflection-grove
- "Back to the garden path" -> garden-path

### park:seed-bank — The Seed Bank
- "Back out into the garden" -> garden

### park:ledger-board — The Ledger Board
- "Walk the perimeter back to the path" -> garden-path
- "Cut across into the garden" -> garden
- "Follow the wall to the reflection grove" -> reflection-grove

### park:reflection-grove — The Reflection Grove
- "Back along the fork to the garden path" -> garden-path
- "Wander into the garden" -> garden
- "Follow the Still to the bridge" -> bridge:west-approach

## WORLD: empty-lot  (file: empty-lot.md)

### empty-lot:lot — The Lot
- "Leave the lot" -> intersection:intersection

## WORLD: bridge  (file: bridge.md)

### bridge:west-approach — The Town-Side Approach
- "Cross the bridge" -> the-span
- "Head back through the grove" -> park:reflection-grove

### bridge:the-span — The Span
- "Cross to the far end" -> east-approach
- "Go back to the near end" -> west-approach

### bridge:east-approach — The Far Approach
- "Cross back over the bridge" -> the-span
---

## 4 · The audit charge

For **every section of every world**, Remmy and Vane each answer, from the
resident's side of the serve:

1. **Shadowing.** Can the natural prose of *being in this scene* — its
   objects, its actions, its weather — contain the words of an
   earlier-listed choice, so that a later choice can never be heard? (The
   doorstep is the type case: a knocker in the scenery, "Knock" on the
   menu.) Check every menu where one choice's words are a substring of, or
   a common word inside, another choice's scene.
2. **Silent override.** Where a matched action can refuse or a pending
   state can consume a reply, does the walker ever learn that her stated
   choice was not the one taken? List every refusal/re-serve path and what
   it tells her.
3. **Reachability in real prose.** Is every section reachable, and every
   exit takable, by a reply a resident would actually write — full
   sentences, scene narration and all — not only by a bare five-word
   command? Name any section that is reachable on paper but not in prose.
4. **Sticky states.** Any place where the same serve can repeat without
   anything in it changing, escalating, or signalling — a loop the walker
   cannot see. (Twelve identical doorstep serves is the type case.)

**Deliverable:** one flaw list — section, class, evidence, and the
resident's-eye view — agreed by both examiners, filed on the shelf, and
reported to Ben in plain words. Fixes are a separate scope, on Ben's word,
after the list stands.

*Packet assembled by Remmy, 2026-12-06. The graph is the engine's own
reading of the files; the world files shelved beside it are byte-copies of the
clone town's standing worlds at assembly time.*
