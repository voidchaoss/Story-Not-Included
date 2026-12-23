# Stage 4: The animation engine and the render tools

A small 2.5D engine made for this style: a real perspective camera, flat cutouts at any depth, eased moves, focus blur, motion blur, animated type, one film finish. It runs without a graphics card, about 10 to 40 times faster than Blender or a browser for these scenes. Use it by default. Its material is real photographs, cut out (`images.md`), and its type is fixed (`typography.md`). Other free tools are for the exceptions: matplotlib or Manim for an exact diagram, Blender for a prop that no photograph shows, both as transparent stills with the reference fonts.

## Contents
1. Project folder
2. Setup and commands
3. Writing `film.py`
4. API
5. Traps
6. Working order and time
7. If the engine cannot run

## 1. Project folder

```
projects/<slug>/
  PROJECT.md      stage, approvals, decisions, open points
  research.md     facts and sources
  script.md       the approved package       script.txt  spoken words only
  voice.wav       the user's or ours            words.json  word times
  music.*         the user's or ours            music.json  tempo and energy
  shots.md storyboard.md
  film.py         scenes (split long films into film_ch1.py ...)
  mix.py          sound cue sheet            clips.py    sounds used
  assets/raw/ assets/cut/    downloads and cutouts, with credits.json, pictures.json, searches.json
  audio/sfx/ sounds/
  CREDITS.md      every picture with its licence
  publish.md      thumbnail prompt and SEO package
```

Start by copying `assets/starter/` into it. The starter is a small film that runs in both orientations; read `film.py` first, because it shows every technique once. Its planet, hill and seed are stand-ins drawn in code, and `audit.py` refuses the final film until real pictures have replaced them.

## 2. Setup and commands

```bash
bash <skill>/scripts/setup.sh
```

Then use `PY=${VIDEO_HOME:-$HOME/.cache/video-studio}/venv/bin/python`.

| Command | What for | Time, 4 cores, no GPU |
|---|---|---|
| `$PY render.py sheet P --a 4 --b 9 --n 12 --out s.jpg` | Look at a scene while building it. Look after every change | seconds |
| `$PY render.py still P --at 3.2 --out f.png` | One frame at full quality: sharpness, edges, spelling | seconds |
| `$PY audit.py P --list` | The user's rules on type and pictures: every line, every picture, what breaks them | seconds |
| `$PY render.py preview P --out preview.mp4` | The rough preview: whole film, small, running timecode, full sound | about 3 min per film minute |
| `$PY check_picture.py preview.mp4 P` | Speed across cuts, pops, frozen or black frames | under 1 min |
| `$PY render.py final P --out film.mp4` | Full quality | about 20 to 40 min per film minute |
| `... final ... --redo 12.5-18` | Only these seconds changed | in proportion |
| `$PY render.py verify film.mp4 --like P` | Size, length, sound, full decode | seconds |

Run previews and finals in the background. They keep finished pieces, so a stopped render continues where it was. The pieces live in `P/.render/` and take up to about 500 MB per finished minute. Once a film is approved, delete them, and delete old sets when disk space runs low. The final is capped at 14 Mbit/s (about 100 MB a minute); change it with `--mbps`.

## 3. Writing `film.py`

```python
from kit import *
ORIENT = "9:16"; FPS = 30; DUR = 61.4; CUTS = [5.8, 13.2]
T1 = Through(CUTS[0], 1.3)                      # one eased move across cut 1

def build():                                    # runs once
    image("lander", "cut/lander", scale=.6, sat=.4, contrast=.1)

def s1(S, t):                                   # a pure function of time
    S.camera(Cam(17 * T1.out(t) + drift(t, 1, .14), 0, zoom(9, 18, ez(t, 0, 1.4)), focus=-1, ap=.28))
    backdrop(S, "wall", -14, 20, travel=17)
    line(S, t, "By hand", "hero", 10, 0, 4, -4, .5, on="light", out=3.4)
    S.quad(tex("lander"), 0, 0, 0, w=7, shadow=(.25, -.35, 26, .45, -.6))

def scene(S, t):
    S.bg = hexc("#111111"); (s1 if t < CUTS[0] else s2)(S, t); S.fx = dict(grain=.02, bloom=.06, scratch=.35)
```

**Units.** 1 unit is 100 px of a full-size film at z=0 with the camera at z=18. The frame shows 10.8 x 19.2 units in 9:16 and 19.2 x 10.8 in 16:9. x goes right, y up, z towards the camera. Later calls draw on top.

## 4. API

