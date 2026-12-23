"""STARTER FILM. Copy the folder, keep the structure, replace everything you see.

Each scene is a pure function of time: given t, it says where the camera is and what stands where. Nothing is remembered between
frames, so any frame can be rendered alone. The order of the calls is the drawing order, back to front."""
from kit import *

ORIENT = "9:16"            # or "16:9". Write it as a plain string; render.py reads it
FPS = 30
DUR = 12.0                 # length of the voiceover plus a short tail
CUTS = [4.2, 8.3]          # put each cut on a breath in the voiceover (words.json has the times)
T12 = Through(CUTS[0], 1.3)                # one eased move spans the cut: .out(t) moves scene 1, .inn(t) moves scene 2
T23 = Through(CUTS[1], 1.3)
RUN = 17                                   # how far the camera travels across cut 1, in world units

INK, CREAM, RED = INKS["ink"], INKS["cream"], INKS["red"]; SAND = "#d9c7a3"      # type colours are fixed, the red is also the film's one accent
SH = (.25, -.35, 26, .45, -.6)                                             # one soft shadow for all cutouts: dx, dy, blur, strength, dz

def build():
    """Register pictures once: image("lander", "cut/lander", scale=.6, sat=.5) for files in assets/. The planet, hill and seeds below are stand-ins drawn
    in code so that the starter runs without files. In a film they are real photographs, and audit.py refuses the final render while stand-ins are left."""
    paint("wall", paper(SAND, seed=3), mark=True); paint("night", paper("#141a24", seed=5, amount=.012), mark=True); paint("planet", disc("#b98a4e", 900), pad=120); paint("glow", disc("#ffffff", 512, soft=.8), mark=True)
    paint("hill", np.dstack([paper("#5a4a3a", 1600, 700, 7)[..., :3], np.clip((np.mgrid[0:700, 0:1600][0] - 180 - 90 * np.sin(np.linspace(0, 5, 1600))) / 3, 0, 1).astype("f4")]), pad=60)
    paint("seed", disc(RED, 400), pad=140); paint("speck", disc("#8fa3bf", 128), pad=60, mark=True); paint("thread", strand(RED), pad=6, wrap=True, mark=True)
    y, x = np.mgrid[-1:1:1024j, -1:1:1024j]; r = np.hypot(x, y); paint("gate", np.dstack([np.broadcast_to(rgb(RED), (1024, 1024, 3)), np.clip((r - .05) / .03, 0, 1)]), mark=True)      # a red sheet with a small soft hole

def s1(S, t):
    """Pull back from the planet to show the title standing behind it, then travel right."""
    go = RUN * T12.out(t); d = zoom(9, 18, ez(t, -.4, 2.6)) + .22 * ez(t, 1.5, 3, e=GLIDE)                # the first move is already under way at frame 0
    S.camera(Cam(go + drift(t, 1, .14), pick(-.5, 0) + drift(t, 2, .12), d, 0, 0, Track((-.4, -3), (2.2, 0), (4.2, 1))(t), focus=mix(1.5, -1.5, ez(t, .2, 1.4)), ap=.6))
    backdrop(S, "wall", -14, 20, travel=RUN); S.quad(tex("glow"), 0, 2, -9, w=22, tint=hexc(CREAM), op=.5, blend=1)
    line(S, t, "ONE BIG", "hero", pick(10.4, 11.5), 0, pick(4.2, 1.9), -4, .5, on="light")
    S.quad(tex("planet"), 0, pick(.4, -.6) + ez(t, -.4, 2.6, -2.4, 0), 0, w=pick(7.4, 5.8), r=(0, 0, drift(t, 4, 2, 11)), shadow=SH)
    line(S, t, "idea", "voice", pick(5.6, 5.2), pick(.4, 2.4), pick(-4.9, -3.0), 2.0, 1.35, on="light", key=True)
    S.quad(tex("hill"), 6, pick(-10.0, -7.4), 5.5, w=pick(30, 38), blur=5)                               # large and soft, close to the lens: sells the depth and wipes the cut

