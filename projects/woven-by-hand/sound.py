"""Sound design and mix for Woven by Hand: python sound.py OUT.wav audio/narration.wav TMP_DIR [--stems]

The rule for every cue: it belongs to something on screen and it moves with that thing. Nothing repeats as a stock effect.
Only what returns in the story returns in the sound: the needle's ring opens and closes the film, the lander has its metal and its weight,
the alarm beeps with its lamp, and the thread is a recurring character voiced by a different take each time."""
import os, sys
import numpy as np, soundfile as sf, pyloudnorm as pl
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "engine")]
from soundstage import *
from score import DUR, N, score
OUT, VO, TMP = sys.argv[1:4]; CLIPS = os.path.join(HERE, "audio", "sfx")
R = dict(  # one acoustic space per place in the story
    space=room(3.4, 160, 4200, .03, seed=2), table=room(.16, 250, 7000, .002, ((.004, .5), (.009, .35), (.015, .2)), seed=3), paper=room(.32, 220, 8500, .004, ((.007, .4), (.013, .3)), seed=4), machine=room(.75, 180, 5200, .008, ((.011, .5), (.019, .4), (.031, .3)), ((212, 9, .02), (431, 12, .015)), seed=5),
    hall=recorded_room(f"{CLIPS}/ir_garage.flac", 2.4, 6000), cave=recorded_room(f"{CLIPS}/ir_cave.flac", 5, 5000), cabin=room(.26, 200, 5500, .003, ((.005, .6), (.008, .5), (.012, .4)), ((187, 22, .06), (412, 26, .05), (944, 34, .03)), seed=7), helmet=room(.11, 300, 3800, .001, ((.002, .7), (.0035, .5)), ((640, 60, .06),), seed=8))
S = SoundStage(DUR, CLIPS, R); P = S.play; S.solo = [] if "--stems" in sys.argv else None
def bed(name, a, b, g, *k, **o): P(name, a, g, sync=0, loop=True, dur=b - a, fi=o.pop("fi", .5), fo=o.pop("fo", .5), gain=keys(*k) if k else None, bus=o.pop("bus", "bed"), **o)
def stroke(name, at, g, **o): P(name, at, g, sync=swell(S.clip(name), o.get("semi", 0)), fi=o.pop("fi", .08), fo=o.pop("fo", .12), **o)          # a pull or slide: its loudest moment lands on `at`
def swell(x, semi): e = smooth(np.abs(x).mean(1), 5); return float(e.argmax() / SR / 2 ** (semi / 12))
RING = -8.72                                                                          # tunes the finger cymbal to D7, which fits every chord in the score

# ---------- 1. The Moon, then a table top (0-3.92) ----------
P("ring", .03, -8, semi=RING, hp=900, pan=glide(0, 1.4, 0, -.45), gain=keys((0, 1), (1.6, .45), (3.2, .15), (4, 0)), dur=4, room="space", wet=.6)               # the needle catches the light and drifts away
P("needle_slide", .06, -15, pan=-.1, room="space", wet=.4)
bed("space", 0, 3.4, -11, (0, .7), (1.2, 1), (2, 1), (3.3, 0), semi=-1.77, cut=glide(1.98, 1.4, 9000, 260), fi=.15)
bed("chatter", .05, 2.7, -13, (.05, 0), (.4, 1), (1.7, .8), (2.6, 0), hp=450, lp=2600, pan=-.55, room="space", wet=.35)                                         # mission control, far off
P("panel", -.1, -11, sync=0, hp=70, lp=2600, dur=2.4, fi=.5, fo=.6, gain=move(-.5, 2.5, HERO, .7), pan=glide(-.5, 2.5, -.6, 0), room="space")                    # the lander's metal, easing in
P("boom", 1.68, -14, drive=2.2, hp=38, lp=900, dur=2.2, fo=1.2, room="space", wet=.15)
stroke("rope1", 2.50, -11, semi=-2, pan=glide(1.98, 1.5, .35, -.1), gain=move(1.9, 1.6, HERO, .5))                                                              # camera falls down the thread
P("cloth_hands", 2.35, -14, sync=0, dur=1.6, fi=.4, fo=.5, hp=180, gain=keys((2.3, 0), (2.8, 1), (3.3, .7), (3.9, 0)), room="table")                              # hands arrive
for i, (n, p) in enumerate((("pin1", -.35), ("pin2", -.1), ("pin3", .15), ("pin4", .4))): P(n, 2.60 + .12 * i, lp=10000, g=(-7, -8.5, -7.5, -7)[i], pan=p, dur=.3, fo=.12, room="table", wet=.4)
P("crotale", 3.93, -12, sync=1.92, semi=-1.31, hp=500, dur=4.2, fo=1.8, gain=keys((2.9, 0), (3.5, .25), (3.93, 1), (5.2, .4), (6.1, 0)), room="paper", wet=.3)     # through the eye of the needle
stroke("rope3", 3.86, -10, semi=-1, gain=across(3.92, .9, HERO, .4), pan=glide(3.6, .5, -.3, .3))

