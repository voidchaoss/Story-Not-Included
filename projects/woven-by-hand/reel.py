"""Woven by Hand: a 34 s test reel. Each scene is a pure function of time; one eased move spans every cut."""
import json, math, os, sys
import cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "engine"))
from stage import *
A = os.environ.get("REEL_ASSETS", os.path.join(HERE, "assets")) + "/"; FONTS = os.environ.get("REEL_FONTS", os.path.join(HERE, "fonts")) + "/"
FPS = 30; DUR = 34.3; TX = {}; TS = 1.0
INK, PAPER, RED, CREAM, GREY = hexc("#10131a"), hexc("#e8dcc4"), hexc("#dc2f1c"), hexc("#f6ecd9"), hexc("#7a7d84")

def grade(a, sat=1., gain=1., gamma=1., tint=None, contrast=0.):
    c = a[..., :3]; l = (c @ np.array([.2126, .7152, .0722], "f4"))[..., None]; c = l + (c - l) * sat; c = np.clip(c, 0, None) ** gamma * gain
    if contrast: c = np.clip(.5 + (c - .5) * (1 + contrast), 0, None)
    if tint: c = c * np.array(tint, "f4")
    a = a.copy(); a[..., :3] = np.clip(c, 0, 1); return a
SPEC = dict(  # name: (file, texture scale, padding, options)
    paper=("tex/paper", .7, 0), grid=("tex/grid", .8, 0), felt=("tex/felt", .8, 0), stars=("tex/stars", .8, 0), thread=("tex/thread", .5, 6, "wrap"), wire=("tex/wire", .5, 6, "wrap"), wireg=("tex/wiregrey", .5, 6, "wrap"),
    feltf=("tex/felt", .8, 0), disc=("tex/disc", .8, 4), glow=("tex/glow", .5, 4), blob=("tex/blob", .5, 60), dust0=("tex/dust0", .8, 40), dust1=("tex/dust1", .8, 40), dust2=("tex/dust2", .8, 40), block=("tex/block", 1, 8),
    waltham=("tex/lab_waltham", .8, 40), l72=("tex/lab_72", .9, 40), l3=("tex/lab_3mb", .8, 40), through=("tex/lab_through", .8, 40), around=("tex/lab_around", .8, 40),
    lander=("cut/lander", .62, 90, dict(sat=.50, gain=1.10, contrast=.08)), weaver1=("cut/weaver1", .8, 140), weaver2=("cut/weaver2", .75, 140), handL=("cut/handL", .85, 110), handR=("cut/handR", .85, 110), spool=("cut/spool", .4, 110, dict(sat=.25, gain=1.05)), pad=("cut/pad", .8, 80, dict(sat=.45, gain=1.05)),
    ringA=("r3d/ringA", .72, 110, dict(gain=1.35, gamma=.86)), ringB=("r3d/ringB", .72, 110, dict(gain=1.35, gamma=.86)), needle=("r3d/needle", .8, 70, dict(gain=1.12, gamma=.72)), moon=("r3d/moon", .75, 60, dict(sat=.15, gain=1.25, gamma=.88)), earth=("r3d/earth", .75, 60, dict(sat=.62, gain=1.1)), land0=("r3d/land0", .8, 30, dict(sat=.4)), land1=("r3d/land1", .8, 30, dict(sat=.4)), land2=("r3d/land2", .7, 30, dict(sat=.4)),
    foot=("r3d/foot", .9, 0, dict(sat=.35, gain=1.12, contrast=.10)), footf=("r3d/foot", .9, 0, dict(sat=.35, gain=1.12, contrast=.10)), ground=("r3d/ground", .9, 0, dict(sat=.35, gain=1.12, contrast=.10)), groundf=("r3d/ground", .7, 0, dict(sat=.35, gain=1.0, contrast=0.)), phone=("tex/phone", .8, 60), photo=("tex/photo", .8, 0), el=("tex/el", 1, 60), dsky=("r3d/dsky", 1, 80), key=("r3d/key", .8, 110, dict(sat=.35, gain=1.02)))
def tex(n):
    if n in TX: return TX[n]
    if n.startswith("code"): f, s, p, o = f"tex/{n}", .75, 14, None
    elif n[0] == "d" and len(n) == 2: f, s, p, o = f"tex/{n}", .6, 60, None
    else: f, s, p, *o = SPEC[n]; o = o[0] if o else None
    if not any(os.path.exists(A + f + e) for e in (".png", ".webp")): print("missing", f); TX[n] = add_tex(np.zeros((64, 64, 4), "f4")); return TX[n]
    im = load(A + f + ".png")
    if n in ("feltf", "groundf"): h, w = im.shape[:2]; e = np.clip(np.arange(h, dtype="f4") / (.16 * h), 0, 1)[:, None]; im = np.dstack([im[..., :3], np.repeat(e * e * (3 - 2 * e), w, 1)]).astype("f4")
    if n == "footf": h, w = im.shape[:2]; y, x = np.mgrid[0:h, 0:w].astype("f4"); e = np.clip(np.minimum(np.minimum(x, w - 1 - x) / (.13 * w), np.minimum(y, h - 1 - y) / (.10 * h)), 0, 1); im[..., 3] *= e * e * (3 - 2 * e)
    im = grade(im, **o) if isinstance(o, dict) else im; TX[n] = add_tex(im, int(p * max(TS, .5)), o == "wrap", s * TS); return TX[n]
FN = {}
def font(n, size):
    k = (n, size)
    if k not in FN: FN[k] = Font(FONTS + n + ".ttf", max(16, int(size * TS)))
    return FN[k]
WD = {}; KIND = {"hero": ("Anton-Regular", 0), "voice": ("VoiceSerif-600i", -.022), "info": ("InterTight-800", -.018), "mono": ("RobotoMono-500", 0)}
def W(txt, kind, em, track=None, align="c"):
    k = (txt, kind, em, track, align)
    if k not in WD:
        n, tr = KIND[kind]; WD[k] = Word(font(n, min(900, max(80, int(em * 105)))), txt, em, tr if track is None else track, align)
    return WD[k]

def WF(txt, kind, width, track=None, align="c"):
    """Word sized to a width in world units."""
    k = (txt, kind, -width, track, align)
    if k not in WD: n, tr = KIND[kind]; r, w = font(n, 200).shape(txt, tr if track is None else track); WD[k] = W(txt, kind, round(width / (w / font(n, 200).size), 3), track, align)
    return WD[k]

# ---------- type entrances: every glyph eases in and out ----------
def rise(t, t0, em, st=.028, dur=.62, out=None):
    def f(i, n):
        u = HERO((t - t0 - i * st) / dur); q = clamp((t - t0 - i * st) / (dur * .55)); o = q * q * (3 - 2 * q); d = dict(dy=-(1 - u) * em * .62, rz=(1 - u) * -7, op=o, blur=min(26, (1 - u) * em * 9))
        if out is not None: v = SOFT((t - out - i * st * .5) / .4); d["op"] *= 1 - v; d["dy"] += v * em * .35; d["blur"] += min(24, v * em * 9)
        return d
    return f
def focusin(t, t0, em, st=.05, dur=.75, out=None):
    def f(i, n):
        u = SOFT((t - t0 - i * st) / dur); d = dict(op=u, blur=min(28, (1 - u) * em * 16), sc=1.16 - .16 * u, dy=(1 - u) * em * .06)
        if out is not None: v = SOFT((t - out) / .4); d["op"] *= 1 - v; d["blur"] += min(24, v * em * 10)
        return d
    return f
