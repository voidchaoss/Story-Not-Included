"""STARTER MIX. Run with: python soundmix.py PROJECT. One line per sound, each with its reason.

voice.wav  the user's voiceover          words.json  its word times (voice.py check)
music.*    the user's Suno track         audio/sfx/  short clips cut with sfx.py"""
import json, os
from soundstage import *

DUR = 12.0; N = int(DUR * SR); CUTS = [4.2, 8.3]
ROOMS = dict(open=room(2.2, 180, 4500, .02, seed=2), close=room(.18, 250, 7500, .002, ((.004, .5), (.009, .35)), seed=3))     # one acoustic space per place in the story
S = SoundStage(DUR, "audio/sfx", ROOMS); S.solo = []
def P(name, at, g, **k): S.play(name, at, g, **k) if any(os.path.exists(f"audio/sfx/{name}{e}") for e in (".flac", ".wav")) else print("NO SOUND YET:", name, "at", at)
def bed(name, a, b, g, *k, **o): P(name, a, g, sync=0, loop=True, dur=b - a, fi=o.pop("fi", .5), fo=o.pop("fo", .5), gain=keys(*k) if k else None, bus="bed", **o)      # the air of a place
def stroke(name, at, g, **o): P(name, at, g, sync=swell(S.clip(name), o.get("semi", 0)), fi=o.pop("fi", .08), fo=o.pop("fo", .12), **o)                                 # a pull or slide, loudest at `at`

# ---------- 1. The planet (0-4.2) ----------
bed("wind", 0, 4.4, -4, (0, .6), (1.5, 1), (3.6, 1), (4.4, 0), room="open")                                  # the place itself
P("stone", .55, -4, room="open")                                                                             # the planet settles
P("sand", CUTS[0], -3, sync=.6, gain=across(CUTS[0], 1.2), pan=glide(3.6, 1.2, .5, -.5))                     # the hill passes the lens: swells with the camera, moves with it
# ---------- 2. The thread (4.2-8.3) ----------
bed("room", 3.9, 8.4, -8, (3.9, 0), (4.8, 1), (7.8, 1), (8.4, 0))                                            # the next place is heard a little before it is seen
for i, n in enumerate(("pin_a", "pin_b", "pin_c")): P(n, 5.36 + .55 * i, 0, pan=(-.3, 0, .35)[i], room="close", wet=.4)     # three marks, three different takes

# ---------- mix ----------
V = voice_chain(read("voice.wav"), N); act = speaking(V)
track = next(f for f in ("music.wav", "music.mp3", "music.flac") if os.path.exists(f)); music = fit(level(read(track), -20), N)
t = np.arange(N) / SR; music = music * np.interp(t, [0, .8, DUR - 2.5, DUR], [0, 1, 1, 0])[:, None]             # shape the music by hand: where it enters, lifts, drops out and ends
master(dict(voice=.50 * V, music=.55 * make_way(music, act, .58, .40), beds=make_way(S.render("bed"), act, .6, .25), foley=make_way(S.render("fx"), act, .5, .15)), "mix.wav", ".mix", solo=S.solo)
