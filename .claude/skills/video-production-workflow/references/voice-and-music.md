# Built-in voice and music

Read this when the user leaves the voice, the music or both to you. Both parts work alone, so use only the one that was chosen. The result has to stand next to a voiceover or a track the user would have made: same brief, same checks, no "good enough for a draft".

Both tools are free, run on this machine, need no account and may be used commercially: the narrator is [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) (Apache 2.0), the composer is [ACE-Step 1.5](https://github.com/ace-step/ACE-Step-1.5) (MIT).

## Contents
1. The voice
2. The music
3. Order, time and memory
4. When a tool cannot run
5. What to tell the user

## 1. The voice

```bash
bash scripts/setup.sh --voice          # once per machine, about 12 GB on disk, 2 to 10 minutes
PY=${VIDEO_HOME:-~/.cache/video-studio}/venv/bin/python
```

**a. Write `P/voice.txt`** from the approved script and its delivery instructions:

```text
voice: Male documentary narrator, 35 to 45, neutral American accent, warm and slightly dry, close to the microphone, speaking to one person
language: English
say: 1202 = twelve oh two

# Quiet, intimate and certain, like sharing a secret. Slow.
The software that landed us on the Moon was woven by hand. [0.7]

# Tense and urgent, building. Short hard stops, then relief on the last words.
Then, minutes before touchdown: alarm 1202. [0.4] The computer choked. [0.3] Restarted. [0.5] And held. [0.9]
```

- **The words are the approved script, letter for letter.** How a name or number is spoken goes into `say:` lines, never into the text. Whole numbers and years are handled in English. Prices, percentages, ordinals, codes like 1202 and every number in another language need a `say:` line.
- **A passage is one emotion.** Start a new `#` where the delivery instructions change the feeling: usually 10 to 50 words. One line per passage is too choppy, and the whole script in one is read flat.
- **Directions say what is heard:** loudness, speed, tension, where it falls. "Slow, soft, let the last word fall" works, "engaging" does nothing.
- **Pauses in seconds** come from the delivery instructions. The longest one belongs before or after the line that matters most.
- Name what the brief leaves open, such as a man or a woman, by what suits the story, and say in the message what you chose and why.
- Describe a voice that fits this story, and never "like" a real person. Cloning or imitating a real voice is off limits, except the user's own voice when they send a recording and ask for it.

**b. Choose the narrator.** `narrate.py voices P/voice.txt --out P/voices` reads the opening lines in three different voices. All words must be right. Between the good ones choose by pitch, pace and the brief. If none fits, change the `voice:` line and try again. If the user liked a narrator in an earlier film, copy that film's `voices/N.wav` and `N.json` instead, so the channel keeps its voice.

**c. Record it.** Run in the background:

```bash
$PY scripts/narrate.py make P/voice.txt --as P/voices/2.wav --out P/voice.wav --seconds 60
```

It records two takes of every passage in that one voice, keeps the best, sets the pauses, evens out the level and writes a clean 48 kHz file. `--seconds` fits the length through the pauses and at most a few percent of speed. If it is still off, fix the directions ("faster") or the words.

**d. Be the voice director.** Read the table it prints, and record again what is weak with `--redo 3,5`:

| It says | Do |
|---|---|
| Words below 97% or "heard: ..." | Compare with the script. Names can be the recogniser's spelling. A missing, extra or wrong word is a new take, and so is a year read digit by digit: `voice.py check` cannot see that later, because it only gets the finished number. A name read wrongly needs a `say:` line |
| Voice drifted | New take. If it stays, make that direction less extreme |
| Sounds unnatural (below 3.6) | New take, or split the passage |
| Faster or slower than directed | Say it more plainly: "very slow, space around each phrase". One retake, then live with it: pauses do most of the work |

**e. Check it like any voiceover:** `voice.py check P/voice.wav P/script.txt --out P/words.json`. Every fact, name and number must be right. There is no reason to accept a slip in a voice you can record again.

**f. Send it** and go on working. Commit `voice.txt` and the chosen `voices/N.wav` with its `.json`, so any line can be recorded again later in the same voice.

## 2. The music

```bash
bash scripts/setup.sh --music          # once per machine, 12 GB more next to the narrator, 18 GB alone
```

**a. Wait for the voice.** The score is written to its real timing, and `words.json` has it.

**b. Write `P/music.txt`** from the Suno brief and the story:

```text
style: Intimate documentary score. Felt upright piano, pizzicato cello, soft muted vibraphone, warm string pad. Dry, close, warm, sparse
bpm: 96
key: D minor
metre: 4
seconds: 38

[0:00 | 2] solo felt piano, sparse, curious
[0:13.5 | 4] cello pulse joins, tension rises
[0:26 | 2] warm strings, tender
[0:33 | 1] last soft piano chord, clean ending
```

- Times are the film's, energy goes from 1 (almost nothing) to 5 (full). Three to six sections are plenty for a minute.
- Name two to four instruments that belong to this story's world. The same default piano and strings in every film is the musical version of the overused whoosh.
- No artist, band or song names. Tempo and key go in their own lines, not in the style.
- `seconds` is when the last chord should have faded: 2 to 4 seconds after the last word. For films over about 4 minutes, write a separate plan per chapter in the same key and tempo, and join them where the story turns.

**c. Compose:** `$PY scripts/compose.py make P/music.txt --out P/music --takes 3` writes three pieces and compares them.

| Column | Read it like this |
|---|---|
| Voices | Anything but "none found" is out, or rewrite those seconds |
| Fits brief | Higher is closer to the described style. Compare only pieces of one plan |
| Energy plan | How closely the loudness follows the plan. The composer follows it loosely: 0 to +0.5 is normal, below 0 works against the story |
| Room for voice | Lower leaves more space for speech |
| Sounds until | When the piece is really over. It should be after the last word |
| Ending | "OPEN" needs a fade in the mix or a new ending |

**d. Improve what is really wrong, then stop.** `compose.py section` writes only a few seconds again and leaves the rest untouched: a passage where something sounds like a voice, a change of instrument, a new ending. Two rounds are the limit: one batch, then one section or one batch with a better plan. More takes cost half an hour and gain little, because the last step is not here but in the mix.

**e. Place it.** Copy the winner to `P/music.wav`, run `music.py`, and mix it as in `sound.md` 6. The composer hits the mood, the instruments, tempo and key. It does not write near silence or stop on a word, however you ask. So the drop before the key line, the entry on a beat and the thinning at the end are always made in `mix.py`, with `music.json` for the beats and `words.json` for the words. Write these moments into `PROJECT.md` when you choose the track.

## 3. Order, time and memory

- Order: voice, voice check, music, music check, then pictures. Never run the narrator, the composer and a render at the same time: each one can fill the memory alone.
- On a 4-core cloud machine, measured: three voice auditions about 3 minutes, narration about 4 minutes per minute of speech for each take, music about 2 minutes per minute and take. The first start on a fresh machine takes a few minutes more, because the models have to be read from disk. The first download adds 5 to 15 minutes each.
- Disk: about 24 GB for both. If space is short, make the voice first, then delete its model (`models/voice` in `VIDEO_HOME`) and install the composer, or the other way round once the score is final. Everything can be downloaded again.
- Start the download while the user is reading the script only if they have already chosen built-in.

## 4. When a tool cannot run

Needed: 8 GB of memory for the voice, 14 GB for the music, and access to PyPI, GitHub and Hugging Face. Setup stops with a message when the disk is too small. If it cannot work here:

1. Try the obvious first: free some space, ask for access to a blocked host.
2. **Voice:** the small voice (`setup.sh --quick`, then `narrate.py make ... --engine quick`) is clear and natural, runs anywhere and is often enough for a calm film, but it does not act. It is a man by default, `--speaker af_heart` is a woman. For a language neither engine speaks, a recording is the only good way.
3. **Music:** look for one long CC0 piece with `sfx.py search "ambient piano piece"`, or build a sparse score from CC0 single notes and drones. Ask the user first if the result will be clearly simpler than what they expect.
4. Tell the user in one sentence what does not work here, what you suggest, and that the other option (their own voice, Suno) is still open. They decide.

## 5. What to tell the user

- **With the finished voice:** attach it, name the character in a few words, the length, and what comes next. "The narration is ready: 58 seconds, a warm, dry male voice. I'm starting on the music and pictures now. If you'd like another voice, tell me soon, because every cut follows its timing."
- **With the music:** a line is enough. They hear it properly in the preview. Offer the track alone if they ask.
- You cannot hear either one. Words, pace, voice and energy are measured, so ask them to listen.
- In stage 5: say that both are AI-made (`publish.md`, AI use).