def curve(P, n=160):
    """Smooth Catmull-Rom path through points."""
    P = np.asarray(P, "f8"); P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); m = len(P) - 3; u = np.linspace(0, m - 1e-9, n); i = u.astype(int); f = (u - i)[:, None]; a, b, c, d = P[i], P[i + 1], P[i + 2], P[i + 3]; return .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)
def sag(p, q, s, n=60, wob=0, t=0): u = np.linspace(0, 1, n)[:, None]; P = np.asarray(p, "f8") * (1 - u) + np.asarray(q, "f8") * u; P[:, 1] -= (4 * u * (1 - u))[:, 0] * (s + wob * math.sin(t * 2.1)); return P
def spin(P, a, c): R = rot(0, 0, a)[:2, :2]; P = np.array(P, "f8"); P[:, :2] = (P[:, :2] - c) @ R.T + c; return P

# ---------- cuts ----------
C12, C23, C34, C45, C56, C67, C89 = 3.92, 9.62, 12.02, 14.98, 19.52, 22.40, 29.12
T12, T23, T34, T45, T56, T67, T89 = Through(C12, 1.35), Through(C23, 1.35), Through(C34, 1.25), Through(C45, 1.3), Through(C56, 1.2), Through(C67, 1.35), Through(C89, 1.35)

def needle(S, E, h, ang, back, front, w, op=1., shadow=(.4, -.5, 22, .45, -1.5), b=1., eye_y=0.):
    """Needle placed by its eye, with the thread passing behind, through the hole and out in front."""
    R = rot(0, 0, ang); c = np.array(E) - R @ np.array([0, 4.0 / 10.4 * h + eye_y, 0]); T_ = tex("thread"); sh = (.05, -.08, 6, .55)
    S.ribbon(T_, curve([*back, E], 120), w, b=b, op=op, shadow=sh); S.quad(tex("needle"), *c, h=h, r=(0, 0, ang), op=op, shadow=shadow); S.ribbon(T_, curve([E, *front], 120), w, op=op * (b >= 1), shadow=sh)

def s1(S, t):
    """Macro on a threaded needle, pull back to the Moon, follow the thread down to the hands, then through the needle's eye."""
    S.bg = hexc("#06080c"); down = ez(t, 1.98, 1.50, e=HERO); eye = T12.out(t) / T12.k; ox, oy = 0.0, -31.0
    cz = Track((-.5, 9.6), (1.75, 18))(t); foc = mix(6, -2.5, ez(t, .10, 1.15)); z = mix(cz, 16.5, down); ex, ey, ez_ = ox + .06, oy + 2.2, 3.0
    cam = Cam(mix(1.5 * (1 - ez(t, -.5, 2.1)) + drift(t, 1, .16), ex, clamp(eye * 1.25)), mix(1.3 + ez(t, -.5, 2.2, -1.6, 0) + drift(t, 2, .12), oy + .9, down), z, 0, 0, Track((-.6, -5), (1.7, 0), (3.6, 1.2))(t) + drift(t, 3, .35), ap=1.25)
    cam.focus = cam.z - mix(foc, 1.5, down)
    if eye > 0: q = SOFT(clamp(eye * 1.3)); cam.y = mix(cam.y, ey, q); cam.x = mix(cam.x, ex, q); cam.z = ez_ + (z - ez_) * (.21 / (z - ez_)) ** eye; cam.focus = mix(cam.focus, max(.2, cam.z - ez_), q)
    S.camera(cam); lx, ly, lr = Track((-.5, (-3.6, 7.6, -9)), (2.0, (-.15, -1.35, 7)))(t); st = [(ox - 5.8 + i * .92, oy - 3.2 + .10 * math.sin(i * 1.7), -.95) for i in range(8)]
    def lead(): S.ribbon(tex("thread"), curve([(lx + .1, ly - 2.0, -2.4), (lx + .7, ly - 5.2, -1.0), (-1.0, -10.8, 2.0), (1.0, -14.5, 2.4), (.2, -19.0, 1.0), (-2.0, -23, .2), (-6.2, -26.5, -.6), (-7.6, -31.5, -.7), st[0]], 260), .21, b=Track((.9, 0), (1.95, .33), (3.0, 1))(t), shadow=(.16, -.2, 9, .5))
    if down < .97:
        S.quad(tex("stars"), 0, 4, -42, w=62, dof=False); S.quad(tex("glow"), 3.4, 5.4, -30, w=52, tint=hexc("#2b3a55"), op=.55, blend=1)
        S.quad(tex("glow"), 3.9, 1.5, -21, w=26, tint=hexc("#4a6f9e"), op=.35, blend=1); S.quad(tex("earth"), 3.9, 1.5 + ez(t, -.8, 3, -4.6, 0), -20, w=10.5, r=(0, 0, drift(t, 4, 1.2, 14)))
        S.word(WF("THE SOFTWARE THAT", "info", 10.4), 0, 8.9, -6, fn=rise(t, .22, 1.2, .018), tint=CREAM, shadow=(.05, -.06, 14, .6)); S.word(WF("LANDED US ON", "info", 9.0), 0, 7.35, -6, fn=rise(t, .84, 1.2, .020), tint=CREAM, shadow=(.05, -.06, 14, .6))
        S.word(WF("THE MOON", "hero", 12.4), 0, 2.2, -6, fn=rise(t, 1.18, 4, .03, .78), tint=CREAM, shadow=(.1, -.2, 26, .55))
        S.quad(tex("land2"), -2, -9.3, -15, w=37); S.quad(tex("groundf"), 0, -34.0, -7.1, w=40, tint=(.62, .62, .62)); S.quad(tex("land1"), 2, -9.2, -7, w=29)
        S.quad(tex("blob"), lx + .2, -6.4, -3, w=9, h=1.6, tint=(0, 0, 0), op=.55 * ez(t, .6, 1.3))
        S.quad(tex("lander"), lx, ly + drift(t, 5, .12), -2.5, w=9.4, r=(0, 0, lr + drift(t, 6, .8)), shadow=(.5, -.35, 40, .5, -.6))
        S.quad(tex("land0"), .5, -11.2, 3.2, w=23); S.quad(tex("groundf"), 0, -30.8, 3.1, w=30)
        lead() if down <= .03 else None; fg = ez(t, .02, 1.55); o = 1 - ez(t, 1.25, .4)
        if o > .01: E = (mix(1.25, 8.6, fg), mix(.35, -3.4, fg), 6.0); X = lambda x, y, z: (E[0] + x, E[1] + y, z); needle(S, E, 12, mix(-34, -66, fg), [X(-7, -3.4, 5.5), X(-2.6, -.4, 5.6), X(-.7, .22, 5.85)], [X(.55, -.42, 6.15), X(1.9, -.55, 6.3), X(5, 1.6, 6.2), X(12, 4, 6)], .155, op=o, shadow=(.5, -.6, 30, .4, -2))
    if down > .03:
        S.quad(tex("feltf"), ox, oy - 6.4, -1.2, w=34); S.quad(tex("glow"), ox + 1, oy + 2, -1.0, w=22, tint=hexc("#6a5440"), op=.34, blend=1); pull = ez(t, 2.25, 1.5); P3 = (pull - 1) * 3.0
        lead()
        S.word(WF("WOVEN", "hero", 8.8), ox, oy + 5.75, -1.0, fn=rise(t, 2.40, 3.6, .035, .62), tint=CREAM, shadow=(.07, -.12, 14, .7))
        for i in range(0, 7, 2): S.ribbon(tex("thread"), sag(st[i], st[i + 1], -.10, 12), .24, b=ez(t, 2.45 + i * .06, .35), shadow=(.03, -.07, 5, .7))
        S.quad(tex("handL"), ox - 2.0, oy - 1.9 + mix(-2.6, 0, pull), 1.0, w=8.6, r=(0, 0, 10 + drift(t, 8, 1.2)), flip=True, anchor=(.75, .3), shadow=(.35, -.5, 34, .55, -1), tint=(1.06, .98, .86))
        E = (ex, ey + .40 + P3, 3.0); S.quad(tex("glow"), ex, ey + P3, 2.94, w=2.6, h=3.4, tint=PAPER, op=.30 * ez(t, 2.9, .8), blend=1); S.quad(tex("disc"), ex, ey + P3, 2.97, w=1.26, sx=.168, op=ez(t, 2.7, .7), tint=tuple(c * k for c, k in zip(PAPER, (.90, .90, .88))), dof=eye <= 0)
        needle(S, E, 10.0, 0, [st[6], (ox + 1.7, oy - 4.0, 0), (ox + 3.0, oy - .8 + P3 * .6, 1.6), (ex + 1.5, ey + 1.75 + P3, 2.7), (ex + .28, ey + .85 + P3, 2.9)], [(ex - .30, ey + .56 + P3, 3.12), (ex - 1.1, ey + .95 + P3 + drift(t, 11, .1), 3.2), (ex - 2.3, ey + .55 + P3 + drift(t, 12, .16), 3.2)], .15, eye_y=.40)
        S.quad(tex("handR"), ox + .75, oy - 2.1 + mix(-2.6, 0, pull), 3.3, w=8.8, r=(0, 0, 12 + (1 - pull) * 10 + drift(t, 9, 1.0)), anchor=(.05, .35), shadow=(.35, -.5, 34, .55, -1.5), tint=(1.06, .98, .86))
        S.word(WF("by hand", "voice", 8.0), ox, oy - 5.75, .5, fn=focusin(t, 2.68, 2.4, .035, .55), tint=(RED[0] * 1.2, RED[1] * 1.3, RED[2] * 1.3), shadow=(.07, -.1, 14, .9))
    S.fx = dict(scratch=.55, bloom=.09, edge=1)

