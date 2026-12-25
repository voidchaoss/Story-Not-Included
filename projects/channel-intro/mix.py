"""The mix. Run with: python soundmix.py PROJECT. One line per sound, each with its reason. Film time in seconds."""
import json, os
from soundstage import *

DUR = 26.4; N = int(DUR * SR); LEAD = .45; CUTS = [n / 30 for n in (150, 216, 269, 328, 491, 580, 639)]
ROOMS = dict(table=room(.22, 250, 8000, .002, ((.004, .5), (.009, .3)), seed=3), kitchen=room(.45, 220, 5200, .006, ((.007, .5), (.013, .4)), seed=5), living=room(.38, 180, 3600, .005, ((.006, .5), (.011, .35)), seed=8), inside=room(.5, 300, 3000, .002, res=((310, 9, .7), (620, 12, .3)), seed=9))
S = SoundStage(DUR, "audio/sfx", ROOMS); S.solo = []
P = S.play
def bed(name, a, b, g, *k, **o): P(name, a, g, sync=0, loop=True, dur=b - a, fi=o.pop("fi", .5), fo=o.pop("fo", .5), gain=keys(*k) if k else None, bus="bed", **o)      # the air of a place
def stroke(name, at, g, **o): P(name, at, g, sync=swell(S.clip(name), o.get("semi", 0)), fi=o.pop("fi", .08), fo=o.pop("fo", .12), **o)                                 # a pull or slide, loudest at `at`

# ---------- 1. One bowl. One lid. One burp. ----------
P("tub", .60, -3, room="table", wet=.3); P("cup", .60, -7, room="table", wet=.2)                              # the bowl lands: body, then the bright skin of the plastic
stroke("lid_air", 1.80, -9, pan=glide(1.36, .8, .7, .0), hp=350)                                              # the lid drops into the picture from the right
P("close", 3.50, -3, room="table", wet=.25); P("seal", 3.52, -9, room="table", wet=.2)                         # pressed on, on the music's accent
P("squeeze", 4.22, -14, sync=.02, room="table", wet=.15)                                                                 # the bowl is squeezed together
P("pop", 4.33, -3, room="table", wet=.3); P("burp", 4.36, -1, sync=.03, hp=90, room="inside", wet=.35)                    # THE burp: the rim lets go, then the air. Nothing else sounds here
stroke("put_d", 4.90, -8, semi=-3, gain=across(5.0, .9)); P("lift", 4.76, -7)                                 # the lid comes off and passes the lens
bed("kitchen", 3.7, 5.7, -13, (3.7, 0), (4.0, 1), (5.4, 1), (5.7, 0), lp=1800)                                 # the pause around the burp is a quiet room, not a hole
# ---------- 2. Story not included ----------
P("carton", 5.42, -2, room="table"); P("soles", 5.43, -6, room="table")                                        # the box lands on both feet
P("peep", 5.56, -13, sync=.02, hp=500)                                                                                  # the paper looks out
P("slap", 5.86, -2, room="table", wet=.2); P("thump", 5.86, -6)                                               # the label is slapped on, the box answers
stroke("pull", 6.52, -7, hp=350, lp=7500); stroke("flutter", 6.92, -9, pan=.25)                                        # the paper is pulled out and flutters away upwards
# ---------- 3. You know what it looked like ----------
bed("kitchen", 6.9, 9.2, -3, (6.9, 0), (7.5, 1), (8.7, 1), (9.2, 0), lp=5000)                                 # a kitchen, heard just before it is seen
for n, at, p, g in (("put_a", 7.24, .35, -10), ("put_b", 7.32, -.35, -10), ("put_c", 7.40, .25, -11), ("cup", 7.49, -.3, -14)): P(n, at, g, pan=p, room="kitchen", wet=.4)          # four pieces are put on the shelf
P("focus", 7.78, -13, hp=400)                                                                                 # a lens ring: the memory gets sharp
# ---------- 4. You may still have the lid ----------
for i, (n, g) in enumerate((("tap_a", -5), ("tap_b", -7), ("tap_c", -8), ("tap_d", -10), ("tap_e", -11), ("tap_f", -13))): P(n, 9.0 + i * math.pi / 15.5, g, pan=(-.45, .45)[i % 2] * (1 - i / 9), room="table", wet=.35)      # it tips from side to side, each time flatter, each tap another take
# ---------- 5. But who sold it to your mother ----------
P("slide", CUTS[3], -5, sync=onset(S.clip("slide")), hp=120, lp=6500, fo=.3)                                           # a slide projector brings the next picture
bed("voices", 10.95, 13.9, -9, (10.95, 0), (11.4, 1), (11.9, .55), (13.4, .5), (13.9, 0), lp=2200, hp=220, room="living", wet=.5)      # people in a small room, far away, never words
stroke("peel", 11.86, -9, hp=400); P("paper_tap", 11.98, -13, pan=-.4)                                        # she is lifted out of the photograph, her place gets its label
stroke("fall", 13.92, -11, lp=6500, fo=.3); P("floor", 14.32, -7, room="living", wet=.6)                       # the print falls to the floor
# ---------- 6. and why in a living room? ----------
inside = lambda t: np.interp(t, [15.75, 16.36], [12000, 420])                                                  # into the bowl: the room closes over us
bed("kitchen", 13.4, 16.42, -5, (13.4, 0), (14.0, 1), (16.36, 1), (16.42, 0), lp=2600, fo=.06, cut=inside)    # the air of the house
P("clock", 13.56, -9, sync=0, dur=2.86, fi=.3, fo=.06, pan=-.35, room="living", wet=.7, cut=inside)            # a clock: the question hangs
P("chain", 14.44, -5, sync=.04, lp=6000, pan=.3, room="living", wet=.5)                                                 # she pulls the lamp's chain
P("snap", 15.14, -3, pan=-.1, room="living", wet=.4)           # a piece comes out of the bowl
P("drop", 16.04, -10, room="living", wet=.6, cut=inside)                                                       # and lands somewhere below
# ---------- 7. Every ordinary thing has a missing part ----------
for i, (n, g, p) in enumerate((("kettle", -7, -.45), ("key", -7, .4), ("shutter", -7, .45), ("sewing", -8, -.45), ("bulb", -7, .4), ("shoe", -6, -.4))): P(n, 16.31 + .13 * i, g - 2, pan=p, lp=6500, room="table", wet=.2, fo=.12)      # each thing arrives with its own voice
for i, n in enumerate(("out_a", "out_b", "out_c", "out_d", "out_e", "out_f")): P(n, 18.12 + .05 * i, -12, semi=(0, 2, -2, 4, 1, 5)[i], pan=(-.45, .4, .45, -.45, .4, -.4)[i])       # six parts pop out
P("magnet", 18.88, -6, lp=5000); P("block", 18.88, -4, room="table")                                                    # and become one, on the beat
stroke("domino_slide", 19.25, -8, lp=6500, pan=glide(18.98, .5, 0, .6), fo=.2)                                          # it slides off to the right
# ---------- 8. We go and find it ----------
for i in range(9): P(f"step{i + 1}", 19.32 + .2185 * i, -4 - (i % 2) - 3 * (i == 8), pan=-.2 + (.08, -.08)[i % 2] - .35 * max(0, i - 7), room="table", wet=.2)      # nine steps, nine takes, all on the beat
# ---------- 9. This is Story Not Included ----------
stroke("sign", 21.45, -9, semi=-7, pan=glide(21.1, .8, .8, .1), lp=3500)                                       # the heavy letter slides in
P("magnet2", 21.95, -4, lp=5000, pan=-.15); P("block2", 21.95, -3, semi=-5, room="table", wet=.4)                        # the missing part clicks into place
P("panel", 22.62, -5, room="table", wet=.3)                                                                    # the board stands
for i, n in enumerate(("big_a", "big_b", "big_c", "big_d")): P(n, 22.70 + .07 * i, -9, pan=-.2 + .2 * i, room="table", wet=.2)       # T O R Y
for i in range(11): P(f"let{i + 1}", 22.95 + (.05 * i if i < 3 else .10 + .045 * i), -12, pan=-.5 + .1 * i)     # NOT INCLUDED, letter by letter, as on a typewriter
stroke("rustle", 23.84, -10, hp=250, fo=.3); P("squeak", 23.58, -13, sync=.02, dur=.3)                                   # the box jumps
P("carton2", 24.56, -2, room="table", wet=.3); P("soles2", 24.57, -6)                                          # and lands on its name
P("seal2", 25.0, -2, room="table", wet=.3); P("close2", 25.01, -3)                                             # the lid lands on it, on the final chord
P("lift", 25.50, -8, semi=3); P("burp2", 25.53, -6, semi=5, room="inside", wet=.3)                             # one last tiny burp