# ---------- 2. Paper, then a computer, then a phone (3.92-9.62) ----------
P("paper_flap", 3.99, -9, room="paper")
for n, st, p, g, i in (("stamp_b", 2, -.5, -9, 0), ("stamp_c", 0, -.17, -10, 1), ("stamp_d", 1, .17, -8.5, 2), ("stamp_a", -2, .5, -5.5, 3)): P(n, 4.06 + .085 * i, g, semi=st, pan=p, room="paper")     # 1, 9, 6, 9
P("spool", 3.72, -10, sync=0, dur=1.8, fi=.3, fo=.6, lp=2600, gain=move(3.6, 1.9, HERO, .6), pan=glide(3.7, 1.6, -.95, -.55))                                      # the wooden spool rolls in, close to the lens
P("projector", 4.0, -12, sync=0, dur=2.6, fi=.01, fo=.5, rate=keys((4, 1), (5.35, 1), (6.5, .4)), cut=glide(5.32, 1.3, 7000, 700), pan=.3, gain=keys((4, 1), (5.2, .9), (6.5, 0)), bus="bed")      # newsreel, running down as the camera drops
stroke("rope5", 4.78, -13, pan=-.35, semi=1); stroke("rope6", 5.18, -15, pan=.3, semi=-1)                                                                       # thread weaves behind and in front of the digits
P("reel_slow", 4.35, -17, sync=0, dur=1.25, fi=.15, fo=.3, lp=6000, rate=times(.7, lambda t: .5 + move(4.35, 1.25, GLIDE)(t)), gain=move(4.3, 1.35, GLIDE, .5), pan=-.5)                          # and the spool pays it out
bed("servers", 5.35, 12.4, -13, (5.35, 0), (6.3, 1), (7.3, 1), (8.7, .12), (9.2, .12), (9.6, .8), (10.8, .7), (12.3, 0), hp=60, cut=keys((5.35, 300), (6.4, 5000), (7.3, 5000), (8.8, 900), (9.2, 900), (9.6, 5000)))
P("kill_switch", 6.56, -8, room="machine", wet=.35)                                                                                                              # PROGRAM
P("card", 6.74, -10, pan=.35, semi=-2, room="machine", wet=.2)                                                                                                   # 72 KB
P("servers", 7.4, -9, sync=0, off=3, dur=2.1, fi=.9, fo=.3, hp=700, lp=3200, bus="bed", gain=keys((7.4, 0), (8.6, 1), (9.4, 1)))                                    # the same room, now playing out of a phone
bed("library", 7.6, 9.5, -20, (7.6, 0), (8.8, 1), (9.4, 0))
P("sticker", 8.51, -13, pan=.35, room="paper"); P("shutter", 8.80, -8, room="paper", wet=.15); P("tap", 8.95, -7, semi=-2, room="paper", wet=.15)                   # 3 MB, one photo, a finger on glass
P("disk", 9.0, -15, sync=0, dur=.95, fi=.1, fo=.25, hp=150, rate=glide(9.0, .9, .9, 2.1), gain=keys((9, .3), (9.62, 1), (9.95, 0)), room="machine")                # inside: a drive seeking, faster and faster
P("modem", 9.05, -23, sync=0, dur=.9, fi=.2, fo=.3, rate=glide(9.05, .75, .12, .5), gain=keys((9.05, .1), (9.62, 1), (9.95, 0)), pan=glide(9.05, .8, -.4, .4), room="machine")

