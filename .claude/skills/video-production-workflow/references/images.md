# Stage 4: Finding real pictures

**The user's rule:** films are made of authentic, real-world pictures: photographs of real people, places and objects, archive photographs, real documents. This stage is a research job, not an image-making job. Something rendered or drawn is the last resort and needs a written reason. Never ask the user for images, and never send them image prompts to fill a gap.

Why it matters: the user has seen a film built mostly from drawn and rendered props and rejected it. A real photograph carries weight that a render of the same thing does not, and viewers feel the difference in the first second.

## Contents
1. The order of preference
2. Shot list
3. Searching
4. When something may be made
5. Licences
6. People, brands, and pictures that lie
7. Cutting out
8. One world
9. Records and the audit

## 1. The order of preference

| | What | Examples |
|---|---|---|
| **1** | **Authentic photographs** | The real person, place or object. Archive photographs of the event. Museum photographs of the very object |
| **2** | **Other real material** | Newspapers, letters, maps, patents, posters, tickets, stamps, stills from real footage, photographed textures, a real photograph that shows the idea instead of the thing |
| **3** | **Made** | A 3D render or a drawing. Only after the search in part 3 has failed for that shot, and only as an exception |

- **A different real picture beats a perfect fake.** No photo of the first machine? Show the later model and say so, the factory, the patent, the inventor's hands, the street outside.
- **Paintings, engravings and illustrations** are for stories where the artwork is the subject or where no camera existed yet. Not as a shortcut when photographs exist.
- **AI-generated pictures are out**, also when a stock site offers them under a free licence. Look for the signs: strange hands, melted text, lamps without cables, skin like wax. Stock sites rely on the uploader to flag them.
- **Backgrounds too:** a real wall, street, sky, desk or sheet of paper, photographed. Flat colour, light, shadow, dust, threads and lines may come from code, because they are graphics and pretend to be nothing.

## 2. Shot list

From the approved script, write `shots.md`: for every line the picture, its layers (subject, props, background, foreground) and a **shot name** such as "cashier at the till". Then search shot by shot. A small cast of recurring objects makes a film look designed: six good objects that return beat sixty that do not.

Choose shots that exist as photographs. If the plan needs something nobody could have photographed, change the shot before you think of making it.

## 3. Searching

```bash
python scripts/images.py search "supermarket checkout" --project P --shot "cashier at the till" --sheet hits.jpg
python scripts/images.py get flickr:31440005027 loc:2017646582 --out P/assets/raw
```

Look at `hits.jpg` and choose by eye. Titles mislead.

| Library | Good for | Terms |
|---|---|---|
| `flickr` | Everyday life, people, food, streets, machines, events, mostly 2005 to 2020. Up to 1024 px | Public domain or CC0, marked by the photographer |
| `loc` Library of Congress | America 1850 to 1990: people, work, shops, streets, newspapers. Very large scans | Per picture, see part 5 |
| `commons` Wikimedia | Places, machines, history, everything | Per picture. Often overloaded from cloud machines: ask it again later |
| `smithsonian` | Objects on plain backgrounds, ready to cut out | CC0 |
| `nasa` | Space, aviation, Earth, engineering | Mostly public domain |
| `met` | Objects, costume, tools, early photographs | CC0 |
| `wellcome` | Medicine, science, trades | Public domain, CC0, CC BY |
| `europeana` | Europe's archives. The file often sits on a host that is blocked here | Per picture |
| `pexels` `pixabay` `unsplash` | Modern stock photography in full size | Their own free licences. Each needs a free key |
| `openverse` | 800 million pictures from many sites. Only 10 questions a day, so name it with `--in` for the hardest shots | Public domain, CC0, CC BY |

**A proper search for one shot** is at least five wordings in at least five libraries:

1. The plain name of the thing: "cash register".
2. Its action or its people: "cashier", "paying groceries".
3. Its place or period: "grocery store 1950s".
4. Its old, technical or foreign name: "till", "Registrierkasse".
5. What stands next to it or stands for it: "shopping cart", "receipt".

