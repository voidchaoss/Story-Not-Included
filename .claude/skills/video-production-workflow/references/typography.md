# Typography: fixed by the reference video

The user chose one video as the definitive guide for type: "Woven by Hand", 9:16, 34 seconds. Everything below is measured from that film, from its font files and its frames. `assets/type-reference.jpg` shows eight of its frames: open it before you set the first line of a film and compare with it before the preview.

**These are the only fonts, in every film.** No other typeface, no lookalike, no extra weight, no "more fitting" font for a topic, a period or a mood. A viewer should recognise the channel by its letters alone. What makes films different from each other is their pictures, places and story, not their type.

The video is the guide for **type only**. Its rings, keypad and needle were rendered in 3D, before the user asked for real photographs. For pictures follow `images.md`.

## The four fonts

| Role | Font | Set as | Used for |
|---|---|---|---|
| `hero` | **Anton** Regular | CAPITALS and figures, no extra spacing | The one big word or number of a scene: THE MOON, 1202, ONE WRONG |
| `info` | **Inter Tight** ExtraBold 800 | CAPITALS, spacing -1.8% | The line that leads into a hero word, names, places: MINUTES BEFORE, WALTHAM, MASS. |
| `voice` | **Playfair Display** SemiBold 600 *Italic* | lowercase (names keep their capital), spacing -2.2% | The feeling or the turn, one to three words: *by hand*, *stitch*, *held.* |
| `mono` | **Roboto Mono** Medium 500 | as written | Code, data, machine text only |

The files are in `assets/fonts/`, all under the SIL Open Font License, free for commercial use. `VoiceSerif-600i.ttf` is Playfair Display Italic frozen at weight 600. Its licence reserves the original name for unchanged files, hence the other file name. Inter Tight 600 serves only as small lettering on an object, such as a key.

## The treatment

| | In the reference |
|---|---|
| **Colour** | Cream `#f6ecd9` on dark, ink `#10131a` on light, red `#dc2f1c` for the key word. On dark the red is slightly brighter. Nothing else |
| **The red** | At most one red word or number at a time. It is also the film's one accent colour |
| **Letter height** (capitals, px of 1080) | `info` 55 to 77. `hero` 135 to 310 in a line, up to 530 for a single number, and a digit may fill the frame. `voice` 110 to 305 |
| **Line width** (9:16) | `hero` 72 to 91% of the frame, `info` 50 to 82%, `voice` 50 to 90%. Keep the letter heights in 16:9 and let the widths follow |
| **Pairs** | A small `info` line directly above a `hero` line, or a `hero` line with a `voice` line below that touches or overlaps its foot. The small letters of the `voice` line reach at most 20% up the `hero` letters (*held.* under TOUCHDOWN), so the big word stays readable. Two lines, seldom three. Centred |
| **Place** | Headline in the upper third, 12 to 32% from the top. A closing `voice` line at the bottom, about 90% |
| **Shadow** | Soft and black on dark pictures. None for `hero` and `info` on paper |
| **Depth** | `hero` stands behind the subject, which covers part of it. Everything stays readable |
| **Paper labels** | Torn strips, slightly turned (3 to 7 degrees), with a soft shadow. Cream paper with ink, red with cream, ink with cream. `info` for words, `hero` for figures such as 72 KB |
| **Entrance** | `hero` and `info`: letters rise into the line one after another, out of a blur, 0.55 to 0.8 s. `voice`: letters come from blur into focus, 0.5 to 0.65 s. Always on the spoken word |
| **Exit** | Letters soften and sink away in 0.4 s, or the camera leaves them behind |

## How to set it

```python
line(S, t, "Minutes before", "info", 11.4, 0, 10.3, -6.5, 22.7)              # role, width, x, y, z, start time
line(S, t, "touchdown", "hero", 13.4, 0, 6.6, -6.5, 23.3, out=24.6)
line(S, t, "held.", "voice", 9, 0, 4.4, -5.2, 28.0)
line(S, t, "stitch", "voice", 5, .1, 4.9, 1.2, 19.9, on="light", key=True)   # on paper, in red
label("place", "Waltham, Mass."); S.quad(tex("place"), 0, 8, -.6, w=9.6, r=(0, 0, -2), shadow=(.25, -.35, 14, .42, -.6))
```

`line()` brings the font, capitals, spacing, colour, shadow and entrance of its role, so use it for every line. The engine refuses other fonts and colours, and stops when a font lacks a letter. `audit.py P --list` reads the whole film and lists each line with its size and time.

**Outside the engine** (a still made with Pillow, Blender or a chart tool, and the thumbnail): the same files, roles and colours. Never a tool's default font.

**Letters inside a photograph** (a shop sign, a newspaper, a label) are part of the real thing. Leave them as they are. Do not retype a document in a modern font to make it look real.

## When it does not fit

- **A letter is missing** (Hindi, Arabic, Chinese and others): these four fonts cover Latin with accents, and Inter Tight and Roboto Mono also Greek and Cyrillic. For anything else, reword the line, or ask the user which font they want for that script. Do not choose one.
- **The user asks for another font:** it is their rule, so they can change it. Say whether it is for this film or for all, do what they say, and note their words in `PROJECT.md`.
- **The user sends a new reference video** and says it should set the type: take full-size stills of every kind of lettering in it, and identify each font by the shapes of R, G, a, g, &, 1 and 2 against rendered candidates of the same words. Say which ones are certain and which are the closest free match, show both side by side, and ask before you replace anything here. A reference sent for motion, pace or colour does not change the type.
