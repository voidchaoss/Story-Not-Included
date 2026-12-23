# Who Really Paid for Green Stamps

**Stage now:** closed on 2026-12-23
**Waiting for:** nothing. If the user reports views, retention or comments, note here what was learned

| | |
|---|---|
| Topic | "Make a video about who really paid for Green Stamps rewards, when a full book took about $120 of shopping and bought about $3 of goods." (user, 2026-12-23) |
| Orientation | 9:16 vertical (user, 2026-12-23) |
| Target duration | 5:00 minutes (user, 2026-12-23). Over 3 minutes, so a regular YouTube video and not a Short |
| Working title | Who Really Paid for Green Stamps |

## Approvals
One row for each version shown. Result is "approved" or "changes asked", with the date and the user's own words. The next stage is open only after an "approved".

| Checkpoint | Version shown, date | Result, in the user's words |
|---|---|---|
| Script | Version 1, 2026-12-23 | approved, 2026-12-23: "Approve, I make both" |
| Rough preview | Version 1, 2026-12-23 (4:25, commit 26388ad) | approved, 2026-12-23: "Render final version" |
| Final video | Version 1, 2026-12-23: `Who-Really-Paid-for-Green-Stamps.mp4`, 1080x1920, 30 fps, 4:25, 379 MB, made with `--mbps 11` because the upload limit is 400 MiB (too large for the repository, the user keeps the copy) | approved, 2026-12-23: "Approve final film" |
| Publishing package | Version 1, 2026-12-23: `publish.md`, `captions.srt`, `thumbnail.jpg` | closed without changes, 2026-12-23: "Close the project" |

## Voice and music
Asked together with the script approval. "Own" means the user makes and sends it, "built-in" means it is made here.

| | Choice: own / built-in | Chosen on, in the user's words | File, and its state |
|---|---|---|---|
| Voice | own | 2026-12-23: "Approve, I make both" | received 2026-12-23. `originals/narration.flac`, 255.4 s, 24 kHz, clean. One slip at 18.5 s: "one little grown stamp". Patched with the user's own "Green" from another line. Told at the preview, new take offered, preview approved without one. 13 pauses lengthened (`make/voice_edit.py`), film voice 265.3 s |
| Music | own (Suno) | 2026-12-23: "Approve, I make both" | received 2026-12-23. `originals/background-music.flac`, 230.9 s, C minor, about 92 BPM. Shorter than the film: so it stops after "So who?", at "But hold on" and through chapter 4 (173 to 195 s), and about 6 s of it are heard twice. Placement is at the end of `mix.py`. Never sped up |

Built-in voice: which `voices/N.wav`, so that later films can keep the same narrator:

## Decisions
- Keep, because the user liked it:
- Look: bottle green `#10291f` (dark `#0a1a14`), cream paper `#eee4ce`, stamps in green ink `#0e4828`, photographs black and white with tint (.98, 1, .95) and contrast +.12. Report cover keeps its yellow. Recurring objects: the coffee pot, the strip of stamps, the receipt
- Type: the reference typography, unchanged. Only if the user asked for something else, in their words:
- Pictures that are not real, each with its reason, and whether the user has seen them: the stamp book page, laid out from a photographed stamp, because no free photograph of a book was found. Three outlines of people were completed where the photo ended. 90.4% of the picture area over time is real (audit, 2026-12-23). Shown with preview 1
- Length: 4:25 instead of 5:00, because the voiceover is 4:15. Tell the user at the preview

## Delivered
- Final film, `Who-Really-Paid-for-Green-Stamps.mp4`, 1080x1920, 4:25, 379 MB. Not in the repository, the user has the copy. `render.py final` makes it again from this folder, after the audio is rebuilt (`make/`, `clips.py`, `mix.py`)
- Thumbnail `thumbnail.jpg`, captions `captions.srt`, publishing package `publish.md`
- Records: `research.md`, `CREDITS.md`, `SOUND_CREDITS.md`

## Files
- `publish.md`: title, description, tags, comment, settings, thumbnail prompts. `captions.srt`. `thumbnail.jpg`, from the film's own photographs (`make/thumbnail.py`)
- `stills/`: six frames from the finished film, for the thumbnail and as a record of its look
- `script.txt`: spoken words only, version 1, 683 words
- `script.md`: the package for the user: script, direction table, delivery instructions, Suno prompt, sources, pictures
- `shots.md`, `storyboard.md`: pictures and scenes. `make/`: scripts that rebuild voice, cutouts, prints and pages
- `clips.py`, `mix.py`: every sound and its reason. `SOUND_CREDITS.md`: all recordings are CC0. `CREDITS.md`: all pictures
- `research.md`: fact ledger with sources. Fact numbers in `script.md` point here

## Open points
- The two 1965 trading stamp photographs do not name the stamp company. Show them as "trading stamps, 1965", never as S&H
- `usda_295_cover.png` and pages come from the government's own report, in the public domain
- The Boston Fed picture (CC BY 2.0) needs a credit in the description
- The pronunciation of Sperry is not confirmed by a source