- Use two to four words. The libraries match words, not meaning.
- Search for the best picture, not the first. Get two or three candidates for every important shot.
- Go beyond the tool where the topic asks for it: the national archive, city museum, company archive or newspaper archive of that country. Download by hand, add the entry to `credits.json`, and verify it like the rest.
- **"no answer" is not "no picture".** The tool says when a library is blocked, needs a key or has used up its limit. For a blocked host, propose access with the session's environment tool, with exact host names and one sentence on why, or tell the user which hosts to allow. Do not hunt for ways around a block.
- **Keys** for Pexels, Pixabay and Unsplash are free but need an account of the user. The tool reads them from the variables `PEXELS_API_KEY`, `PIXABAY_API_KEY` and `UNSPLASH_ACCESS_KEY`, which the user enters in the settings of the environment. Mention it once, when modern stock pictures are missing. Never ask for a key in the chat, and never hold up the film for one.
- **Hosts** the libraries use: `www.flickr.com live.staticflickr.com`, `www.loc.gov tile.loc.gov`, `commons.wikimedia.org upload.wikimedia.org thumb.wikimedia.org`, `ids.si.edu`, `images-api.nasa.gov images-assets.nasa.gov`, `collectionapi.metmuseum.org images.metmuseum.org images2.metmuseum.org`, `api.wellcomecollection.org iiif.wellcomecollection.org`, `api.europeana.eu`, `api.openverse.org`, `api.pexels.com images.pexels.com`, `pixabay.com cdn.pixabay.com`, `api.unsplash.com images.unsplash.com`. The indexes come from `huggingface.co` and `amazonaws.com`.
- **Size:** a cutout needs as many pixels as it fills on screen at the closest zoom, and a full-frame background at least 1080 px on its short side. Small pictures suit small objects and cutouts, not backgrounds.

## 4. When something may be made

All of this must be true:

1. The proper search above is on record for that shot, and nothing fits.
2. No other real picture can carry the line (part 1).
3. The line really needs it.

```bash
python scripts/images.py made P cut/core --shot "core memory" --how "3D render" --why "no photograph shows the path of the wire through a core"
```

- Name it at the preview, with the reason, so that the user can decide.
- Aim for more than 90% real: `audit.py` measures the share of the picture area over the whole film. Below that, search again for the largest made ones.
- **Label it** in the picture or the description if a viewer could take it for a photograph. Never pass off a render, a lookalike or a reconstruction as the real thing.
- Diagrams, maps and charts that explain something are graphics, not fake photographs. Keep them few, use the reference typography, and record them with `made` as well. A photographed map beats a drawn one.
- How: `setup.sh --3d` installs Blender as a Python module with its own Python at `$VIDEO_HOME/blender/bin/python`. Put real photographed textures on it.

## 5. Licences

Every picture must be **explicitly free for commercial use and for changes**, because a cutout is a change. "Found on the internet", "free download" and "for editorial use" are not that.

| Licence | Use |
|---|---|
| Public domain, CC0, Public Domain Mark, US government work | Yes |
| Pexels, Pixabay, Unsplash licences | Yes. Never pass the bare picture on |
| CC BY (any version) | Yes, with maker, licence and link in the video description |
| "No known restrictions" | Only with a second ground, see below |
| CC BY-SA | No. The whole film might have to carry the same licence |
| NC, ND, editorial, all rights reserved, no licence given | No |

**Verify, never assume.** `images.py get` reads each licence at its source and records what it found, where and when. `images.py verify P` does it again for all. Three cases need a person's judgement:

- **"No known restrictions"** (Library of Congress, Flickr Commons) means that the archive knows of none and promises nothing. The tool accepts it with a second ground: the work is by the US government, more than 95 years old, or its rights were given to the public. Otherwise read the collection's rights page and record what you found:
  `images.py verify P loc_123.tif --basis "rights page says: ..., so commercial use is allowed because ..." --page URL`
