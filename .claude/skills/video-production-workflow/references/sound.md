# Stage 4: Sound and mix

The user's standard, in short: varied, natural, immersive sound where every effect has a purpose and follows the movement on screen. An early version leaned on one whoosh for every move, and it sounded repetitive and predictable. That is the mistake to never make again.

## Contents
1. Seven rules
2. The voice
3. The cue sheet
4. Finding sounds
5. Building `mix.py`
6. The music track
7. Balance
8. Checks
9. What you cannot do

## 1. Seven rules

1. **Every sound belongs to something on screen or to the place.** If nothing moves, lands, switches or lives there, there is no sound. When you cannot say why a sound is there, remove it.
2. **Sounds follow the easing.** A slide is loudest when the object is fastest, and moves left to right with it. Use `move`, `across` and `glide`, which share the picture's curves.
3. **No stock whooshes, risers or booms as glue.** Each cut gets its own sound, made of what the camera passes through: paper, cloth, water, a machine winding up, a key press.
4. **Every place has its own air and echo.** A room tone or environment, and a `room` for the effects in it. The next place is usually heard a fraction before it is seen.
5. **Nothing repeats by accident.** Three footsteps are three recordings. A sound comes back only when the thing comes back in the story.
6. **Silence is a sound.** Drop everything out before the most important line at least once.
7. **The voice wins.** Everything steps back while someone speaks, mainly in the range where speech lives.

Layer important moments from two or three different things: a touch (short, bright), a body (weight), and a tail (the room or what it leaves behind).

## 2. The voice

For the user's recording and for the built-in narrator alike (making it: `voice-and-music.md` 1):

```bash
$PY voice.py check P/voice.wav P/script.txt --out P/words.json
```

Read the report before anything else:

- **Words differ in a way that changes a fact, name or number:** built-in voice: record that passage again. User's voice: stop and ask for a new take of that line, quoting it. Offer to work around small slips by following the recording.
- **Clipped, noisy, music underneath, wrong file:** tell the user at once, before building on it.
- **Length:** the film follows the voiceover. If it is more than about 10% off the agreed length, tell the user and go on, unless it crosses a limit that matters (3 minutes for a vertical Short).
- Never cut, stretch or re-voice the user's narration without saying so. Lengthening or tightening pauses between lines is normal editing. Keep `words.json` in step by running the check on the edited file.

## 3. The cue sheet

Write it scene by scene from the finished animation's real timings: time, what happens on screen, sound, why, where in the stereo field, how loud. Then look for clips. About 3 to 4 cues a second was right for a fast 34-second film. A calm long film needs far fewer. Check the sheet for gaps (movement without sound where one is expected) and for crowding under key words.

## 4. Finding sounds

```bash
$PY sfx.py index                                    # once per machine, about a minute
$PY sfx.py search "sewing machine start" --max 8
$PY sfx.py get 383800 131599 --out P/sounds
$PY sfx.py rank "old machine spinning up" --in P/sounds   # needs: bash setup.sh --rank
$PY sfx.py look P/sounds/383800.flac --out look.png       # see where the hit is
$PY sfx.py cut P/clips.py --in P/sounds --out P/audio/sfx
$PY sfx.py credits P/clips.py --out P/audio/CREDITS.md
```

This searches about 253,000 public-domain (CC0) recordings from Freesound, through a public mirror. Search for the thing and the action, not the effect: "canvas flap", not "transition". Get four to six candidates per cue, because titles mislead. Check duration, noise, and that the clip has one clear event. Other free sources, where the network allows: Freesound itself, BBC sound effects (personal and educational use only, so not for a monetised channel), Sonniss GDC bundles, NASA audio. Check each licence. Sounds can also be made in code for tones, hums and interface beeps, and real recordings are better for everything physical.

## 5. Building `mix.py`

Start from the starter's file. One line per cue, with its reason.

| | |
|---|---|
| `S.play(name, at, g, pan=, room=, wet=, semi=, hp=, lp=, fi=, fo=, dur=, rev=)` | Places a clip so that its **hit** lands at `at`. `g` in dB is relative to a common loudness, so clips start comparable |
| `sync=` | Where in the clip `at` points: `0` the start, `swell(clip)` its loudest moment |
| `gain=across(cut, 1.2)`, `gain=move(t0, dur)` | Loudness follows the speed of a move |
| `pan=glide(t0, dur, -.6, .6)` | Position follows the object |
| `loop=True, dur=, sync=0` | Room tones and beds |
| `rate=lambda t: ...`, `cut=lambda t: ...` | Speed or low-pass that moves over time |
| `room(T, lo, hi, pre, early, res)`, `recorded_room(path)` | Acoustic spaces |
| `voice_chain`, `speaking`, `make_way`, `tape_stop`, `silence`, `level`, `master` | The mix desk |

`$PY soundmix.py P` writes `mix.wav` and the separate layers used by the check.

## 6. The music track

The same for a Suno track and a built-in score (writing one: `voice-and-music.md` 2).

```bash
$PY music.py P/music.wav --out P/music.json
```

- Listen with numbers: sections, arrivals, tempo, how it ends. Decide on purpose where it enters, lifts, thins out, stops and returns. It does not have to run from the first second to the last.
- Match arrivals to story turns. Move the track or cut it on a beat, with short crossfades. Where possible, let cuts of the picture fall on beats between phrases.
- Stop the music, or take it down to one instrument, before the line that matters most.
- End on the track's own ending: line up its last chord with the last picture, and join on a beat earlier in the track.
- If vocals are present, use the parts without them. Otherwise write that section again (built-in) or ask for an instrumental version (Suno).
- **The user's track is not here yet:** start with pictures and effects, tell them it is missing, and ask once more when the preview is due, offering the built-in score as the other way. Do not swap it in without a yes.

## 7. Balance

| | While someone speaks | In the gaps |
|---|---|---|
| Voice | about -18 dB | |
| Music | about -28 dB | about -23 dB |
| Room tones | about -29 dB | about -29 dB |
| Effects | about -28 dB | about -25 dB |

These come from a mix the user received well enough to build on. Whole film: -14.5 LUFS, peaks at -1.5 dB. The voice stands about 8 to 10 dB above everything else between 500 and 4000 Hz.

## 8. Checks

```bash
$PY check_sound.py P --cues
$PY voice.py check P/mix.wav P/script.txt
```

- Voice clear on every word. Look at the weakest ones and lower what covers them.
- Hits within 60 ms of their frame.
- No hidden cues, no unintended repeats, no clicks beyond those already in the voice.
- Level steps at cuts are intended.
- Speech recognition still understands every line in the finished mix.
- The mono version loses little, because many phones play mono.

## 9. What you cannot do

You cannot hear. Everything above is measurement. Say this when you send a preview or a film, and ask the user to listen on headphones and on a phone, with rough timestamps for anything that sounds wrong. When they report something, trust their ears over the numbers.