def s2(S, t):
    """1969, then the whole program, then the pull-back that shows how small it is."""
    S.bg = tuple(.93 * c for c in PAPER); go = ez(t, 5.32, 1.40, e=GLIDE); back = ez(t, 7.30, 1.75, e=HERO); dive = T23.out(t); inn = T12.inn(t); dv = dive / T23.k
    By = -60.0; Pc = (8.6, By + 11.5); d = 18 * math.exp(3.4 * -inn) * mix(1, 17.4 / 18, go); d = math.exp(mix(math.log(d), math.log(89), back)); x, y = 0, mix(0, By + .4, go)
    x, y = mix(x, Pc[0], back), mix(y, Pc[1] - .5, back)
    if dive > 0: q = SOFT(clamp(dv * 1.25)); x, y, d = mix(x, 0, q), mix(y, By, q), d * (3.4 / 89) ** dv
    far = clamp(d / 18, 1, 9); S.camera(Cam(x + drift(t, 1, .14 * far), y + drift(t, 2, .14 * far), d, 0, 0, Track((3.4, -6), (4.9, 0), (6.4, 0), (7.3, -1.5), (9.0, 1.2))(t) + drift(t, 3, .4), focus=d, ap=1.1))
    if go < .98:
        S.quad(tex("paper"), 0, 0, -34, w=170); S.quad(tex("grid"), 0, 0, -3.2, w=34, shadow=(1.2, -1.4, 40, .35, -2)); S.quad(tex("grid"), 0, -44, -3.2, w=34)
        S.quad(tex("moon"), .3, 3.2 + (1 - ez(t, 3.7, 1.5)) * -2.0, -2.2, w=11.6, r=(0, 0, 14 * (1 - ez(t, 3.7, 1.8)) + drift(t, 4, 1)), shadow=(.5, -.6, 34, .5, -.8))
        wd = WF("1969", "hero", 9.9); P = curve([(-14, -5.5, .8), (-7.6, -3.2, .8), (-3.6, -.6, .9), (-1.0, -2.4, .2), (1.5, -.2, .9), (3.9, -2.2, .2), (7.6, 1.6, .8), (14, 5.6, .8)], 220); b = ez(t, 4.35, 1.25, e=GLIDE)
        def dg(i, n): u = SNAP((t - 3.86 - i * .085) / .85); return dict(dy=-(1 - u) * 5.5, rz=(1 - u) * (9 if i % 2 else -9), op=clamp((t - 3.80 - i * .085) / .16), blur=(1 - u) * 14)
        def only(*ii): return lambda i, n: dg(i, n) if i in ii else dict(op=0)
        yy = -3.55
        def sticker(f):      # digits as paper cutouts: a cream edge keeps them readable over the Moon
            S.word(wd, 0, yy, .26, fn=f, tint=CREAM, shadow=(.16, -.22, 16, .5))
            for q in range(12): S.word(wd, .115 * math.cos(q * math.pi / 6), yy + .115 * math.sin(q * math.pi / 6), .28, fn=f, tint=CREAM)
            S.word(wd, 0, yy, .3, fn=f, tint=INK)
        sticker(only(0, 2)); S.ribbon(tex("thread"), P, .30, b=b, shadow=(.14, -.18, 9, .45)); sticker(only(1, 3))
        S.quad(tex("spool"), mix(-9, -5.6, ez(t, 3.7, 1.6)), -9.2, 6.5, w=6.4, r=(0, 0, t * 9), shadow=(.4, -.5, 30, .4, -2)); S.quad(tex("lander"), mix(11, 3.0, ez(t, 4.0, 1.5)), 6.9, 1.2, w=3.7, r=(0, 0, 6 + drift(t, 7, 2)), shadow=(.45, -.5, 22, .4, -1))
    if go > .02:
        S.quad(tex("paper"), Pc[0], Pc[1], -34, w=260); S.quad(tex("blob"), Pc[0] + 2.4, Pc[1] - 3.5, -4, w=52, h=100, tint=(.05, .03, .01), op=.5)
        S.quad(tex("phone"), Pc[0], Pc[1], -1.0, w=40); S.quad(tex("photo"), Pc[0], Pc[1], -.8, w=36, blur=mix(9, 0, back) * (1 - clamp(dv)))
        S.word(WF("SMALLER THAN", "info", 30), Pc[0], Pc[1] + 27.2, .2, fn=rise(t, 7.75, 5, .02, .8), tint=CREAM); S.word(WF("ONE PHOTO", "hero", 31), Pc[0], Pc[1] - 36.6, .2, fn=rise(t, 8.05, 8, .03, .8), tint=CREAM)
        u = SNAP((t - 8.35) / .8); S.quad(tex("l3"), Pc[0] + 11.0, Pc[1] + 19.5 + (1 - u) * 6, 2.0, w=14, r=(0, 0, 7 + (1 - u) * 25), op=clamp((t - 8.35) / .15), shadow=(.7, -.9, 14, .5, -1))
        S.quad(tex("block"), 0, By, 0, w=6.57, r=(0, 0, 0), shadow=(.35, -.45, 26, .75, -.5)); S.quad(tex("glow"), 0, By, .02, w=13, tint=(.9, .12, .06), op=.42 * back * (1 - clamp(dv * 1.7)), blend=1)
        for j, (a, tm) in enumerate((("APOLLO'S ENTIRE", 5.80), ("PROGRAM", 6.40))): S.word(WF(a, "info", 8.3) if j == 0 else WF(a, "hero", 8.3), 0, By + (7.35 if j == 0 else 4.55), .4, fn=rise(t, tm - .1, 1.6, .024, .7, out=7.45), tint=CREAM, shadow=(.05, -.08, 12, .7))
        u = SNAP((t - 6.55) / .8); g = mix(1, 3.4, back) * (1 - .5 * clamp(dv)); S.quad(tex("l72"), mix(2.0, 5.2, back), By - mix(3.9, 6.4, back) - (1 - u) * 5, 1.2, w=4.5 * g, r=(0, 0, -7 - (1 - u) * 30), op=clamp((t - 6.55) / .15) * (1 - clamp(dv * 1.6 - .3)), shadow=(.25, -.32, 14, .5, -.5))
    S.fx = dict(scratch=.16, bloom=.03, edge=1)

