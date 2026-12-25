# Free toasters: why banks gave away appliances instead of interest

**Stage now:** 4 Production, checkpoint: rough preview, version 1, sent 2026-12-25
**Waiting for:** the user's yes to the preview, or changes. Then: `render.py final`, about 1.5 to 2 hours on 4 cores

| | |
|---|---|
| Topic | Why banks competed with free toasters when federal rules capped the interest savers could earn (user, 2026-12-25) |
| Orientation | 9:16 vertical (user, 2026-12-25). Over 3 minutes, so a regular vertical video, not a Short |
| Target duration | 5:00 (user, 2026-12-25) |
| Working title | The Four-Toaster Family |

## Approvals
One row for each version shown. The next stage is open only after an "approved".

| Checkpoint | Version shown, date | Result, in the user's words |
|---|---|---|
| Script | Version 1, 2026-12-25 | **Approved** 2026-12-25: "Approved, I make both" |
| Rough preview | Version 1, 2026-12-25, 4:18 | waiting |
| Final video | | |
| Publishing package | | |

## Voice and music
| | Choice: own / built-in | Chosen on, in the user's words | File, and its state |
|---|---|---|---|
| Voice | own | 2026-12-25: "Approved, I make both" | received 2026-12-25, 239.0 s, matches the script (98.3%, no wrong fact). `voice_original.wav` is untouched. `voice.wav` is the same take with longer pauses, 257.7 s, no word cut or stretched (`pauses.py`). Word times in `words.json` |
| Music | own | 2026-12-25: "Approved, I make both" | received 2026-12-25, 299.6 s, about 123 BPM, even energy, so the mix shapes it. Kept as `music.flac` (lossless), analysis in `music.json` |

Built-in voice: which `voices/N.wav`, so that later films can keep the same narrator:

## Decisions
- Keep, because the user liked it:
- Length: the film is about 4:18, not 5:00, because the voiceover is 3:59. Longer pauses instead of a stretched voice. Say so at the preview
- Look: real archive photographs as collage in depth. The user's film, one returning object (a real toaster of the 1970s, cream and brown) and one drawn red line that is the ceiling: drawn in 1933, broken in the sixties, sagging in 1980, snapped in 1986
- Colours: ledger green `#1f3a31`, ledger cream `#e9dfc4`, brass `#b58a4a`, vault black `#0f1311`, red `#dc2f1c` only for the line and one word at a time. 1933 is cold steel, the gift years warm cream, Chicago neon at night, the savers' loss cold and pale, the end glows orange like a heating coil
- Type: the reference typography, unchanged.
- Pictures that are not real: none. Only paper, light, shadow, labels, the drawn line and the rate chart are made
- Real stand-ins, labelled on screen: a plush dog for the toy of 1980 ("Not the original dog"), another seniors' group of 1981 for the Gray Panthers, a Cadillac Sedan de Ville for the Chicago bank's car ("Sedan de Ville, not the original car"; its source gives the model but no year), a committee room of 1972 for the 1979 hearing (the man in it is labelled: Congressman Wright Patman, not the lawyer), Senator Proxmire in a photo of 1967. To name at the preview
- Sound: every object has its own recording, the drawn line is always the same marker. The user's track is cut so that its breaks and returns land on the turns of the story, and it stops on its own last note after the last word

- Camera: floats on a slow circle through the whole film (`film.py`), so no shot ever stands still
- Two-line titles: the italic line overlaps the big word only when one of them is red. Two cream lines just touch

## Files
- `research.md`: fact ledger, checked 2026-12-25
- `script.txt`: spoken words only, version 1, 655 spoken words
- `script.md`: full package: script, direction, delivery notes, Suno prompt, sources, picture gaps
- `storyboard.md`: the 36 scenes, their camera and how they join. `shots.md`: pictures and sources by scene (made by `tools/shots.py`)
- `film.py`, `lib.py`, `ch1.py` to `ch10.py`: the film. `clips.py`, `mix.py`: the sound, 173 clips from 124 CC0 recordings, credits in `audio/CREDITS.md`

## Open points
- Network: on 2026-12-25 the user allowed five more hosts for this environment (Federal Reserve History, FRASER, Federal Reserve Board, St. Louis Fed files, Time)
- Tools on a new machine: run `setup.sh` again (picture search, cutout, engine). Built-in voice and music are not needed