| | |
|---|---|
| `ez(t, t0, dur, a, b, e=HERO)` | One eased move of any value |
| `Track((t, v), (t, v[, ease]), ...)(t)` | Several moves in a row, each eased |
| `Through(cut, dur)` | `.out(t)` runs 0 to `.k` before the cut, `.inn(t)` runs `k-1` to 0 after it |
| `drift(t, seed, amp, per)` | Slow living movement. Different seed per object |
| `HERO SOFT SNAP GLIDE`, `Bez(x1,y1,x2,y2)` | Curves. `.peak` is where the speed is highest |
| `Cam(x, y, z, rx, ry, rz, focus=, ap=)`, `orbit(tx, ty, tz, dist, az, el, roll)` | Camera. `focus` is the depth (world z) that is sharp: 0 for `Cam`, the target for `orbit`. `ap` is the lens opening: .2 to .5 is natural, 1 is strong, 0 keeps everything sharp |
| `view(dist)` | Half width and half height seen at a distance |
| `pick(portrait, landscape)` | One film file for both shapes |
| `backdrop(S, name, z, dist, travel=)` | Far plane, fixed in the world, always large enough |
| `S.quad(tex(name), x, y, z, w= or h=, r=(rx,ry,rz), anchor=, shadow=, flip=, op=, blur=, tint=, sat=, blend=1)` | A cutout. `anchor` is the pivot. `blend=1` adds light |
| `S.ribbon(tex, points, width, a=, b=, shadow=)` | Thread, wire, route on a map. Animate `b` to draw it. Returns its end point |
| `line(S, t, words, role, width, x, y, z, t0, on="dark" or "light", key=False, out=None)` | A line of type exactly as in the reference: font, capitals, spacing, colour, shadow, entrance. `role` is `hero`, `info`, `voice` or `mono`. `key=True` is the red word |
| `label(name, words, stock="paper", "red" or "ink", role="info" or "hero")` | A torn paper label, then placed with `S.quad` |
| `S.word(text(...) or textw(...), x, y, z, fn=rise(...) or focusin(...))` | Type in the same four roles with a movement of your own, such as a counter |
| `image(name, file, scale=, pad=, wrap=, sat=, gain=, gamma=, tint=, contrast=)` | A picture with its grading |
| `paint(name, rgba, mark=)`, `paper`, `disc`, `strand`, `noise` | Textures made in code. `mark=True` says that it is light, shadow, a line or plain paper. Without it, it counts as a made picture |
| `curve(points)`, `sag(p, q, depth)` | Smooth path, hanging line |
| `S.fx` | `grain, scratch, bloom, edge, exposure, flash, sat` for this moment |

## 5. Traps

- **Easing over a time that starts before the scene** is how frame 0 and frames after cuts are already moving. A move that starts exactly at the cut looks like a stop.
- **Two overlapping moves on one value:** add two `ez` calls. Do not chain them in one `Track`, which would stop in between.
- **Counting, colour and light** also go through `ez`.
- **Hard on/off tests** (`if t > 5`) make pops. Fade or move things in, over at least 0.2 s.
- **Blurred things need `pad`** (40 to 140 px), or their blur is cut off in a straight line.
- **Large flat areas** can show bands. Paper texture and grain hide them.
- **Text that looks soft** in a still means it is out of focus: lower `ap`, or move `focus` closer to the text's z.
- **`line` and `textw` size text at z=0.** Further back it looks smaller, closer larger.
- **Texture memory:** use `scale` so a picture is not much larger than its largest size on screen.
- `film.py` must not read the clock, use unseeded random numbers or remember anything between frames, because pieces render in separate processes.

## 6. Working order and time

1. Block all scenes with plain shapes and the real voice timing. Check the whole film as a sheet.
2. Add cutouts and type scene by scene, looking at a sheet each time and a still per scene. Run `audit.py P --list` after the first scene.
3. Sound (`references/sound.md`).
4. Preview, checks, your own review. Then the user's preview.

One heavy job at a time: cutout model, 3D render and film render each want most of the machine. A 10-minute film needs several hours for the final and a good half hour for each preview, so tell the user before they wait. In a session that can end, commit the project often, because unsaved work is lost with the machine. Videos and downloaded sounds stay out of the repository because of their size.

## 7. If the engine cannot run

The compositor needs an x86 processor with AVX2. Without it, keep the same scenes and rules and use another free renderer: Blender with image planes (slow without a GPU), or a browser canvas captured frame by frame through Playwright. Tell the user it will take longer.