MARKS = lambda: pick([(-15, 9, -1), (-3.0, 5.6, 0), (2.4, 1.0, .4), (-2.6, -1.8, .2), (2.6, -4.4, 0)], [(-20, 5, -1), (-6.4, 2.4, 0), (-2.0, -1.6, .4), (2.4, 1.8, .2), (6.2, -1.2, 0)])
def s2(S, t):
    """Arrive with the same speed. A red thread runs through three marks. The dive into the last mark opens the next scene."""
    inn = RUN * T12.inn(t); push = T23.out(t) / T23.k; P = MARKS(); hx, hy, _ = P[-1]; aim = SOFT(clamp(push * 1.5))
    S.camera(Cam(mix(inn + drift(t, 5, .15) + ez(t, 5.2, 3, 0, .5, GLIDE), hx, aim), mix(drift(t, 6, .12), hy, aim), zoom(18, 1.6, push), 0, Track((4.0, 5), (6.0, 0))(t) * (1 - aim), Track((4.0, 2), (6.2, -.6))(t), focus=-1.2, ap=.6 * (1 - aim)))
    backdrop(S, "night", -10, 20, travel=RUN); S.quad(tex("glow"), 0, 0, -8, w=24, tint=hexc("#2c4668"), op=.55, blend=1)
    for i in range(46): z = -7 + 13 * ((i * .618) % 1); S.quad(tex("speck"), -26 + 36 * ((i * .382) % 1), -10 + 20 * ((i * .271) % 1), z, w=.10 + .05 * (i % 3), blur=max(0, z) * 1.6, op=.55)      # specks at many depths make the travel visible
    line(S, t, "LITTLE", "hero", pick(9.6, 9.4), 0, pick(5.2, 1.5), -2.5, 4.7)
    S.ribbon(tex("thread"), curve(P, 220), .26, b=Track((3.6, .1), (7.0, 1))(t), shadow=(.14, -.2, 9, .6))
    for i, (x, y, z) in enumerate(P[2:]): u = ez(t, 5.2 + .55 * i, .7, e=SNAP); S.quad(tex("seed"), x, y + (1 - u) * 1.4, z, w=1.7 * (.6 + .4 * u), op=u, shadow=SH)
    line(S, t, "steps", "voice", 5.4, pick(-.6, 0), pick(-7.0, -4.0), 1.2, 6.4, key=True, out=7.7)

def s3(S, t):
    """Come out through the red with the same forward push, land softly, and keep a slow drift. End on the picture that opened the film."""
    d = zoom(18, 30, -T23.inn(t) / (1 - T23.k)) + .16 * (t - CUTS[1]); S.camera(Cam(drift(t, 8, .16), drift(t, 9, .14), d, 0, 0, Track((8.0, -4), (10.2, 0), (12.4, .8))(t), focus=-1.5, ap=.6))
    backdrop(S, "wall", -12, 31)
    line(S, t, "THE END", "hero", pick(10.2, 11), 0, pick(3.4, 1.5), -3, 8.75, on="light")
    S.quad(tex("planet"), 0, pick(-1.0, -1.2) + ez(t, 8.1, 1.8, -3, 0), 0, w=pick(7.0, 5.6), r=(0, 0, drift(t, 4, 2, 11)), shadow=SH)
    S.quad(tex("hill"), -4, pick(-9.6, -6.6), 5.5, w=pick(26, 34), blur=5)
    g = (T23.inn(t) + 1 - T23.k) / (1 - T23.k); hw, hh = view(d); S.quad(tex("gate"), 0, 0, 0, w=zoom(2.2 * max(hw, hh), 60 * max(hw, hh), g)) if g < .999 else None

def scene(S, t):
    S.bg = hexc(INK); (s1 if t < CUTS[0] else s2 if t < CUTS[1] else s3)(S, t)
    S.fx = dict(grain=.02, scratch=.35, bloom=.06, edge=1.)                                             # one finish over every scene
