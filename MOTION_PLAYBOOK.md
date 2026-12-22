# Motion playbook

Distilled from nine vertical reference reels (720×1280, 15 to 71 seconds).

**Measured** means tracked from the video frames or audio. **Observed** means read by eye from frame sheets. **Ours** means a starting value recommended for our videos, not something found in the references.

---

## 1. The three rules, and how we apply them

| Rule | How we apply it |
|---|---|
| 1. Every motion eases in and out | One curve family for everything (section 3). Nothing starts or stops at full speed on screen. |
| 2. The virtual camera eases in and out on every move | One camera moves through a layered scene. It eases up, travels, eases down, then keeps drifting slowly. |
| 3. Smooth transitions between scenes | One eased move spans both scenes, and we switch at its fastest point, in the same direction, behind blur or an object. |

Rules 1 and 3 seem to conflict at a cut, because the outgoing shot ends fast and the incoming shot starts fast. They don't: the two halves together are one complete ease-in-out move.

---

## 2. The formula in one paragraph

Build each scene as a deep stack of flat cutouts. Start on an almost empty frame, then let the camera or a hand *reveal* the subject instead of fading it in. Give each spoken phrase one idea, one large eased move and one accented word. Never let the frame stop completely. Leave the scene by carrying its motion into the next one. Finish every layer with the same grain, colour and blur so the collage looks like one photographed world. End by returning to the opening image with a new meaning.

---

## 3. Motion

### Easing (measured on 221 large moves)

These include camera moves and large subject moves. One reference is a looping clip, so its moves are counted three times.

| Move | Typical length | Where speed peaks | Median curve | Ours |
|---|---|---|---|---|
| Within a scene | 1.1s (middle half: 0.7 to 1.5s) | 46% through | `.46, 0, .37, .91` | `cubic-bezier(.45, 0, .25, 1)`, 0.9 to 1.5s |
| Leaving into a cut | 0.6s | 89% through | `.33, .04, .72, .24` | First half of the curve above |
| Arriving from a cut | 0.8s | 11% through | `.19, .20, .16, .83` | Second half of the curve above |

- **The landing is usually the longer half.** 45% of moves within a scene slow down for longer than they speed up, 28% are symmetric, and 27% do the opposite.
- **Elastic bounce is rare.** Weight comes from a long settle. The clearest exception is a painting that swings in and decays like a pendulum over about 2 seconds.
- **Large moves come often.** The references average one every 0.8 to 3.7 seconds.

### Nothing freezes

Between large moves the picture still drifts at a median of 0.4 to 1.1 px per frame (measured, 30fps at 720 wide). It was truly still for 0 to 13% of that time, depending on the video.

**Ours:** 20 to 45 px per second at 1080 wide, continuing in the direction of the last move.

### Objects

- Elements arrive in sequence, 0.1 to 0.3s apart, not all at once (observed).
- Moves act out the verb: a drawing is crumpled and binned on "ignored", a can drains on "lost", a gate opens on "release" (observed).
- One hero move at a time. Everything else supports it at lower speed or blur.
- Cutouts pivot from a believable joint or edge: an arm at the shoulder, paper at its pinned corner.

### Frame cadence

Most references hold frames to look handmade, at about 12 to 19 new images per second (measured). Two run at close to 30.

**Ours:** full frame rate by default, since smoothness is a requirement. Use the stepped look only as a deliberate style, and still calculate the easing on the smooth curve.

---

## 4. Virtual camera

| Move | Use it for |
|---|---|
| Pull back | Revealing context: from a detail to the person, or from one item to a whole grid |
| Push in | Emphasis, or entering the next scene through an eye, a doorway or a picture |
| Truck sideways | Travelling through layers. This is where 2.5D depth shows best. |
| Crane up or down | Moving from a character's face to the evidence on the table |
| Pan between focal points | Several ideas in one large composite, without a cut |
| Roll, up to 90° | A world being upset, or a rolling transition |
| Rack focus | Handing attention from background to foreground |

1. Move with a reason. The camera goes to the thing being said.
2. Combine axes. Large moves often mix travel with a little scale or roll.
3. Let the subject and camera overlap. The camera is still settling when the object begins.
4. Blur follows speed: strongest at the peak, gone by the landing.

---

## 5. 2.5D depth from cutouts

| Layer, back to front | Parallax speed (ours) | Focus |
|---|---|---|
| Sky, wall or paper texture | 0.4× | Slightly soft |
| Buildings, crowd, furniture | 0.7× | Soft to medium |
| Large type | 0.85× | Sharp, partly hidden by the subject |
| Subject | 1.0× | Sharp |
| Hands, props | 1.2× | Sharp |
| Blurred foreground: heads, leaves, bars, bills | 1.8× | Heavy blur |
| Grain, scratches, vignette | Fixed to the lens | None |

