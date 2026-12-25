# Channel introduction: Story Not Included

**Stage now:** Closed 2026-12-25
**Waiting for:** nothing

| | |
|---|---|
| Topic | Introduction video for the channel Story Not Included. The bowl with the burping lid is the example |
| Orientation | 9:16. "Vertical", 2026-12-25 |
| Target duration | 30 s, from the user's own script: 51 words at 145 a minute, 6.5 s of pauses, voice ends about 0:28, logo to 0:30 |
| Working title | This Is Story Not Included |

## Approvals
One row for each version shown. Result is "approved" or "changes asked", with the date and the user's own words. The next stage is open only after an "approved".

| Checkpoint | Version shown, date | Result, in the user's words |
|---|---|---|
| Script | version 1, 2026-12-25, the user's words unchanged | approved 2026-12-25: "Approved, I make both" |
| Rough preview | preview 1, 2026-12-25, 26.4 s, 540 x 960, with sound | approved 2026-12-25: "Approve the preview" |
| Final video | film 1, 2026-12-25, 26.4 s, 1080 x 1920, 30 fps, 48.6 MB, -14.8 LUFS | approved 2026-12-25: "Approve the film" |
| Publishing package | version 1, 2026-12-25, `publish.md` and `captions.srt` | approved 2026-12-25: "Close the project" |

## Voice and music
Asked together with the script approval. "Own" means the user makes and sends it, "built-in" means it is made here.

| | Choice: own / built-in | Chosen on, in the user's words | File, and its state |
|---|---|---|---|
| Voice | own | 2026-12-25: "Approved, I make both" | `voice.wav`, received 2026-12-25: 23.14 s, 24 kHz mono, all words match the script, not clipped, very quiet background |
| Music | own, from the Suno prompt in `script.md` 4 | 2026-12-25: "Approved, I make both" | `music.wav`, received 2026-12-25: 50.4 s, 48 kHz stereo, about 136 beats a minute, last hit at 48.7 s |

Built-in voice: which `voices/N.wav`, so that later films can keep the same narrator:

## Decisions
- The script is the user's own. Return it with only the corrections the facts require, marked. Suggest anything else separately
- Look: flat paper in the channel's own colours, measured from the logo: navy `#12263f`, cream `#fcebcb`, blue `#2f67bf`, yellow `#f5b73c`, orange `#ff5a1f`. Printed dots as on the box character. Real photographs on top. Type in ink `#10131a` or cream `#f6ecd9`, the one key word in red `#dc2f1c`. Grading: light grain, almost no glow on the flat colours, warm lamp glow only in the living room, dusk `#0a1a2c` behind its words
- Thread: the orange triangle of the S is the missing part. It is cut out of real objects, chased, and clicks into the logo
- The burp in the pause is a plastic lid popping plus a real, short human burp through a hollow room. The user saw it in the preview and approved it
- Every step of the box falls on the music (137 beats a minute), and the track's final chord meets the lid at 25.0 s
- Type: the reference typography, unchanged. The lettering inside the logo is artwork and stays as it is
- Pictures that are not real, each with its reason, and whether the user has seen them: the logo and the box character are the channel's own artwork, sent by the user for this film. They fill 56% of the picture area over time. Every other picture is a photograph

## Files
- `script.md`: script, direction, delivery, Suno prompt, sources, version 1, current
- `research.md`: fact ledger, and which pictures exist
- `script.txt`: the user's script, spoken words only, unchanged
- `storyboard.md`, `shots.md`: scenes, and where each picture comes from
- `film.py`: the film. `mix.py`, `clips.py`: the sound. `prep_brand.py`, `prep_photo.py`: the cutouts
- `stills/`: seven frames from the finished film, for the thumbnail stage. The film itself is not in the repository. `render.py final` makes it again
- `publish.md`: thumbnail prompts and YouTube package, version 1. `captions.srt`: captions, timed to the measured voice
- `CREDITS.md`, `audio/CREDITS.md`: pictures and sounds
- `brand/logo-mark.png`: the S mark, 1200 x 1200, transparent
- `brand/logo-full.webp`: the full logo on cream
- `brand/mascot-turnaround.webp`: the box character from five sides, on one sheet, with labels that must be cut away

## Open points
- The bowls come from Gothenburg City Museum (1960, GM:38188), reached through the environment `story-not-included`. Helsinki City Museum refuses downloads, and floridamemory.com blocks automated readers, so the 1958 party photo stays at 600 px
- Video description needs, besides the four lines in `CREDITS.md`: Joseph Janney Steinmetz Collection, State Library and Archives of Florida (JJS1342)
- The voice file is 24 kHz, a little dull. A 44.1 or 48 kHz export would sound brighter. Optional
- Whether a Short can be the channel trailer is not stated by YouTube. If not, a 16:9 version needs new layouts, same script and sound
- The film leaves its question open. An early episode should answer it
- The film runs about 26 s and not 30, because the recorded voice is quicker than planned. Tell the user at the preview
- `voice.py plan` does not count the word "and". The script has 51 words, not 49

## Delivered
- Final film: 26.4 s, 1080 x 1920, 30 fps, with sound, sent to the user on 2026-12-25. Not in the repository. To make it again: `mix.py`, then `render.py final`
- `publish.md`: two thumbnail prompts, title with alternatives, description with the required credits, tags, hashtags, pinned comment, settings, share text
- `captions.srt`: captions
- `thumbnail/thumbnail.jpg`: finished thumbnail, 2160 x 3840. Picture sent by the user on 2026-12-25 (made with an AI tool, its small star mark taken out at the user's request), words set by `thumbnail/make.py`
- `stills/`: seven frames from the film
- `script.md`, `research.md`, `CREDITS.md`, `audio/CREDITS.md`: script, sources and rights

## Results after publishing
Nothing reported yet.