def s3(S, t):
    """The real Apollo 11 source. Lines of code stretch into copper wire."""
    S.bg = hexc("#0a0d13"); inn = T23.inn(t); pan = T34.out(t); d = 18 * math.exp(3.1 * -inn); az = Track((9.4, -22), (11.0, -9), (12.2, 4))(t)
    S.camera(orbit(.1 + 36 * pan + drift(t, 1, .1), drift(t, 2, .12), 0, d, az, 3, Track((9.4, -4), (10.8, 0))(t) + drift(t, 3, .3), focus=d, ap=1.3))
    S.quad(tex("felt"), 14, 0, -14, w=90, tint=(.75, .8, 1), dof=False); S.quad(tex("glow"), 2, 1, -9, w=34, tint=hexc("#33425e"), op=.5, blend=1); S.quad(tex("block"), 0, 0, -10, w=175, tint=(.55, .62, .8), op=.42 * (1 - ez(t, 10.9, .8)))
    for i in range(22):
        y = (10.4 - i) * 1.22; m = 10.92 + abs(i - 10) * .026; u = ez(t, m, .62); hot = i == 8
        S.ribbon(tex("wire"), sag((-6, y, 0), (74, y * .55, 0), .3, 90), .20 + .05 * (i % 3), b=ez(t, m + .06, 1.25, .0, 1, GLIDE), shadow=(.1, -.16, 8, .5))
        lt = ez(t, 9.5 + i * .012, .5, .25, 1); hl = ez(t, 10.12, .5) if i == 8 else 0
        if hl: S.quad(S.white, -4.75, y + .02, -.05, w=9.9 * hl, h=1.02, anchor=(0, .5), tint=RED, op=(1 - u))
        S.quad(tex(f"code{i:02d}"), -4.55, y, 0, w=10.6, anchor=(0, .5), sx=1 + 5 * u, sy=1 - .86 * u, tint=CREAM, op=(1 - u) * lt * (1 if hot else .72))
    S.word(WF("CODE", "hero", 8.0), -.25, -2.9, 2.2, fn=rise(t, 10.62, 4, .035, .55, out=11.2), tint=CREAM, shadow=(.2, -.3, 24, .85))
    S.quad(tex("blob"), .5 + 36 * pan * .95, -1.4, 2.0, w=15, h=6.5, tint=(.01, .012, .02), op=.86 * ez(t, 11.05, .5)); S.word(WF("copper", "voice", 8.4), .5 + 36 * pan * .95, -1.4, 2.2, fn=focusin(t, 11.18, 3, .03, .5), tint=hexc("#f0835a"), shadow=(.2, -.3, 24, .85))
    S.fx = dict(scratch=.4, bloom=.08, edge=1)

R2 = 15.5
WIRE = curve([(-62, 1.8, 1.6), (-24, .9, 1.6), (-9, .2, 1.8), (-3.2, .05, 1.5), (0, 0, 0), (3.2, -.1, -1.5), (7.0, -.7, -.4), (10.6, -4.3, 1.6), (R2, -5.7, 2.0), (R2 + 4.8, -4.4, 1.6), (R2 + 9, -.6, .4), (R2 + 26, .3, .4), (R2 + 60, .3, .4)], 700); _cl = np.r_[0, np.cumsum(np.linalg.norm(np.diff(WIRE, axis=0), axis=1))]
def fx_(x): return float(np.interp(x, WIRE[:, 0], _cl) / _cl[-1])
def s4(S, t):
    """Through the ring is one. Around it is zero."""
    S.bg = tuple(.95 * c for c in PAPER); inn = T34.inn(t); out = T45.out(t); go = ez(t, 13.32, .98); cx = R2 * go + 36 * inn + 34 * out
    push = ez(t, 12.6, .9) - ez(t, 13.2, .9); az = Track((11.9, 10), (13.15, -6), (14.3, 8), (15.2, 14))(t)
    S.camera(orbit(cx + .2 + drift(t, 1, .1), .25 + drift(t, 2, .12), 0, 18 - 1.8 * push - .8 * ez(t, 14.0, .8), az, 2, drift(t, 3, .5) - 2.5 * push, focus=18 - 1.8 * push, ap=1.6))
    S.quad(tex("paper"), cx, 0, -26, w=95); 
    for i in range(9): S.quad(tex("ringB"), -10 + i * 7.4, 9.4 - (i % 2) * 1.2, -12, w=6.2, op=.9); S.quad(tex("ringA"), -7 + i * 7.4, -10.4 + (i % 2) * 1.4, -11, w=6.2, op=.9)
    for i in range(3): S.ribbon(tex("wireg"), sag((-60, 9.4 - i * 9.8, -11.5), (70, 9.2 - i * 9.8, -11.5), .5), .28)
    for ch, x, tm in (("1", 0, 12.76), ("0", R2, 14.0)): u = SNAP((t - tm) / .7); S.word(W(ch, "hero", 15.5), x + .15, -6.3 - (1 - u) * 6, -4.2, tint=RED, op=clamp((t - tm) / .14), blur=(1 - u) * 26, r=(0, 0, (1 - u) * -9))
    hx = Track((11.6, -58, GLIDE), (12.62, 0, SOFT), (13.30, 7.4, GLIDE), (14.35, R2 + 8, GLIDE), (15.3, R2 + 58, GLIDE))(t); h = fx_(hx); z0, z8 = fx_(0), fx_(8.2); T_ = tex("wire")
    for k in range(5): S.ribbon(T_, curve([(-64, (k - 2) * 4.6, 0), (-30, (k - 2) * 2.4, 1), (-17, (k - 2) * .6 + .5, 1.5), (-12, .35, 1.7)], 80), .24, op=1)
    S.ribbon(T_, WIRE, .46, a=z0, b=min(h, z8), shadow=(.3, -.5, 14, .35))
    for x, n, bob in ((0, "ringA", 5), (R2, "ringA", 6)): S.quad(tex(n), x + .05, drift(t, bob, .1), 0, w=9.0, r=(0, 0, drift(t, bob, 1.6)), shadow=(1.0, -1.3, 46, .42, -2.5))
    S.ribbon(T_, WIRE, .46, a=0, b=min(h, z0), shadow=(.12, -.3, 9, .5)); S.ribbon(T_, WIRE, .46, a=z8, b=h, shadow=(.4, -.7, 18, .35))
    for n, x, y, tm, a, w in (("through", .2, 7.0, 12.22, -4, 6.6), ("around", R2 + .4, 7.0, 13.50, 3, 6.0)): u = SNAP((t - tm) / .75); S.quad(tex(n), x + (1 - u) * 5, y + (1 - u) * 3, 1.5, w=w, r=(0, 0, a + (1 - u) * 24), op=clamp((t - tm) / .14), shadow=(.25, -.35, 14, .42, -.6))
    fg = cx * 1.35; S.quad(tex("ringB"), 13.5 - (fg - cx) * 1.0 + 3 * go, -8.6, 8.2, w=7.6, r=(0, 0, 20))
    S.fx = dict(scratch=.15, bloom=.03, edge=1)