# ---------- 3. Code turns into copper (9.62-12.02) ----------
P("typewriter_roll", 9.52, -6, sync=0, dur=1.0, fi=.05, fo=.4, hp=120, gain=keys((9.5, .6), (9.8, 1), (10.1, .7), (10.5, 0)), pan=glide(9.5, .8, -.35, .25), room="machine", wet=.3)
P("light_on", 10.20, -12, dur=1.0, fo=.6, pan=-.2, room="machine", wet=.2)                                                                                        # one line lights up
P("breaker_big", 10.76, -7, dur=1.5, fo=.8, room="machine", wet=.3)                                                                                               # CODE
P("gliss", 10.90, -14, sync=0, semi=-4, hp=170, dur=2.6, fi=.05, fo=1.3, pan=glide(10.9, 1.2, -.5, .5), room="machine", wet=.3)                                     # 22 lines pull out into 22 wires
P("spring_pull", 10.95, -16, sync=0, dur=1.4, fi=.2, fo=.4, hp=900, gain=move(10.95, 1.35, GLIDE, .8), pan=glide(10.95, 1.2, -.3, .6))
P("bowed", 11.05, -19, sync=0, semi=-1.07, dur=1.7, fi=.5, fo=.6, gain=keys((11, 0), (11.95, 1), (12.7, 0)), pan=.2, room="machine")                                # copper
stroke("grate", 12.03, -12, semi=-3, pan=glide(11.7, .8, .8, -.8), gain=across(12.02, 1.1, HERO, .5), fo=.6, room="paper")

# ---------- 4. Through is one, around is zero (12.02-14.98) ----------
bed("office", 11.9, 14.9, -19, fi=.4, fo=.5)
P("paper_a", 12.40, -11, pan=-.15, room="paper"); P("paper_b", 13.68, -13.5, pan=.2, room="paper")
stroke("wire_a", 12.32, -11, semi=-3, pan=glide(12.0, .62, -.8, -.1), fo=.25, room="paper")                                                                       # the wire slides in, bright copper
stroke("wire_b", 12.98, -14, semi=-1, pan=glide(12.62, .7, -.15, .35), gain=move(12.55, .95, GLIDE, .5), room="paper")                                              # and scrapes through the ring
P("rotary_a", 12.86, -11, pan=.05, room="paper"); P("glass", 12.87, -11, semi=1.93, hp=500, dur=2.2, fo=1.4, room="paper", wet=.4)                                   # 1: contact, bright
P("spring_pluck", 13.36, -14, sync=0, semi=-3, dur=1.1, fi=.12, fo=.6, lp=3400, gain=move(13.3, 1.05, GLIDE, .6), pan=glide(13.3, 1, -.3, .2))                      # the wire bends away
P("rotary_b", 14.10, -11, semi=-2, pan=.1, room="paper"); P("tock", 14.11, -3, semi=-4, room="paper", wet=.4)                                                      # 0: hollow, no contact
stroke("wire_c", 14.72, -12, semi=-2, pan=glide(14.4, .55, 0, .8), gain=move(14.35, .95, GLIDE, .4), room="paper")                                                  # the wire shoots on, towards the factory

# ---------- 5. The factory (14.98-19.52) ----------
P("sewing", 14.30, -17, sync=0, dur=2.6, fi=.15, fo=1.2, rate=keys((14.3, .22), (14.98, .95), (15.4, 1), (17, 1)), gain=keys((14.3, .1), (14.98, 1), (15.7, .45), (16.8, 0)), pan=glide(14.5, 1.4, .5, -.6), room="hall", wet=.3)      # a machine winds up and carries us in
bed("textile", 14.7, 19.7, -14, (14.7, 0), (15.2, 1), (18.5, .9), (19.6, 0), pan=.45, cut=keys((14.7, 1500), (15.2, 3800), (18.5, 3800), (19.3, 700)), room="hall", wet=.3)
bed("loom", 14.9, 19.6, -12, (14.9, 0), (15.6, 1), (18.6, .8), (19.5, 0), lp=2600, pan=-.55, room="hall", wet=.6)
bed("women", 14.75, 19.6, -10, (14.75, 0), (15.3, .8), (16.7, 1.2), (17.2, .8), (18.7, .7), (19.5, 0), hp=220, lp=3300, room="hall", wet=.6)
for n, at, g, p in (("pull_a", 15.42, -9, -.65), ("pull_b", 15.98, -13, 0), ("pull_c", 16.46, -15, .6)): stroke(n, at, g, pan=p, semi=-1, room="hall", wet=.25)          # thread is drawn from hand to hand, left to right
P("card2", 15.92, -11, semi=-4, pan=-.1, room="hall", wet=.2); P("creak", 16.05, -15, sync=0, dur=1.7, fi=.2, fo=.8, gain=lambda t: np.exp(-1.3 * (t - 16.05)) * (.35 + .65 * np.abs(np.sin(5.2 * (t - 15.9)))), pan=lambda t: -.1 + .35 * np.exp(-1.7 * np.maximum(0, t - 15.9)) * np.cos(5.2 * (t - 15.9)), room="hall")      # the sign swings on its string
P("steps", 16.55, -5, sync=0, dur=2.2, fi=.2, fo=.5, lp=3200, pan=glide(16.5, 1.6, .85, -.7), room="hall", wet=.5)                                                 # someone walks past
P("light_switch", 18.44, -10, semi=-1, room="hall", wet=.3)                                                                                                       # BIT
P("ring", 18.70, -17, semi=RING - 5, hp=700, dur=1.5, fi=.35, fo=.6, gain=move(18.62, 1.25, GLIDE, .8), pan=glide(18.62, 1.25, .8, -.7, GLIDE), rate=glide(18.9, .7, 1.012, .985))      # the needle passes the lens
P("pop", 19.22, -8, semi=-3, pan=.05, room="table", wet=.4)                                                                                                       # and pierces the cloth
P("blanket", 19.50, -9, sync=.49, fi=.12, fo=.3, gain=across(19.52, 1.1, HERO, .35))                                                                              # whip down through the folds of a dress

