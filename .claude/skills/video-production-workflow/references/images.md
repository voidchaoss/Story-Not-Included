# Stage 4: Finding and cutting out pictures

Finding the pictures and cutting them out is your job. The user does not supply images, and you do not send them image prompts for pictures the archives lack. (The thumbnail prompt in stage 5 is a separate deliverable.)

## 1. Shot list first

From the approved script, write `shots.md`: for every line the picture, the layers it needs (subject, props, background, foreground), and where it could come from. Search only for what the list asks for. Pick a small cast of recurring objects, since a film that keeps returning to six good objects looks designed, and one with sixty random pictures looks like a slideshow.

## 2. Where to look

```bash
python scripts/images.py search "apollo guidance computer" --in nasa,loc,met,commons
python scripts/images.py get nasa:as11-40-5868 loc:2016795345 --out projects/<slug>/assets/raw
python scripts/images.py sheet projects/<slug>/assets/raw --out sheet.jpg
```

| Source | Good for | Rights |
|---|---|---|
| NASA (`images-api.nasa.gov`) | Space, aviation, Earth, engineering | Mostly public domain. Not the logos, and check for named copyright holders and recognisable people |
| Library of Congress (`www.loc.gov`, `tile.loc.gov`) | History, portraits, posters, maps, newspapers | Per item. "No known restrictions" is usable |
| The Met (`collectionapi.metmuseum.org`, `images.metmuseum.org`) | Art, objects, costume, engravings | Open-access items are CC0 |
| Wikimedia Commons | Everything | Per item. Prefer public domain and CC0. For CC BY, credit in the description. Avoid share-alike and non-commercial |
| Smithsonian Open Access (public S3 bucket `smithsonian-open-access`, metadata under `metadata/edan/<unit>/`, pictures under `media/<unit>/`) | Objects on plain backgrounds, ideal for cutouts | CC0 where marked |
| National archives, museums and libraries of the country the story is set in | Local topics | Per item |
| 3D scans and textures under CC0 (Poly Haven and similar) | Props and surfaces | CC0 |

"Found on the internet" is not a licence. Every picture gets a row in `credits.json`, which `images.py get` writes for you. Add rows by hand for pictures from elsewhere.

**When a host is blocked** the tool says so. That means nothing about whether pictures exist. If the session has a tool for proposing network access to its environment, use it with the exact host names and one sentence on why. Otherwise tell the user which hosts to allow. Do not hunt for ways around a block.

## 3. When no free picture exists

1. **Build it:** a 3D model rendered as a still (`setup.sh --3d` installs Blender as a Python module, which has its own Python at `$VIDEO_HOME/blender/bin/python`), or a drawing in the film's own style.
2. **Show the idea another way:** an object, a map, a document, a silhouette, bold type.

Honesty rules, because a documentary look makes people believe what they see:

- Never present a lookalike, a reconstruction or something you made as a real photo of a person, place or event. If viewers could mistake it, label it in the picture or in the description.
- Do not change a real person's face, body or actions, and do not place them where they were not. Cutting them out, colour grading and placing them on an abstract background is fine.
- A period picture of something similar is acceptable as atmosphere, not as evidence for the line being spoken.

## 4. Cutting out

```bash
python scripts/cutout.py raw/lander.jpg --out projects/<slug>/assets/cut/lander
python scripts/cutout.py raw/engraving.jpg --out .../cut/weaver --poly ".21,.10 .66,.12 .80,.93 .12,.96"
```

- Look at every `_check.jpg`, on blue and on white: halos, missing fingers, leftover background, holes that should be see-through (handles, wheels, between arm and body).
- The model handles photos well. Engravings, prints and crowded pictures need `--poly`, an outline of 15 to 40 points read off the picture.
- A cutout that runs off the photo's edge gives a straight cut. Hide it behind another layer or place it at the frame edge.
- Size: a cutout needs at least its on-screen pixels at the closest zoom. A subject filling the frame in a 2x push needs about 2,000 px on its short side.
- Separate what must move: head, arm, lid, wheel. Paint in what the moving part uncovers.
- Backgrounds must continue behind the subject, because camera moves will expose the gap. Use a generic wall, paper, sky or texture, or fill it in.
- Memory: the cutout model needs several GB. Do not run it next to a 3D render or a final render.

## 5. One world

Pictures from ten archives must look photographed by one camera. For each film decide: palette, saturation (often low, with one accent colour kept), light direction, contrast, edge style (clean or paper edge via `--edge`), and grain. Set it once with `image("name", file, sat=.35, tint=(1.03, 1, .94), contrast=.1)` and keep to it. Flip a picture so the light matches only if it contains no text, uniform or other detail that would become wrong.

Before animating, put all cutouts on one sheet on the film's background colour. Anything that looks as if it came from another film gets regraded or replaced.