def s5(S, t):
    """The workshop: etched women in deep rows, one thread running through every pair of hands."""
    S.bg = hexc("#0b0a0c"); inn = T45.inn(t); out = T56.out(t); go = ez(t, 16.52, 1.50); near = ez(t, 18.62, 1.25); X2 = 12.4; cx = X2 * go + 34 * inn; warm = hexc("#d9a266")
    S.camera(orbit(cx + drift(t, 1, .12), mix(.6, .2, go) + drift(t, 2, .1) - 22 * out + mix(0, -1.6, near), 0, mix(18.6, 12.4, near), Track((14.9, 13), (16.6, 2), (18.2, -7), (19.6, 1))(t), 2.5, Track((14.9, 3), (16.2, 0), (18.4, 0), (19.6, -4))(t) + drift(t, 3, .3), focus=mix(18.6, 12.6, near), ap=1.35))
    S.quad(tex("felt"), 8, 4, -34, w=140, tint=(1.15, .85, .62), dof=False)
    for i in range(9): S.quad(tex("glow"), -26 + i * 8.6, 10.5, -21, w=17, tint=warm, op=.30, blend=1)
    def bench(z, y, tint): S.quad(S.white, 8, y, z + .02, w=130, h=30, anchor=(.5, 0), tint=tint); S.quad(S.white, 8, y, z + .03, w=130, h=.10, anchor=(.5, 0), tint=warm, op=.5)
    for z, step, h, sh, x0, y0 in ((-17, 6.2, 9.4, .30, -28, -6.0), (-8.5, 9.2, 10.4, .55, -22.5, -6.4)):
        n = 9 if z < -10 else 6; hands = []
        for i in range(n):
            a = "weaver1" if (i + (z < -10)) % 2 else "weaver2"; x = x0 + i * step; b = drift(t, i * 3 + abs(z), .10, 4.5); S.quad(tex(a), x, y0 + 4.4 + b, z, h=h, tint=(sh * 1.05, sh * .95, sh * .82), r=(0, 0, drift(t, i + 5, .8, 5)), shadow=(.5, -.2, 20, .5, -.5)); hands.append((x + (-.7 if a == "weaver1" else .1), y0 + 4.4 + b + (.75 if a == "weaver1" else .15), z + .1))
        for p, q in zip(hands, hands[1:]): S.ribbon(tex("thread"), sag(p, q, .7, 30, .12, t), .15, tint=(sh * 1.5,) * 3)
        bench(z + .4, y0 + .6, tuple(c * sh for c in hexc("#2a1d16")))
        for i in range(int(130 / 2.3)): S.quad(tex("ringB"), -40 + i * 2.3, y0 + .9, z + .6, w=1.7, tint=(sh * 1.3,) * 3) if -34 < -40 + i * 2.3 < 36 else None
    for x, y, a in ((-3.6, 11.2, .5), (X2 + 3.4, 11.6, .5)): S.quad(tex("glow"), x, y - 6, -3, w=20, tint=warm, op=.34, blend=1)
    u = SNAP((t - 15.72) / .9); sw = math.exp(-1.7 * max(0, t - 15.9)) * math.cos(5.2 * max(0, t - 15.9)) * 7 * SOFT((t - 15.7) / .5); S.quad(tex("waltham"), 0, 9.9 + (1 - u) * 5, -.6, w=9.6, anchor=(.5, 0), r=(0, 0, -2 + sw), op=clamp((t - 15.72) / .12), shadow=(.4, -.6, 24, .6, -1))
    S.word(WF("EVERY SINGLE", "hero", 9.6), X2, 8.1, -2.4, fn=rise(t, 17.60, 3, .03, .55), tint=CREAM, shadow=(.1, -.16, 18, .7)); S.word(WF("BIT", "hero", 5.4), X2, 3.45, -2.4, fn=rise(t, 18.24, 4, .03, .55), tint=RED, shadow=(.1, -.16, 18, .7))
    b1, b2 = drift(t, 21, .08, 4), drift(t, 22, .08, 4.4); Y = -9.8
    S.quad(tex("weaver1"), -.1, Y + b1, 0, h=15.4, anchor=(.5, 1), r=(0, 0, drift(t, 23, .7, 5)), shadow=(.8, -.5, 50, .6, -1.5), tint=(1.0, .95, .86)); S.quad(tex("weaver2"), X2, Y + b2 - 1.9, .2, h=15.6, anchor=(.5, 1), r=(0, 0, drift(t, 24, .7, 5.3)), shadow=(.8, -.5, 50, .6, -1.5), tint=(1.0, .95, .86))
    h1, h2 = (-1.25, Y + b1 + 8.65, .3), (X2 - .3, Y + b2 + 5.8, .6); S.ribbon(tex("thread"), curve([(-24, -2.5, 1), (-9, -2.6, .8), (h1[0] - .6, h1[1] - .25, .4), h1]), .22, shadow=(.12, -.2, 9, .5)); S.ribbon(tex("thread"), sag(h1, h2, 1.5, 60, .22, t), .22, shadow=(.12, -.2, 9, .5), b=ez(t, 15.0, 1.9, .35, 1, GLIDE)); S.ribbon(tex("thread"), curve([h2, (X2 + 1.6, h2[1] + 1.2 + drift(t, 9, .3, 3), 1.8), (X2 + 5.5, h2[1] + .2, 2.4), (X2 + 24, h2[1] - 1, 3)]), .22, shadow=(.12, -.2, 9, .5))
    np_ = ez(t, 18.62, 1.25, e=GLIDE); S.quad(tex("needle"), mix(X2 + 9.0, X2 - 8.0, np_), mix(-7.0, -1.0, np_) - 22 * out * .6, 4.6, h=13, r=(0, 0, 63), op=clamp((t - 18.6) / .1), shadow=(.4, -.8, 24, .5, -2))
    for i, (x, y, s) in enumerate(((-6.8, -8.6, 5.4), (6.0, -9.8, 4.6), (19.5, -8.2, 6.2))): S.quad(tex("spool"), x, y, 7.4, w=s, r=(0, 0, i * 50 + t * 4), tint=(.42, .36, .30))
    S.fx = dict(scratch=.55, bloom=.09, edge=1)