# ---------- 6. One wrong stitch (19.52-22.40) ----------
P("marbles", 19.66, -15, semi=-2, pan=-.25, room="paper"); P("marbles2", 19.90, -19, semi=-4, pan=.3, room="paper")                                                 # ferrite rings settle
bed("library", 19.5, 22.2, -19, off=4)
P("clock", 19.62, -12, sync=0, dur=2.2, fi=.2, fo=.35, lp=4200, pan=-.45, room="paper", wet=.4)                                                                     # quiet enough to hear a clock
P("string", 20.22, -12, semi=-.6, rate=keys((20.2, 1), (20.6, .985), (21.1, .955)), dur=1.3, fo=.9, pan=.15, room="paper", wet=.3)                                  # the slack wire, out of tune
P("pencil", 20.06, -14, sync=0, dur=.8, fi=.06, fo=.2, pan=lambda t: .15 + .3 * np.sin(8 * (t - 20.05)), room="table")                                              # the mistake is circled
P("drag", 20.72, -13, sync=0, dur=1.0, fi=.2, fo=.35, semi=-4, lp=2600, gain=move(20.72, 1.0, HERO, .6))
P("key_a", 21.80, -8, semi=-8, room="paper", wet=.3)                                                                                                              # DELETE, pressed once
P("tear", 21.92, -16, sync=0, off=.2, dur=.52, fi=.05, fo=.18, hp=250, pan=glide(21.92, .46, -.45, .45, SOFT), room="table")                                          # the thread strikes it out
P("key_b", 22.24, -5, semi=-11, room="cave", wet=.35); P("boom2", 22.26, -14, drive=2, hp=36, lp=700, dur=2.6, fo=1.6, room="cave", wet=.2)                           # pressed again, and the floor gives way