- **"Public domain" set by a stranger.** On Flickr and Commons anyone can click that. It counts when the uploader is the photographer, or an institution that would know. A press photo, a film still, a logo or a scan from a book on a private account is not theirs to give away. Choose another.
- **A second right inside the picture:** a photograph of a modern sculpture, painting, poster, film still or book page. The photo is free, the thing in it is not.

If a licence cannot be settled, the picture is out, however good it is.

**Credits:** `images.py credits P` writes `CREDITS.md`, with the lines that must stand in the video description at the top. They go into `publish.md` in stage 5.

## 6. People, brands, and pictures that lie

- **Recognisable private people:** fine in a neutral role that fits what they really did, such as a cashier as a cashier. Never beside a claim about crime, illness, debt, failure or politics, and never as if they endorsed something. Avoid faces of children. When in doubt, choose a crop without a face: hands, a back, a crowd.
- **Do not change a real person's** face, body or actions, and do not put them where they were not. Cutting out, colour grading and placing on an abstract background is fine.
- **Logos and packaging** may appear when the story is about them. Not as decoration.
- **Truth:** a picture beside a statement is read as proof of it. Right person, right place, right decade, or say on screen or in the description what it really shows. A picture of something similar is atmosphere, not evidence.
- Read the archive's own caption before use. Check names and dates against the ledger.

## 7. Cutting out

```bash
python scripts/cutout.py P/assets/raw/lander.jpg --out P/assets/cut/lander
python scripts/cutout.py P/assets/raw/engraving.jpg --out P/assets/cut/weaver --poly ".21,.10 .66,.12 .80,.93 .12,.96"
```

- Look at every `_check.jpg`, on blue and on white: halos, missing fingers, leftover background, holes that should be see-through (handles, wheels, between arm and body).
- The model handles photographs well. Prints and crowded pictures need `--poly`, an outline of 15 to 40 points read off the picture. Its corners come out round. For a sharp one, such as a roof, write the point twice.
- A cutout that runs off the photo's edge gives a straight cut. Hide it behind another layer or place it at the frame edge.
- Separate what must move: head, arm, lid, wheel. Fill in what the moving part uncovers from the same photograph.
- Backgrounds must continue behind the subject, because camera moves expose the gap. Use a second photograph without the subject, a real wall, paper or sky, or fill it in from its surroundings.
- Trim black scan borders, mounts and caption strips.
- Memory: the cutout model needs several GB. Do not run it next to another heavy job.

## 8. One world

Pictures from ten archives must look photographed by one camera. For each film decide palette, saturation (often low, with one accent kept), light direction, contrast, edge style (clean, or a paper edge via `--edge`) and grain. Set it once with `image("name", file, sat=.35, tint=(1.03, 1, .94), contrast=.1)` and keep to it. Grading joins black and white and colour, and a scan from 1910 and a photo from 2015. Flip a picture to match the light only if it contains no text, uniform or other detail that would become wrong.

Before animating, put all cutouts on one sheet on the film's background colour. Anything that looks as if it came from another film is graded again or replaced.

## 9. Records and the audit

| File | Holds | Written by |
|---|---|---|
| `assets/raw/credits.json` | Every download: maker, licence, page, how it was verified | `images.py get`, `verify` |
| `assets/pictures.json` | Every picture in the film and the download it came from, or why it was made | `cutout.py`, `images.py origin`, `made` |
| `assets/searches.json` | Which wordings and libraries were tried for each shot | `images.py search --project --shot` |

`python scripts/audit.py P --list` reads the film itself and reports every picture it shows, the real share, and whatever breaks the rules above. Run it when the first scenes stand, not at the end. `render.py` runs it before a preview and refuses the final film while it fails. If it fails, fix the film. Never edit the records to say something that is not true.
