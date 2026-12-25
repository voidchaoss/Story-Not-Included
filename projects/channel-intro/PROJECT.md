# Channel introduction: Story Not Included

**Stage now:** 4 Production. Voice and music received 2026-12-25, pictures being cut out
**Waiting for:** nothing. Next stop: the rough preview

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
| Rough preview | | |
| Final video | | |
| Publishing package | | |

## Voice and music
Asked together with the script approval. "Own" means the user makes and sends it, "built-in" means it is made here.

| | Choice: own / built-in | Chosen on, in the user's words | File, and its state |
|---|---|---|---|
| Voice | own | 2026-12-25: "Approved, I make both" | `voice.wav`, received 2026-12-25: 23.14 s, 24 kHz mono, all words match the script, not clipped, very quiet background |
| Music | own, from the Suno prompt in `script.md` 4 | 2026-12-25: "Approved, I make both" | `music.wav`, received 2026-12-25: 50.4 s, 48 kHz stereo, about 136 beats a minute, last hit at 48.7 s |

Built-in voice: which `voices/N.wav`, so that later films can keep the same narrator:

## Decisions
- The script is the user's own. Return it with only the corrections the facts require, marked. Suggest anything else separately
- Look: not decided yet. Colours sampled by eye from the logo so far: navy, cream, blue, yellow, orange. Measure them from `brand/` before use
- Type: the reference typography, unchanged. The lettering inside the logo is artwork and stays as it is
- Pictures that are not real, each with its reason, and whether the user has seen them: the logo and the box character are the channel's own artwork, sent by the user for this film

## Files
- `script.md`: script, direction, delivery, Suno prompt, sources, version 1, current
- `research.md`: fact ledger, and which pictures exist
- `script.txt`: the user's script, spoken words only, unchanged
- `brand/logo-mark.png`: the S mark, 1200 x 1200, transparent
- `brand/logo-full.webp`: the full logo on cream
- `brand/mascot-turnaround.webp`: the box character from five sides, on one sheet, with labels that must be cut away

## Open points
- The bowls come from Gothenburg City Museum (1960, GM:38188), reached through the environment `story-not-included`. Helsinki City Museum refuses downloads, and floridamemory.com blocks automated readers, so the 1958 party photo stays at 600 px
- The film runs about 26 s and not 30, because the recorded voice is quicker than planned. Tell the user at the preview
- `voice.py plan` does not count the word "and". The script has 51 words, not 49