# ---------- 7. The computer alarm (22.40-29.12) ----------
P("launch", 22.16, -10, sync=0, dur=3.4, fi=.22, fo=1.4, hp=45, cut=keys((22.1, 400), (22.5, 3600), (23.5, 1400), (25.5, 500)), gain=keys((22.16, .2), (22.5, 1), (23.6, .45), (25.5, 0)), bus="ship", width=1.4)
bed("rocket", 22.3, 26.9, -10, (22.3, 0), (22.9, 1), (24.4, .75), (26.7, .9), hp=40, lp=2400, bus="ship"); bed("cabin", 22.35, 26.9, -13, fi=.4, lp=6500, bus="ship")
P("static", 22.40, -13, sync=0, dur=.75, fi=.02, fo=.25, hp=700, lp=3300, pan=-.25, room="cabin"); q = np.arange(int(.25 * SR)) / SR; P(np.sin(2 * np.pi * 2525 * q)[:, None], 22.48, -11, sync=0, fi=.004, fo=.004, pan=-.25, room="cabin")      # radio opens: the 2525 Hz tone Mission Control used
P("scrape", 23.05, -19, sync=0, dur=1.9, fi=.6, fo=.7, semi=-5, hp=90, lp=2000, pan=glide(23, 1.8, -.4, .2), room="cabin")                                          # hull under strain
P("panel", 23.98, -11, sync=0, off=1.2, dur=1.1, fi=.2, fo=.3, hp=90, gain=move(23.95, 1.05, HERO, .5), pan=glide(23.98, .95, .7, 0), room="cabin")                  # keypad swings in
P("latch", 24.84, -11, semi=-2, room="cabin", wet=.4); P("relay_burst", 24.40, -14, pan=-.2, room="cabin"); P("relay_burst2", 24.66, -10, pan=.2, room="cabin")       # lamp, then digits flip
P("metal_slam", 24.88, -7.5, semi=-3, drive=1.6, hp=45, dur=1.9, fo=1.2, room="cabin", wet=.5)                                                                       # 1202
for k in range(4): P("alarm", 24.50 + .62 * k, -11 + 1.0 * k, sync=0, off=.02 + k, dur=.42, semi=-12, fi=.01, fo=.05, lp=5200, pan=-.3, room="cabin", wet=.5)          # beeps on each pulse of the lamp
P("buzz", 25.55, -15, sync=0, dur=1.15, fi=.4, fo=.06, hp=80, lp=4500, rate=glide(25.55, 1.05, .95, 1.33), gain=keys((25.55, .1), (26.6, 1), (26.7, 0)), room="cabin")   # tension climbs with the push-in
P("spark_a", 26.20, -13, pan=-.35, room="cabin"); P("spark_b", 26.46, -11, dur=.3, fo=.15, pan=.3, room="cabin")
P("shutdown", 26.66, -12, sync=.80, off=.90, dur=1.15, fo=.35, room="cabin", wet=.4); P("breaker", 26.64, -8, semi=-3, room="cabin", wet=.5)                          # it chokes. Then almost nothing.
P("breath", 26.98, -24, sync=0, off=.9, dur=.42, fi=.18, fo=.10, hp=300, lp=4200, room="helmet")
for i in range(6): P(f"relay{i}", 27.40 + .10 * i, -14 + .9 * i, semi=.7 * i, dur=.16, fo=.08, pan=-.35 + .14 * i, room="cabin", wet=.4)                              # it comes back one row at a time
P("crt", 27.36, -16, dur=1.1, fo=.6, room="cabin"); P("drive_up", 27.30, -14, sync=0, dur=1.6, fi=.1, fo=.7, rate=lambda t: 0 * t + 3.0, lp=6500, gain=keys((27.3, .2), (27.8, 1), (28.4, .4), (28.9, 0)), pan=.2, room="cabin")
bed("rocket", 27.36, 28.6, -11, (27.36, .1), (27.9, 1), (28.12, 1), (28.5, 0), off=5, hp=40, lp=2600, fi=.2, fo=.2, rate=glide(27.36, .7, .45, 1.05), bus="ship2"); bed("cabin", 27.4, 29.3, -16, (27.4, 0), (27.9, 1), (28.6, .5), (29.2, 0), off=4, lp=5000, bus="ship2")
P("sandbag", 28.06, -7, semi=-3, room="space", wet=.12); P("brick", 28.09, -12, semi=-2, pan=-.2); P("boom", 28.05, -14, semi=2, drive=2.4, hp=38, lp=600, dur=1.4, fo=.9)      # touchdown
P("dust", 28.02, -19, sync=0, dur=1.35, fi=.12, fo=.8, hp=400, pan=glide(28, 1.3, -.3, .3), width=1.5, gain=keys((28, .3), (28.18, 1), (29.3, 0)))
P("metal_ticks", 28.45, -17, sync=0, dur=1.0, fi=.15, fo=.3, hp=900, pan=.25)                                                                                      # hot metal, cooling
stroke("gravel", 29.12, -17, semi=-5, hp=70, lp=2400, gain=across(29.12, 1.3, HERO, .5), fi=.3, fo=.4)

# ---------- 8. The footprint and the thread (29.12-34.3) ----------
bed("cave", 28.9, 34.3, -15, (28.9, 0), (29.8, 1), (32.4, .8), (33.9, 0), hp=48, lp=1500, fi=.6, drive=2.5)                                                                    # drone on D, the key of the score
P("snow_step", 29.60, -10, semi=-4, lp=3600, room="helmet")                                                                                                       # one step
P("breath", 29.75, -11, sync=0, off=.4, dur=1.35, fi=.5, fo=.2, hp=200, lp=4200, gain=keys((29.75, .2), (30.35, .8), (30.75, 1), (31.05, 0)), room="helmet", wet=.6)      # breathing in, in the narrator's pause
stroke("rope2", 31.02, -13, pan=glide(30.72, .7, -.85, -.25, SOFT), semi=-1)
for i, n in enumerate(("stitch1", "pin5", "stitch2", "stitch4", "stitch3", "stitch5")): P(n, 31.30 + .23 * i, -12 + .7 * i, semi=.8 * i - 1, pan=(-.35, .35)[i % 2], dur=.26, fo=.12, lp=10000, room="table", wet=.5)     # six stitches, six takes, climbing
stroke("rope4", 32.30, -18, semi=2, pan=glide(31.9, .7, .1, .5))
P("ring", 32.42, -10, semi=RING, hp=900, dur=1.9, fo=1.3, pan=.25, room="space", wet=.8); P("needle_slide", 32.40, -20, pan=.3, room="space")                       # the needle again
P("breath", 32.95, -18, sync=0, off=3.3, dur=1.3, fi=.35, fo=.7, hp=180, lp=3600, room="helmet", wet=.6)                                                           # and out

