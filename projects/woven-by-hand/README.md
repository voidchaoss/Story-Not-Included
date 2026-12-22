# Woven by Hand

A 34-second vertical test reel (1080 × 1920, 30 fps) that proves the toolchain against the rules in [`MOTION_PLAYBOOK.md`](../../MOTION_PLAYBOOK.md): 2.5D cutouts, a virtual camera, every move eased, and one eased move spanning every cut.

The cutouts here are stand-ins from free archives, used to test the look.

## Toolchain (all free)

| Job | Tool | Licence |
|---|---|---|
| Camera, depth, focus blur, motion blur, thread and wire | `engine/compositor.cpp` and `engine/stage.py`, written for this project | this repo |
| 3D props as still cutouts | Blender Cycles (`pip install bpy`) | GPL |
| Photo cutouts | BiRefNet | MIT |
| Type layout, letter by letter | HarfBuzz (`uharfbuzz`) | MIT |
| Narration | Kokoro-82M, voice `af_heart` | Apache 2.0 |
| Word timings | faster-whisper | MIT |
| Music | `score.py`, played by FluidSynth with the FluidR3 soundfont | LGPL / MIT |
| Finding sounds | `engine/sfx.py`: searches 253,497 public-domain Freesound recordings and downloads single clips | this repo |
| Ranking sounds by how they sound | CLAP (`laion/larger_clap_general`, ONNX build) | Apache 2.0 |
| Sound placement and mix | `engine/soundstage.py` and `sound.py` (NumPy, SciPy) | this repo |
| Encoding | FFmpeg | LGPL / GPL |

## Build

```bash
pip install numpy opencv-python-headless uharfbuzz fonttools soundfile scipy mido pyloudnorm librosa duckdb pyarrow requests
```
```bash
g++ -O3 -march=native -ffast-math -fopenmp -shared -fPIC engine/compositor.cpp -o engine/compositor.so
```
Quick contact sheet of any time range:
```bash
python projects/woven-by-hand/reel.py --w 324 --a 0 --b 9 --n 18 --sub 4 --sheet sheet.jpg
```
Full-quality picture, then sound (needs `fluidsynth` and the FluidR3 soundfont), then both together:
```bash
python projects/woven-by-hand/reel.py --out picture.mp4
```
```bash
python projects/woven-by-hand/sound.py mix.wav projects/woven-by-hand/audio/narration.wav .
```
```bash
ffmpeg -i picture.mp4 -i mix.wav -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart woven-by-hand.mp4
```

## How it is put together

- `reel.py`: one function per scene. Each is a pure function of time, so any frame can be rendered alone.
- `sound.py`: the cue sheet. 128 cues, one line each, with the reason for every sound next to it. There are no whooshes.
- `score.py`: the music.
- `audio/sfx/`: the 115 clips used, cut from 91 recordings by `make/cut_sounds.py`, with a credit list.
- `audio/words.json`: the word timings that on-screen cues follow.
- `make/`: the scripts that made the assets.
- `assets/`: finished cutouts and textures as WebP.

`Through(cut_time, duration)` in `engine/stage.py` is what makes the transitions smooth. The outgoing scene plays the first part of one eased move, the incoming scene plays the rest, and the cut sits at top speed.

## Sound rules

1. **Every sound belongs to something on screen.** If nothing moves, lands, switches or lives there, it gets no sound.
2. **Sounds follow the easing.** `move()` and `across()` in `engine/soundstage.py` use the picture's own curves, so a slide is loudest when the object is fastest, and pans with it.
3. **Every cut has its own sound**, made of whatever the camera passes through: a needle's eye, a disk drive, copper wire, a sewing machine, the folds of a dress, a key press, moon dust.
4. **Every place has its own air and its own echo.** The next place is usually heard slightly before it is seen.
5. **Nothing repeats as a stock effect.** Only things that return in the story return in the sound: the needle's ring opens and closes the film, the alarm beeps with its lamp, and the thread gets a different take each time.
6. **Silence is a sound.** When the computer chokes, everything slows, sinks and stops.
7. **The voice wins.** Music and effects step back only in the range where speech lives.

To find new sounds:
```bash
python engine/sfx.py index
```
```bash
python engine/sfx.py search "metal latch"
```
```bash
python engine/sfx.py get 383800 --out sounds
```

## Credits

- Smithsonian Open Access (CC0): Lunar Module 2 (`NASM-NASM2016-03148`), its footpad (`NASM2016-03152`), thread spool (`NMAH-RWS2025-00054`), and the prints *Profile Portrait of a Woman Sewing* (`SAAM-1972.84.1`), *Woman Seated Sewing* (`SAAM-1972.84.7`) and *Study of Two Hands* (`SAAM-1983.95.45`). The prints are older artworks, not portraits of the Apollo workers.
- Code on screen: Apollo 11 guidance computer source, public domain, from [chrislgarry/Apollo-11](https://github.com/chrislgarry/Apollo-11).
- Moon map from the three.js examples and Earth map from three-globe, both MIT-licensed repositories.
- Fonts: Anton, Inter Tight, Roboto Mono, and a fixed-weight italic cut from Playfair Display (renamed, as its licence asks). All SIL Open Font License; texts in `fonts/`.
- Sound effects: 91 CC0 recordings from Freesound, listed with their makers in [`audio/sfx/CREDITS.md`](audio/sfx/CREDITS.md). Found through the [LAION-640k mirror](https://huggingface.co/datasets/benjamin-paine/freesound-laion-640k).

## Facts behind the script

- Wire through a core reads as 1, around it as 0, and the ropes were woven by women at Raytheon: [IEEE Spectrum](https://spectrum.ieee.org/software-as-hardware-apollos-rope-memory), [Science News](https://www.sciencenews.org/article/core-memory-weavers-navajo-apollo-raytheon-computer-nasa).
- The 1201 and 1202 alarms, and the restarts that kept essential jobs running: [Apollo Lunar Surface Journal](https://www.nasa.gov/wp-content/uploads/static/history//alsj/a11/a11.1201-pa.html).
- 72 KB is 36,864 words of 16 bits each. 3 MB is an assumed size for a typical phone photo.