- In large moves, the fastest parts of the frame travelled about 4 times as far as the slowest (measured median). That includes subject action and zoom, so treat it as an upper guide to parallax.
- **Overlap sells depth.** Type goes behind heads, props cross in front of type, and foreground shapes cut into the frame edge.
- Every cutout casts a soft shadow on the layer behind it.
- Put one large blurred object close to the lens in most scenes. It also provides the next wipe.

### What a cutout needs

- Subject, background and foreground as separate transparent layers.
- A background that is complete behind the subject, or parallax will expose a hole.
- Enough resolution for the closest zoom. A 2× push needs twice the size on screen.
- Moving parts separated: head, arm, hand, or anything that opens or falls.
- Light from the same side across a scene.

---

## 6. Transitions

Across 86 cuts (measured):

- 74% had clear motion on at least one side.
- Only 13% were nearly still on both sides.
- Where both sides were moving (about 28 cuts), 86% continued in a similar direction and 4% reversed.

| Transition | How it works |
|---|---|
| **Matched move** | Same direction and speed on both sides, cut at peak blur |
| **Object wipe** | A newspaper, head, bill or falling paper covers the lens. The scene changes behind it. |
| **Portal** | A frame, window, eye or picture grows until it becomes the next scene |
| **Iris or slit** | A circle or curved slit opens, with a brief glow that settles |
| **Matched roll** | One scene rolls out and the next rolls in with the same rotation |
| **Match composition** | Same pose and framing, opposite meaning |
| **Background swap** | The subject stays fixed while the world behind it changes |
| **Continuous journey** | No cut. The camera travels to the next set within one large composite. |

Some references use plain hard cuts, mostly in the fastest or most documentary passages. **Ours:** avoid them, and always carry motion through the change.

---

## 7. Type

Three voices, used consistently within a video. Font names are visual look-alikes, not confirmed identifications.

| Role | Look | Close matches |
|---|---|---|
| **Hero** | Ultra-condensed heavy sans, fat high-contrast serif, or chunky wide black. Sometimes extruded in 3D. | Anton, Abril Fatface, Dela Gothic One |
| **Emotion** | Tight serif italic, usually one word or a short phrase | Playfair Display Italic, Instrument Serif Italic |
| **Information** | Neutral tight sans for captions and labels, or mono for a case-file feel | Inter Tight, Helvetica-like, a typewriter mono |

- One accent colour, on the key word only. Usually red, sometimes yellow or orange.
- One to four words at a time, arriving on the spoken word.
- Strong size contrast in one lockup: a small quiet line against a huge key word.
- Tight tracking and leading, so the words form one shape.
- Type belongs to the scene: behind a head, taped to a wall, on torn paper, along a surface.
- **Entrances:** blur to sharp, dim to bright, letters rising into a baseline, weight growing from thin to black, a counter rolling, a highlighter wiping across on the word.

---

## 8. Colour, light and finish

- A limited palette with **one** accent. Several references desaturate everything except the important object.
- Colour carries the turn: warm to cold, colour to black and white, or a red flash at danger.
- Light is animated too: a spotlight switches on, window shadows drift, a lamp warms the wall.
- One finish over everything: halftone or grain, light scratches, a vignette, softened lens edges. This is what makes cutouts from different sources look related.

---

## 9. Script

Measured: 71 to 202 words, spoken at 134 to 185 words per minute. The one reference with no voiceover is excluded.

| Beat | Share (ours) | Job |
|---|---|---|
| Hook | First 5s at most | A contradiction or a "what if" |
| Anchor | 10% | A date, a person, a place |
| Object or mechanism | 25% | One concrete thing we can show and move |
| Turn | 20% | What went wrong or surprised everyone |
| Proof | 15% | A number, a document, a consequence |
| Meaning | 15% | What it says about people |
| Callback | 5 to 10% | The opening image again, now understood differently |
| Call to action | Last 2 to 3s | Built from the same visual world |

**Hook patterns**

- *Everyone knows X. Almost no one knows Y.*
- *What if [abstract feeling] could become [physical thing]?*
- *Most [things] come from A. This one came from B.*
- *Did you know [famous person] got there because of [tiny object]?*

**Line rules**

- Short, declarative sentences with one picturable idea in each.
- Prefer nouns you can cut out and verbs you can animate.
- Write the picture beside every line before animating. If a line has no picture, rewrite it.
- Pick the one word per line that gets the accent colour and the hero move.

---

## 10. Sound

In C, D, E, F and G, sharp or low sounds clearly rise when the picture changes (measured). The effect is weak in A, B and H and absent in I.