# ---------- voice ----------
v, sr = sf.read(VO); v = resample_poly(v, SR // 1000, sr // 1000); v = np.concatenate([v, np.zeros(max(0, N - len(v)))])[:N]; v = flt(v, 85); v = v + .28 * band(v, 2400, 6200) + .16 * band(v, 110, 240)
e = np.sqrt(np.maximum(smooth(v ** 2, 12), 1e-9)); v = v * np.where(e > .09, (e / .09) ** -.42, 1.); v /= np.abs(v).max(); V = np.stack([v, v], 1); V = V + .055 * conv(V, room(.7, 300, 7000, .012, seed=7))
t = np.arange(N) / SR; act = smooth((np.sqrt(np.maximum(smooth(v ** 2, 9), 0)) > .02).astype(float), 2.2).clip(0, 1)
def make_way(x, mid, rest): m = band(x, 450, 4200, 1); return (x - m) * (1 - rest * act)[:, None] + m * (1 - mid * act)[:, None]                 # step back only where speech lives; keep the air and the weight
def tape_stop(x, a, b):
    """Everything slows and sinks in pitch between a and b, as if the power failed."""
    y = x.copy(); i, j = int(a * SR), int(b * SR); u = np.linspace(0, 1, j - i); p = i + np.cumsum(np.maximum(.08, 1 - u ** 1.4)); k = p.astype(int); f = (p - k)[:, None]; y[i:j] = (x[k] * (1 - f) + x[k + 1] * f) * (np.cos(u ** 2 * np.pi / 2) ** 1.5)[:, None]; return y
def silence(x, a, b): g = np.ones(N); g[int(a * SR):int(b * SR)] = 0; return x * smooth(g, 60).clip(0, 1)[:, None]
mus = tape_stop(score(TMP), 26.36, 26.74); mus = silence(mus, 26.72, 27.42); ship = silence(tape_stop(S.render("ship"), 26.36, 26.74), 26.74, 34.3)
stems = dict(voice=.50 * V, music=.21 * make_way(mus, .58, .40), beds=make_way(S.render("bed") + ship + S.render("ship2"), .62, .25), foley=make_way(S.render("fx"), .56, .14))
for k, g in dict(beds=-1.0, foley=0.).items(): stems[k] = stems[k] * db(g)
fade = np.clip(t / .06, 0, 1) * (.5 + .5 * np.cos(np.pi * np.clip((t - 33.0) / 1.25, 0, 1))); mix = sum(stems.values()) * fade[:, None]
m = pl.Meter(SR); g = db(-14.5 - m.integrated_loudness(mix)); loudest = 20 * np.log10(np.abs(mix * g).max()); mix = limit(mix * g, db(-1.5), .004)
sf.write(OUT, mix, SR, subtype="PCM_24"); r = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); sp = act > .6; gap = act < .25
if "--stems" in sys.argv: [sf.write(f"{TMP}/stem_{n}.wav", x * g * fade[:, None], SR, subtype="PCM_24") for n, x in stems.items()]; np.save(f"{TMP}/solo.npy", np.array([(n, a, b, t0, x.astype("f4"), g) for n, a, b, t0, x in S.solo], dtype=object), allow_pickle=True)
used = {}; [used.setdefault(n, []).append(a) for _, a, _, n, _ in S.log]
print(len(S.log), "cues from", len(used), "clips | LUFS", round(m.integrated_loudness(mix), 1), "| peak", round(20 * np.log10(np.abs(mix).max()), 2), "dB, before the limiter", round(loudest, 1), "dB")
print("dB while speaking:", {n: round(r((x * g)[sp]), 1) for n, x in stems.items()}, "| in the gaps:", {n: round(r((x * g)[gap]), 1) for n, x in stems.items()}); print("used more than once:", {n: a for n, a in used.items() if len(a) > 1})