def s6(S, t):
    """One wrong stitch. The delete key does nothing."""
    S.bg = tuple(.94 * c for c in PAPER); inn = T56.inn(t); out = T67.out(t); up = ez(t, 20.72, .95); y = -22 * inn - 24 * out
    S.camera(orbit(mix(0, .1, up) + drift(t, 1, .1), y + drift(t, 2, .1), 0, mix(19.5, 18, ez(t, 19.6, 1.6)), Track((19.3, -10), (20.8, 0), (22.6, 6))(t), 1, Track((19.3, 4), (20.7, -1.5), (22.5, 1))(t) + drift(t, 3, .3), focus=mix(18, 14.2, up), ap=1.7))
    S.quad(tex("grid"), 0, 0, -9, w=42); s = 3.35; bits = ((1, 0, 1, 1), (0, 1, 1, 0), (1, 1, 0, 1), (1, 0, 0, 1), (0, 1, 1, 0)); gy = -2.9 + 2.6 * up; soft = 9 * up
    for r in range(5):
        yr = gy + (1.6 - r) * 3.25; bad = r == 1; xs = [(c - 1.45) * s for c in range(4)]; pts = [(-30 + 3 * q, yr, .3) for q in range(7)] + [(xs[0] - s, yr, .3)]; loose = ez(t, 19.95, .9)
        for c, x in enumerate(xs):
            if bad and c == 2: pts += [(x - .95, yr - 1.25, .9), (x - .1, yr - 2.55 - .75 * loose, 1.0), (x + .95, yr - 1.35, .9)]
            elif bits[r][c]: pts += [(x - .85, yr + .04, .55), (x, yr, 0), (x + .85, yr - .04, -.55)]
            else: pts += [(x - 1.05, yr - 1.15, .6), (x, yr - 1.62, .7), (x + 1.05, yr - 1.15, .6)]
            pts.append((x + s / 2, yr, .3))
        P = curve(pts + [(xs[-1] + s / 2 + 3 * q, yr, .3) for q in range(1, 8)], 700); T_ = tex("thread") if bad else tex("wireg"); wd = .27 if bad else .20; back = np.zeros(len(P), bool)
        for c, x in enumerate(xs): back |= (P[:, 0] >= x) & (P[:, 0] <= x + s / 2) & bool(bits[r][c]) & (not (bad and c == 2))
        cut = np.flatnonzero(np.diff(back.astype(int))) + 1; runs = [(q[0], min(q[-1] + 2, len(P)), back[q[0]]) for q in np.split(np.arange(len(P)), cut)]
        for i0, i1, bk in runs: S.ribbon(T_, P[i0:i1], wd, shadow=(.1, -.16, 6, .35), blur=soft) if bk else None
        for c, x in enumerate(xs): S.quad(tex("ringB"), x, yr, 0, w=3.2, r=(0, 0, drift(t, r * 4 + c, 1.5, 6)), shadow=(.32, -.42, 18, .40, -.8), blur=soft)
        for i0, i1, bk in runs: S.ribbon(T_, P[i0:i1], wd, shadow=(.08, -.14, 6, .45), blur=soft) if not bk else None
    a = np.linspace(-.35, 2 * math.pi * 1.12 - .35, 120); bx, by = xs[2], gy + .6 * 3.25 - .8; circ = np.stack([bx + (2.25 + .16 * np.sin(a * 2.3) + a * .035) * np.cos(a + 1.9), by + (2.75 + .13 * np.cos(a * 1.7) + a * .03) * np.sin(a + 1.9), np.full(120, 1.0)], 1); S.ribbon(tex("thread"), circ, .20, b=ez(t, 20.05, .62, e=SOFT), op=1 - ez(t, 21.1, .4), shadow=(.06, -.1, 5, .4))
    o1 = 20.86; S.word(WF("ONE WRONG", "hero", 8.8), 0, 6.75, .6, fn=rise(t, 19.52, 3, .02, .55, out=o1), tint=INK); S.word(WF("stitch", "voice", 5.0), .1, 4.95, 1.2, fn=focusin(t, 19.88, 2, .025, .5, out=o1), tint=RED, shadow=(.05, -.08, 8, .3))
    S.quad(S.white, 0, 0, 1.6, w=60, h=70, tint=PAPER, op=.62 * up, dof=False); S.word(WF("A BUG YOU", "hero", 7.4), 0, 5.05, 3.0, fn=rise(t, 20.98, 3, .02, .55), tint=INK); S.word(WF("couldn't", "voice", 6.6), 0, 2.75, 3.2, fn=focusin(t, 21.22, 2, .02, .45), tint=RED, shadow=(.05, -.08, 8, .3))
    pr = ez(t, 21.66, .16, e=SOFT) - ez(t, 21.86, .34, e=SOFT) + ez(t, 22.10, .16, e=SOFT) - ez(t, 22.28, .3, e=SOFT); ky = mix(-19, -3.3, ez(t, 20.72, 1.0)); S.quad(tex("blob"), .4, ky - 2.1, 2.2, w=11.5, h=4.6, tint=(.03, .02, .01), op=.62 + .2 * pr); S.quad(tex("key"), 0, ky - .34 * pr, 4.0, w=8.3, sy=1 - .05 * pr, r=(0, 0, -3 + drift(t, 30, .6)))
    sx = np.linspace(0, 1, 90); scr = np.stack([-2.7 + 5.4 * sx, ky + .62 + .36 * np.sin(sx * 9.5) + .4 * sx - .34 * pr, np.full(90, 4.6)], 1); S.ribbon(tex("thread"), scr, .30, b=ez(t, 21.92, .46, e=SOFT), shadow=(.08, -.14, 6, .55))
    S.fx = dict(scratch=.15, bloom=.03, edge=1)

def keypad(S, t, x, y, z, w, r, p=1.):
    """The Apollo display and keyboard: lit digits, warning lamps, all attached to the panel in 3D."""
    k = w / 8.0; M = (rot(*r) * k, np.array([x, y, z])); f = tex("dsky"); S.quad(f, 0, 0, 0, w=8.0, M=M, shadow=(.9, -1.1, 60, .6, -2.2)); al = clamp((t - 24.36) / .1); off = ez(t, 26.60, .34); on = lambda i: ez(t, 27.34 + i * .10, .30)
    fl = 1 - .55 * SOFT(clamp((t - 26.2) / .12)) * (1 - SOFT(clamp((t - 26.34) / .14))) - .7 * SOFT(clamp((t - 26.46) / .08)) * (1 - SOFT(clamp((t - 26.54) / .06)))
    lit = lambda i: (1 - off) * fl + on(i); sy = lambda i: max(.04, (1 - off)) if on(i) <= .02 else on(i)
    S.quad(tex("el"), 1.92, 1.95, .17, w=2.75, M=M, tint=(.42, .80, .46), op=.95 * max(lit(0), .10)); S.quad(tex("glow"), 1.92, 1.95, .18, w=5.6, M=M, tint=(.05, .16, .07), op=.8 * lit(0), blend=1)
    alarm = SOFT((t - 24.62) / .2) * (1 - off); alt = int(47000 - 520 * max(0, t - 22) ** 1.2); alt2 = int(33500 - 900 * max(0, t - 27.4)); r1 = "p01202" if alarm > .5 else f"p{alt:05d}"; r1 = f"p{alt2:05d}" if t > 27 else r1
    rows = [("63", 2.33, 3.14, 0, .40), ("06" if alarm < .5 else "05", .83, 2.30, 1, .40), ("63" if alarm < .5 else "09", 2.33, 2.30, 2, .40), (r1, .66, 1.66, 3, .43), ("p01380" if t > 27 or alarm < .5 else "p00000", .66, 1.06, 4, .43), ("p02568" if t > 27 or alarm < .5 else "p00000", .66, .42, 5, .43)]
    for s, x0, y0, i, st in rows:
        for j, ch in enumerate(s):
            o = lit(i)
            if o < .02: continue
            hot = i == 3 and alarm > .5; c = (1.7, .20, .10) if hot else (.95, 1.5, 1.0); q = dict(M=M, h=.50, sy=sy(i), tint=c, op=o); S.quad(tex("d" + ch), x0 + j * st + .16, y0, .19, blur=16, **{**q, "op": o * .55}); S.quad(tex("d" + ch), x0 + j * st + .16, y0, .20, **q)
    pulse = .5 + .5 * math.cos(2 * math.pi * (t - 24.5) / .62)
    for cx, cy, o, c in ((-1.2, 3.62 - 2 * .555, al * (1 - ez(t, 27.9, .5)) * (.55 + .45 * pulse), (1.5, .50, .06)), (-1.2, 3.62 - 3 * .555, (ez(t, 26.62, .25)) * (1 - ez(t, 28.2, .5)), (1.5, .50, .06))):
        S.quad(S.white, cx, cy, .185, w=1.32, h=.47, M=M, tint=(2.6, 1.05, .12), op=min(1, o), blend=2) if o > .01 else None; S.quad(tex("glow"), cx, cy, .2, w=3.2, M=M, tint=c, op=o * .30, blend=1) if o > .01 else None
    return M

