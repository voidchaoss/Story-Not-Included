# Stage 4: Motion design

Distilled from nine premium documentary-style reels, tracked frame by frame, and a test film the user approved.

## Contents
1. The three rules
2. The formula
3. Easing and timing
4. Camera
5. Depth
6. Transitions
7. Type
8. Colour, light, finish
9. Planning a film
10. Scene checklist

## 1. The three rules

These come from the user and hold for every film:

1. **Every motion eases in and eases out.** Cutouts, type, counters, light, blur, sound levels. No linear moves, no pops.
2. **The virtual camera follows motion design principles, with proper ease-in and ease-out on every move.** It has a reason to move, travels, lands softly and never freezes.
3. **Scenes join with smooth transitions.** One eased move spans both scenes, and the switch happens at its fastest point, in the same direction.

Rules 1 and 3 seem to clash, because the outgoing shot ends fast and the next one starts fast. They do not: the two halves together are one complete eased move.

## 2. The formula

Build each scene as a deep stack of flat cutouts. Start on an almost empty frame and let the camera *reveal* the subject instead of fading it in. Give each spoken phrase one idea, one large eased move and one accented word. Never let the frame stop. Leave the scene by carrying its motion into the next. Finish every layer with the same grain, colour and blur. End by returning to the opening picture with a new meaning.

## 3. Easing and timing

| Move | Length | Curve |
|---|---|---|
| Large move within a scene | 0.9 to 1.5 s | `HERO` (.45, 0, .25, 1): eases in, long landing |
| Leaving into a cut, arriving from it | 0.6 s and 0.8 s | the two halves of one `HERO` move, via `Through` |
| Small objects | 0.4 to 0.7 s | `SNAP` |
| Long travel, drift | 2 s and more | `GLIDE` |

- A large move every 0.8 to 3.7 seconds. More often in hooks, less in emotional lines.
- Between large moves, drift 20 to 45 px a second at full size. Continue the direction of the last move.
- Elements arrive one after another, 0.1 to 0.3 s apart. One hero move at a time, and everything else supports it.
- Weight comes from a long settle, not a bounce. Elastic bounce only where the object would really swing.
- Moves act out the verb: a drawing is crumpled on "ignored", a can drains on "lost", a gate opens on "release".
- Cutouts turn around a believable joint: an arm at the shoulder, paper at its pin.
- Cue objects to the word, using the times in `words.json`. The object should land on the word, so it starts 0.3 to 0.6 s earlier.

## 4. Camera

| Move | Use it for |
|---|---|
| Pull back | Revealing context: from a detail to the person, from one item to thousands |
| Push in | Emphasis, or entering the next scene through an eye, a doorway, a picture |
| Truck sideways | Travelling through layers. Shows depth best |
| Crane up or down | From a face to the evidence on the table |
| Roll | A world being upset, or a rolling transition |
| Rack focus | Handing attention from one depth to another |

Go to the thing being said. Combine axes: travel with a little scale or roll. Let camera and subject overlap, so the camera is still settling when the object starts. For distances use `zoom(a, b, u)` and not `mix`, because a dive with even steps rushes at the end.

## 5. Depth

| Layer, back to front | z (camera at 18) | Focus |
|---|---|---|
| Sky, wall, paper | -14 to -9 | Slightly soft |
| Buildings, crowd, furniture | -8 to -4 | Soft to medium |
| Large type | -4 to -2 | Sharp, partly hidden by the subject |
| Subject | 0 | Sharp |
| Hands, props, small type | 1 to 3 | Sharp |
| Foreground: heads, leaves, bars, thread | 5 to 8 | Heavy blur |

- Overlap sells depth: type goes behind heads, props cross in front of type, foreground cuts into the frame edge.
- Every cutout casts one soft shadow on the layer behind.
- Most scenes want one large blurred object near the lens. It also provides the next wipe.
- Backgrounds are fixed in the world, not to the camera. A background that follows the camera kills the depth.

## 6. Transitions

| Transition | How |
|---|---|
| Matched move | Same direction and speed on both sides, cut at peak blur |
| Object wipe | Something crosses the lens and the scene changes behind it |
| Portal | A frame, eye, window or hole grows until it is the next scene |
| Iris or slit | A shape opens, with a brief glow that settles |
| Matched roll | One scene rolls out, the next rolls in with the same turn |
| Match composition | Same pose and framing, different meaning |
| Background swap | The subject stays while the world changes |
| Continuous journey | No cut. The camera travels on within one large set |

Use at least four kinds in a film of a minute or more, chosen by the story: a needle's eye for "woven", a key press for "deleted". No plain hard cuts, no crossfades as a default, no template wipes.

## 7. Type

**Which fonts, colours and sizes: fixed.** [`typography.md`](typography.md) holds the user's reference and applies to every film. Read it before the first line of type. This part is only about how type moves and where it stands.

- Key words only, one to four at a time, landing on the spoken word. Not running subtitles, unless the user asks. The caption file covers those.
- The accent red on the key word only. Strong size contrast within a group.
- On screen for as long as it takes to read twice, and readable on a phone at arm's length.
- Type belongs to the scene: behind a head, on a torn label, along a thread.
- Check the first and last letters at every camera position. For 9:16 keep key content out of the top 10% and bottom 20%, where the app draws its own buttons.
- A number on screen matches the spoken number and the ledger.
- Beside the entrances of the reference, a counter may roll and a highlighter may cross a word. The letters stay the same.

## 8. Colour, light, finish

A limited palette with **one** accent, the red of the typography. Colour carries the turn of the story: warm to cold, colour to grey. Light moves too: a lamp switches on, window shadows drift. One finish over everything: grain, slight vignette, softened edges.

**What stays and what changes.** The type and its red are the channel's signature and never change. Everything else comes from the topic: the photographs, the places, the paper, wall or street behind them, the grading, the recurring object, the transitions and the sound. Read the "Look" line of earlier `PROJECT.md` files in the repo and choose other places, objects and transitions. Channels whose videos look made from one template can lose monetisation ([YouTube](https://support.google.com/youtube/answer/1311392)), and with real pictures of a new subject this takes care of itself. Write the grading and background colours with hex values into `PROJECT.md`, because the thumbnail needs them later.

## 9. Planning a film

Write `storyboard.md` after the voiceover arrives, because its timing decides everything. One row per scene: time from and to, the line, the one idea, cast and layers, camera move, transition out, sound idea.

- 4 to 8 seconds per scene in a short film, longer sets with several camera stops in a long one.
- Find the film's **thread**: one object or line that runs through all scenes and returns at the end.
- **9:16:** stack vertically, one subject, large type above or below it. **16:9:** compose sideways, use the travel, place type beside the subject.
- The first frame must already look like a poster: a clear subject and movement under way. It is what people see before they decide to watch.
- Films over 3 minutes: divide into chapters, give each its own set and palette shift, reuse the cast, and put each chapter in its own file.

## 10. Scene checklist

- [ ] One idea, and the picture shows it even with the sound off
- [ ] Every move eased, nothing pops in or freezes
- [ ] Camera has a reason and lands softly
- [ ] At least three depths, with overlap and a foreground
- [ ] Cut on a breath, one move across it, same direction
- [ ] Type exactly as in the reference, readable, inside the frame, spelled right, matching the ledger
- [ ] Real photographs carry the scene. Anything made has its reason on record
- [ ] No holes behind cutouts, no visible edges, no halos
- [ ] Looks like the same film as the scene before