# ---------- mix ----------
voice = read("voice.wav"); V = voice_chain(np.vstack([np.zeros((int(LEAD * SR), voice.shape[1])), voice]), N); act = speaking(V); t = np.arange(N) / SR
M = level(stereo(read("music.wav")), -20); music = np.zeros((N, 2))
def tape(a, b, off, fi=.004, fo=.05):                                                                          # play film time a..b from the track, `off` = track time minus film time
    i, j = int(a * SR), min(int(b * SR), N); x = M[int((a + off) * SR):][:j - i].copy(); j = i + len(x); k = int(fi * SR); x[:k] *= np.linspace(0, 1, k)[:, None]; k = int(fo * SR); x[-k:] *= (.5 + .5 * np.cos(np.pi * np.linspace(0, 1, k)))[:, None]; music[i:j] += x
tape(.59, 3.84, -.59)                                                                                          # starts with the bowl, strong accent on the lid at 3.50, its own pause leaves the burp alone
tape(5.40, 14.05, -.63, fo=.75)                                                                                # back with the box, ends as the photograph falls
tape(16.235, DUR, 23.92, fi=.02, fo=.2)                                                                        # back out of the bowl. The final chord meets the lid at 25.00
close = np.interp(t, [0, 13.2, 13.95, 16.2, 16.21, DUR], [20000, 20000, 500, 500, 20000, 20000]); music = np.where((t > 13.1)[:, None] & (t < 14.2)[:, None], sweep_lp(music, close), music)      # it sinks behind the wall instead of stopping
master(dict(voice=.50 * V, music=.46 * make_way(music, act, .72, .50), beds=make_way(S.render("bed"), act, .6, .25), foley=make_way(S.render("fx"), act, .5, .15)), "mix.wav", ".mix", fade_out=.45, solo=S.solo)