**Ours:** no stock whooshes. Each cut gets its own sound, made of what the camera passes through (paper, metal, cloth, a machine). A sound's loudness and position follow the object's easing, so it peaks when the object is fastest. Each place has its own background sound, and the next one starts slightly before the cut. Use a different recording each time, and leave some silence. Worked example: [`sound.py`](projects/woven-by-hand/sound.py).

---

## 11. The nine references

| | Subject | Length | Words per minute | Hard cuts | New images per second |
|---|---|---|---|---|---|
| A | Coca-Cola and loss aversion | 66s | 183 | 14 to 21 | about 19 |
| B | Rockefeller's drop of solder | 71s | 157 | 15 to 24 | about 13 |
| C | *The Scream* | 42s | 153 | 6 to 9 | about 29 |
| D | Zodiac | 48s | 134 | 6 | about 19 |
| E | Fear of aging | 27s | 185 | 6 to 9 | about 19 |
| F | Nolan's *Odyssey* | 27s | 158 | 8 to 12 | 12 to 18 |
| G | The jail-cell toothbrush | 40s | 165 | 11 to 12 | about 26 |
| H | Hedy Lamarr | 32s | 163 | about 22 | about 13 |
| I | Birds Aren't Real | 5s loop ×3 | none | 0 in the loop | about 12 |

Cut counts are ranges because two detection passes treat flashes and very fast wipes differently.

**A. Coca-Cola.** *Signature: objects as doors.* The camera trucks through a layered mall crowd, then the background defocuses as a newspaper rises. When the paper drops, the store is behind it. The whole world rolls with the can as it pours, and the colour drains on "lost". "LOSS AVERSION" sits behind the man's head. The opening scenes return near the end as proof.

**B. Rockefeller.** *Signature: one continuous journey.* Black-and-white halftone with scratches and soft lens edges. The film opens on an empty room, travels through the Earth to a drop of solder, and reverses the trip at the end. A single factory composite holds three focal points. A pull-back from one gauge to a grid of them shows scale.

**C. *The Scream*.** *Signature: the richest camera work.* It has the smoothest motion of the set. Smoke clears to reveal the painter, a picture swings in like a pendulum, and a square portal grows out of a painting into a war scene. Rolls are matched across cuts. One serif-italic word lands per beat under a spotlight.

**D. Zodiac.** *Signature: evidence on a table.* Circular irises with a bright flash, cranes from a face down to documents, and letters that unfold with a red highlighter in time with the voice. Hand-drawn arrows and glowing outlines guide the eye. Mono captions suit the case-file tone.

**E. Aging.** *Signature: density.* The fastest rate of large moves, about 13 per 10 seconds. Red, cream and black, with engraved halftone cutouts. A face tears open, surgical lines draw on, and faces swap on one fixed anchor. Each object hands attention to the next.

**F. *Odyssey*.** *Signature: match composition.* Triumph becomes a facepalm in the same framing, as warm light turns cold and applause turns to fists. Blurred passers-by cross the lens. A yellow line orbits in front of and behind the figure.

**G. Toothbrush.** *Signature: framing through things.* Prison bars start as the scene and become the foreground. A polaroid spins almost a full turn and its photo changes mid-spin. The gate swings open on "release". Neon type stacks into one justified block.

**H. Hedy Lamarr.** *Signature: restraint.* The fastest cutting on the emptiest frames: a grey field, one black-and-white cutout and one red accent. Her drawing is crumpled and binned on "ignored her idea". A year counter rolls from 1940 to 1990.

**I. Birds Aren't Real.** *Signature: a perfect loop.* No voice. One unbroken camera path pulls out from the Capitol, pans to a pigeon, then pushes into its eye, which returns to the start.

---

## 12. Check before a scene is finished

- [ ] Every property eases in and out. No linear moves and no sudden stops.
- [ ] The camera lands softly, then drifts. The frame never freezes.
- [ ] Each scene change carries direction and speed across it, hidden by blur or an object.
- [ ] At least four depth layers, one of them blurred in the foreground.
- [ ] Something overlaps the type, or the type overlaps something.
- [ ] One hero move and one accented word per phrase, timed to the voice.
- [ ] The move acts out the meaning of the line.
- [ ] All cutouts share light direction, grain and colour.
- [ ] The ending returns to the opening image.

---

## Limits of this analysis

- Motion was tracked across the whole picture, so large subject moves are mixed with camera moves.
- Tracking is weakest during heavy blur and full-screen flashes.
- Timing against the voice was judged mainly by eye. Measured against phrase starts, visual changes were only moderately closer than chance, and in B not closer at all.
