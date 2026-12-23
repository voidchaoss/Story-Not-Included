# Who Really Paid for Green Stamps?

**Stage now:** 4 Production
**Waiting for:** the user's answer to the rough preview, version 1. No final render before an "approved"

| | |
|---|---|
| Topic | Who really paid for S&H Green Stamps rewards, when a full book took about $120 of shopping and bought about $3 of goods |
| Orientation | 9:16 vertical (user, 2026-12-23) |
| Target duration | 10 minutes (user, 2026-12-23) |
| Working title | Who Really Paid for Green Stamps? |

## Approvals
One row for each version shown. Result is "approved" or "changes asked", with the date and the user's own words. The next stage is open only after an "approved".

| Checkpoint | Version shown, date | Result, in the user's words |
|---|---|---|
| Script | version 1, 2026-12-23 | approved, 2026-12-23: "Approve, I make both." |
| Rough preview | version 1, 2026-12-23 (540x960, 9:08, with sound) | |
| Final video | | |
| Publishing package | | |

## Voice and music
Asked together with the script approval. "Own" means the user makes and sends it, "built-in" means it is made here.

| | Choice: own / built-in | Chosen on, in the user's words | File, and its state |
|---|---|---|---|
| Voice | own | 2026-12-23, "Approve, I make both." | arrived 2026-12-23. `voice.flac` (same samples as the WAV sent), 8:44, 24 kHz mono. Every number and name right. Word times in `words.json` |
| Music | own (Suno prompt in `script.md`, part 4) | 2026-12-23, "Approve, I make both." | arrived 2026-12-23. `music.flac` (same samples), Suno, 3:19, 48 kHz stereo, about 103 bpm, G minor, clean ending. Map in `music.json` |

Built-in voice: which `voices/N.wav`, so that later films can keep the same narrator:

## Decisions
- Keep, because the user liked it:
- Structure: one stamp book followed backward, nine chapters. The coffeepot without a price tag opens and closes the film
- Honest answer: store first, then rival stores, then higher prices (0.6% on average, 72 cents a book), so partly the shopper who saved no stamps. Careful savers came out ahead on average
- **Look:** documentary collage of real photographs and scans, black and white on cream paper or an ink-dark room, one red for the key word. The real S&H stamp keeps its own yellow-green and is the only other colour. Film grain, soft depth of field, one camera
- **Colours:** cream `#f6ecd9`, ink `#10131a`, red `#dc2f1c`, plain paper `#e6dcc6`
- **Type:** only the reference fonts: Anton (big words and figures, capitals), Inter Tight 800 (information, capitals), Playfair Display Italic 600 (the voice, lower case), Roboto Mono 500 (dates and machine text)
- **Pictures:** 85 real photographs and scans, each with its licence checked. List in `CREDITS.md`, use in `assets/pictures.json`. No 3D renders, no generated pictures. Paper labels, price cards and report title pages are lettered by us on photographed paper
- **Length:** 547.85 s (9:08), because the voice sets the timing
- **Checked before the preview was sent:** all type in the reference fonts, every picture with a licence, 97.5% of the words understood in the full mix (the rest is spelling), mix -14.7 LUFS, voice typically 13 dB above the rest, 598 sound hits on their frames, camera direction carried across every cut
- **Final render:** `render.py final`, about one to two hours. Only changed parts: `--redo`
- Scenes: `storyboard.md`

## Files
- `research.md`: the fact ledger, sources, disputes, pictures that are free to use
- `script.txt`: spoken words only, version 1
- `storyboard.md`: every scene with its time, picture and room sound
- `film.py`, `film_ch1.py` to `film_ch9.py`, `cast.py`: the film. `mix.py`: the sound. `make/`: how the pictures were cut
- `CREDITS.md`: picture credits, three of them must be in the video description. `audio/CREDITS.md`: sound credits (all CC0)
- `script.md`: the full package, version 1 (script, directions, delivery, Suno prompt, sources)

## Open points
- **Say so with the film:** the coffeepot is a real percolator photographed in 1965 at a trading-stamp redemption center, not the exact catalog item. The stamp book pages are from a real 1959 Top Value book, with real S&H stamps laid on. The book cover is a period cloth cover with our own label. Gold Bell, Blue Chip and Plaid are lettered labels; Top Value is a real stamp. The store fronts are real supermarkets photographed about 1980. Chapter 8 shows modern photographs of people from behind who have nothing to do with the story
- The Safeway ad is real (Sidney Herald, 12 May 1955), but the words "a shell game" are not in this ad
- "Waldbaum's" pronunciation is not confirmed by a source
- Mrs. Paul West: read through Money (2016), not in the original Life issue
- The scans on archive.org open as text only. Its picture servers are blocked here (needed only if old catalog pages from 1915 or 1921 are wanted as pictures)
- The voiceover is 8:44, not 10:00, because it was read faster than planned. The film follows the voice, with some longer breaths at the chapter turns
- The music is 3:19, about a third of the film: use it in sections, with silences, and keep its own ending for the last picture
- "Sales" at 3:10 of the voiceover sounds a little blurred ("soils"). No fact depends on it, so no new take is needed