def s7(S, t):
    """Descent, alarm, restart, touchdown: one continuous take."""
    S.bg = hexc("#05070b"); inn = T67.inn(t); out = T89.out(t); a, b, c = ez(t, 23.98, .95), ez(t, 25.55, .95), ez(t, 27.78, .92); land = ez(t, 27.4, 1.45, e=Bez(.2, .1, .2, 1)); near = b - c
    kp = Track((23.98, (7.5, -17.5, 3)), (24.98, (.15, -3.0, 3)), (27.78, (.15, -3.0, 3)), (28.62, (-9, -22, 7)))(t); kr = Track((23.98, (24, -46, 26)), (25.02, (-5, 9, -2.5)), (26.5, (0, 2, 0)), (27.78, (0, 2, 0)), (28.62, (30, 44, -24)))(t); kr = tuple(v + drift(t, 40 + i, .7) for i, v in enumerate(kr)); K = 9.4
    tx, ty = kp[0] + 1.02 * K / 8, kp[1] + 1.55 * K / 8; shake = math.exp(-2.2 * max(0, t - 24.36)) * SOFT((t - 24.3) / .12) * math.sin(2 * math.pi * 4.2 * (t - 24.36)) * .22
    cx, cy = mix(0, tx, near), mix(.4, ty, near) - 24 * inn - 26 * out; S.camera(Cam(cx + drift(t, 1, .16) + shake, cy + drift(t, 2, .14) + shake * .6, mix(18, 3 + 12.2, near), 0, 0, Track((22.2, -9), (23.6, -4), (24.9, 2.5), (26.4, 0), (28.6, 0))(t) + drift(t, 3, .5) + shake * 5, focus=mix(mix(20.5, 15.2, a), 12.2, near) if c <= 0 else mix(12.2, 20.5, c), ap=1.35))
    S.quad(tex("stars"), 0, 6, -44, w=78, dof=False); S.quad(tex("glow"), 1, -2, -30, w=52, tint=hexc("#2b3a55"), op=.45, blend=1)
    lx, ly = mix(-.1, 0, land) + drift(t, 5, .25) * (1 - land), mix(Track((22.2, 6.5), (24.6, 1.6))(t), -4.55, land); lr = Track((22.2, 13), (24.4, -4), (27.4, -3), (28.7, 0))(t); o1 = 24.42
    S.word(WF("MINUTES BEFORE", "info", 11.4), 0, 10.3, -6.5, fn=rise(t, 22.72, 1, .018, .6, out=o1), tint=CREAM, shadow=(.05, -.06, 14, .6)); S.word(WF("TOUCHDOWN", "hero", 13.4), 0, 6.6, -6.5, fn=rise(t, 23.30, 3.4, .03, .7, out=o1 + .05), tint=CREAM, shadow=(.1, -.2, 26, .55))
    S.quad(tex("land2"), 1, -8.6, -16, w=40); S.quad(tex("groundf"), 0, -34.3, -8.1, w=40, tint=(.62, .62, .62)); S.quad(tex("land1"), -2, -8.9, -8, w=31)
    S.word(WF("1202", "hero", 11.6), .1 + .95 * near, 3.3, -3.4, fn=lambda i, n: (lambda u: dict(dy=-(1 - u) * 5, op=clamp((t - 24.72 - i * .05) / .12) * (1 - ez(t, 27.3, .5)), blur=(1 - u) * 20, rz=(1 - u) * -6))(SNAP((t - 24.72 - i * .05) / .65)), tint=(1.05 * RED[0] + .1, RED[1], RED[2]))
    S.word(WF("held.", "voice", 9.0), .1, 4.4, -5.2, fn=focusin(t, 27.98, 3, .03, .5), tint=CREAM, shadow=(.1, -.16, 22, .7))
    dz = ez(t, 28.0, 1.5, e=Bez(.1, .4, .2, 1)); S.quad(tex("blob"), lx + .3, -8.5, -3.2, w=mix(6, 11, land), h=1.7, tint=(0, 0, 0), op=.3 + .45 * land); S.quad(tex("glow"), lx - .1, ly - 4.6, -3.0, w=6.5, tint=(.9, .62, .40), op=.42 * (1 - ez(t, 28.1, .4)), blend=1)
    if t > 27.8:
        for i, s_ in enumerate((-1, 1, -1, 1)): S.quad(tex(f"dust{i % 3}"), s_ * mix(1, 5.2 + i, dz), -8.6 + mix(0, .9 + .3 * i, dz), -3.4 + (i > 1) * 1.9, w=mix(3, 9 + 1.6 * i, dz), op=.62 * SOFT((t - 28.0) / .35) * (1 - .45 * dz), flip=i % 2 == 1, tint=(.62, .60, .57))
    S.quad(tex("lander"), lx, ly, -2.6, w=9.6, r=(0, 0, lr), shadow=(.5, -.35, 40, .5, -.6)); S.quad(tex("land0"), .5, -11.0, 2.2, w=25); S.quad(tex("groundf"), 0, -30.8, 2.1, w=30)
    red = clamp((t - 24.33) / .12) * (1 - ez(t, 26.5, .35)); pul = red * (.35 + .65 * (.5 + .5 * math.cos(2 * math.pi * (t - 24.5) / .62)))
    for sx in (-1, 1): S.quad(tex("glow"), sx * 8.5, 2, 1, w=22, tint=(1, .07, .03), op=.50 * pul * (1 - .5 * near), blend=1)
    if 23.9 < t < 28.95: keypad(S, t, *kp, K, kr)
    for w, k, t0, t1, col in (("CHOKED", "hero", 26.60, 27.16, CREAM), ("RESTARTED", "hero", 27.28, 27.95, CREAM)): S.word(WF(w, k, 5.0 if w == "CHOKED" else 5.5), tx, ty - 5.1, 4.6, fn=rise(t, t0, 1.6, .02, .42, out=t1), tint=col, shadow=(.08, -.14, 18, .9))
    S.fx = dict(scratch=.55, bloom=.10, edge=1 - .4 * near, flash=.045 * pul, flash_col=(1, .05, .02), exposure=1 - .35 * SOFT((t - 26.6) / .3) * (1 - SOFT((t - 27.25) / .3)))

FT = [(x * .84, y * .84 - .3) for x, y in [(-2.0, -5.3), (1.7, -4.75), (-1.9, -3.75), (1.55, -3.15), (-1.7, -2.05), (1.5, -1.4), (-1.75, -.25), (1.9, .45), (-2.15, 1.6), (2.05, 2.3), (-2.15, 3.35), (1.75, 4.1)]]
def s9(S, t):
    """The footprint everyone remembers, and the thread."""
    S.bg = hexc("#15151a"); inn = T89.inn(t); el = Track((28.7, -46), (30.35, 0))(t); end = ez(t, 32.3, 2.0, e=GLIDE); d = mix(mix(19.5, 17.2, ez(t, 29.9, 2.7, e=GLIDE)), 19.6, end)
    S.camera(orbit(drift(t, 1, .12), .2 - 26 * inn + drift(t, 2, .12), 0, d, drift(t, 6, 1.4), el + drift(t, 7, 1.2), Track((28.8, -7), (30.4, 2.5), (32.4, -1.5), (34.4, 0))(t), focus=d, ap=1.2))
    for i in range(-1, 2):
        for j in range(-1, 3): S.quad(tex("ground"), i * 18.98, j * 24.6, -.1, w=19.0, flip=(i + j) % 2 != 0, dof=j < 1)
    for x, y, fl, r in ((3.6, 27.5, True, -4), (0, 0, False, 0)): S.quad(tex("footf"), x, y - .25, -.02, w=12.6, flip=fl, r=(0, 0, r))
    pd = Track((28.7, (3.2, 20.5)), (30.6, (6.6, 16.8)))(t); S.quad(tex("blob"), pd[0] - 1.6, pd[1] - 3.2, .2, w=13, h=15, tint=(0, 0, 0), op=.8); S.quad(tex("pad"), pd[0], pd[1], 2.6, h=17, r=(0, 0, 4))
    S.quad(tex("blob"), 0, 10.8, .4, w=26, sy=.5, tint=(0, 0, 0), op=.80 * ez(t, 29.4, .8)); S.quad(tex("blob"), 0, -9.7, .4, w=27, sy=.5, tint=(0, 0, 0), op=.92 * ez(t, 31.6, .8))
    o1 = 30.86; S.word(WF("EVERYONE REMEMBERS", "info", 9.2), 0, 7.75, .6, fn=rise(t, 29.22, 1, .016, .6, out=o1), tint=CREAM, shadow=(.05, -.07, 12, .8)); S.word(WF("the footprint", "voice", 8.6), 0, 6.05, .6, fn=focusin(t, 29.86, 1.9, .022, .6, out=o1), tint=CREAM, shadow=(.05, -.07, 12, .8))
    S.word(WF("ALMOST NO ONE", "hero", 8.8), 0, 6.95, .6, fn=rise(t, 31.0, 2, .02, .6), tint=CREAM, shadow=(.05, -.07, 14, .8)); S.word(WF("REMEMBERS", "info", 5.4), 0, 5.95, .6, fn=rise(t, 31.62, 1, .02, .6), tint=CREAM, shadow=(.05, -.07, 12, .8))
    T_ = tex("thread"); t0 = 30.72
    S.ribbon(T_, curve([(-10, -4.6, .7), (-6.4, -5.7, .5), (-3.6, -5.6, .25), (*FT[0], .05)]), .30, b=ez(t, t0, .7, e=SOFT), shadow=(.18, -.12, 6, .7))
    for i in range(len(FT) - 1):
        for q, dt_ in ((FT[i], 0), (FT[i + 1], .3)): S.quad(tex("blob"), q[0], q[1], .01, w=.95, h=.7, tint=(0, 0, 0), op=.85 * ez(t, t0 + .36 + i * .115 + dt_, .2)) if i % 2 == 0 else None
        if i % 2 == 0: P = sag((*FT[i], .12), (*FT[i + 1], .12), -.10, 24); S.ribbon(T_, P, .32, b=ez(t, t0 + .42 + i * .115, .42, e=SOFT), shadow=(.16, -.13, 5, .75))
        else: P = sag((*FT[i], .02), (*FT[i + 1], .02), 0, 24); S.ribbon(T_, P, .30, b=ez(t, t0 + .42 + i * .115, .42, e=SOFT), tint=(.32, .28, .28), op=.55)
    nd = ez(t, 31.55, 1.35); nx, ny = mix(8.5, 4.0, nd), mix(8.0, .3, nd); S.ribbon(T_, curve([(*FT[-1], .1), (2.7, 4.35, .5), (4.3, 4.45 + drift(t, 8, .1), .6), (nx + .15, ny + 3.55, .6)]), .28, b=ez(t, t0 + 1.62, .8, e=SOFT), shadow=(.2, -.16, 8, .7)); S.quad(tex("needle"), nx, ny, .5, h=9.4, r=(0, 0, mix(-24, -5, nd)), shadow=(.30, -.18, 9, .75))
    S.word(WF("the thread.", "voice", 9.2), 0, -7.75, .7, fn=focusin(t, 32.10, 2.4, .035, .65), tint=(RED[0] * 1.3, RED[1] * 1.5, RED[2] * 1.5), shadow=(.06, -.09, 14, .9))
    S.fx = dict(scratch=.45, bloom=.05, edge=1, exposure=1 - SOFT((t - 33.75) / .5))

SCENES = [(0, C12, s1), (C12, C23, s2), (C23, C34, s3), (C34, C45, s4), (C45, C56, s5), (C56, C67, s6), (C67, C89, s7), (C89, 99, s9)]
def scene(S, t):
    for a, b, f in SCENES:
        if t < b or b == SCENES[-1][1]: return f(S, t)

def main():
    global TS
    import argparse, subprocess, time
    p = argparse.ArgumentParser(); p.add_argument("--w", type=int, default=1080); p.add_argument("--a", type=float, default=0); p.add_argument("--b", type=float, default=DUR); p.add_argument("--out"); p.add_argument("--sheet"); p.add_argument("--n", type=int, default=12); p.add_argument("--sub", type=int, default=24); p.add_argument("--crf", type=int, default=12); o = p.parse_args()
    Wd, Hd = o.w, o.w * 16 // 9; TS = 1.0 if o.w >= 1000 else max(.3, o.w / 1080 * 1.25); S = Stage(Wd, Hd); fin = Finish(Wd, Hd); t0 = time.time()
    def frame(f): im, fx, n = render_frame(S, scene, f, FPS, max_sub=o.sub, step_px=2.6 if o.w >= 1000 else 5); return fin(im, f, **fx), n
    if o.sheet:
        T = []
        for t in np.linspace(o.a, o.b, o.n): im, n = frame(round(t * FPS)); im = cv2.cvtColor(im, 4); cv2.putText(im, f"{t:.2f}", (6, 20), 0, .55, (0, 255, 255), 1, 16); T.append(im)
        c = min(o.n, 6)
        while len(T) % c: T.append(np.zeros_like(T[0]))
        cv2.imwrite(o.sheet, np.vstack([np.hstack(T[i:i + c]) for i in range(0, len(T), c)])); print("sheet", round(time.time() - t0, 1), "s"); return
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{Wd}x{Hd}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", str(o.crf), "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-vf", "scale=out_color_matrix=bt709:out_range=tv", o.out], stdin=subprocess.PIPE); subs = []
    for f in range(round(o.a * FPS), round(o.b * FPS)):
        im, n = frame(f); subs.append(n); ff.stdin.write(im.tobytes())
        if f % 30 == 0: print(f, n, round(time.time() - t0, 1), flush=True)
    ff.stdin.close(); ff.wait(); print("done", len(subs), "frames, mean samples", round(float(np.mean(subs)), 1), round(time.time() - t0, 1), "s")
if __name__ == "__main__": main()
