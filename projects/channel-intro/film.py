"""Story Not Included: channel introduction, 9:16. Film time = voice time + 0.45 s. Every scene is a pure function of time.
The thread is the orange triangle of the logo, the missing part."""
import json
from kit import *

ORIENT = "9:16"; FPS = 30; DUR = 26.4
CUTS = [n / FPS for n in (150, 216, 269, 328, 491, 580, 639)]                                  # whole frames, so motion blur never mixes two scenes
INK, CREAM = INKS["ink"], INKS["cream"]
YEL, BLUE, NAVY, CRM, ORA, TEAL = "#f5b73c", "#2f67bf", "#12263f", "#fcebcb", "#ff5a1f", "#3f8f8c"
SH = (.22, -.32, 24, .42, -.5); HARD = (.16, -.2, 10, .38, -.3)
SPIN = Bez(.25, .1, .25, 1)

T1 = Through(CUTS[0], .95); T2 = Through(CUTS[1], 1.2); T3 = Through(CUTS[2], 1.2); T4 = Through(CUTS[3], 1.25); T5 = Through(CUTS[4], 1.5); T6 = Through(CUTS[5], 1.15); T7 = Through(CUTS[6], 1.2)
RUN = 20.                                                                                    # how far the camera travels across a matched cut

OBJ = dict(kettle=(961, 969, .5869, .6703, .3455, -14), typewriter=(1431, 867, .4616, .6298, .3026, 10), camera=(1092, 1208, .6397, .4594, .3397, 22), sewing=(1079, 1002, .513, .7834, .2994, -8), bulb=(1102, 1098, .5998, .6799, .2595, 0), shoe=(956, 524, .4854, .6193, .3368, 16))

def dots(color, n=26, cell=44, lo=.0, hi=.62):
    """Printed dots that grow towards one side, as on the box character's cardboard."""
    H_ = W_ = n * cell; y, x = np.mgrid[0:H_, 0:W_].astype("f4"); row = np.floor(y / cell); cx = ((x + (row % 2) * cell / 2) % cell) - cell / 2; cy = (y % cell) - cell / 2
    r = (lo + (hi - lo) * np.clip(y / H_ * 1.1 - .05, 0, 1)) * cell * .5; a = np.clip(r - np.hypot(cx, cy) + .5, 0, 1); a[r < 1] = 0
    return np.dstack([np.broadcast_to(rgb(color), (H_, W_, 3)), a]).astype("f4")

def build():
    for n, c, s in (("yellow", YEL, 3), ("cream", CRM, 5), ("blue", BLUE, 7), ("navy", NAVY, 9), ("teal", TEAL, 11)): paint(n, paper(c, seed=s, amount=.014), mark=True)
    paint("dots_y", dots("#e99a1e"), mark=True); paint("dots_b", dots("#2857a6"), mark=True); paint("dots_c", dots("#f3d9a4"), mark=True); paint("dots_n", dots("#1b3557"), mark=True)
    paint("glow", disc("#ffffff", 512, soft=.8), mark=True); paint("floor", disc("#000000", 512, soft=.35), pad=60, mark=True); paint("ring", disc("#ffffff", 1400), mark=True); paint("dash", disc("#ffffff", 128), pad=10, mark=True); paint("black", np.ones((96, 96, 4), "f4"), mark=True)
    image("open", "cut/bowl_white", scale=1, tint=(.30, .80, .76), contrast=.12, gain=1.04); image("lid", "cut/lid", pad=120, sat=.8, gain=1.06)
    image("b_white", "cut/bowl_white", scale=.75); image("b_yellow", "cut/bowl_yellow", sat=1.35, gain=1.12, tint=(1.04, 1, .82)); image("b_blue", "cut/bowl_blue", sat=1.2, gain=1.04); image("b_box", "cut/box_square", sat=.9, gain=1.08)
    image("party", "cut/party", pad=0, tint=(1.04, 1, .92), contrast=.06); image("dealer", "cut/dealer", pad=60, tint=(1.05, 1, .92), gain=1.06, contrast=.06)
    image("room", "cut/room", pad=0, gain=1.0, sat=.95, contrast=.04)
    for n in OBJ: image(n + "_hole", f"cut/{n}_hole", scale=.8); image(n + "_piece", f"cut/{n}_piece", scale=.8)
    for n in ("front", "three"):
        for k in ("body", "lip", "slip", "leg_l", "leg_r"): image(f"{n}_{k}", f"brand/{n}_{k}", scale=.8, pad=30)
    image("three_eyes", "brand/three_eyes", scale=.8, pad=30); image("part", "brand/part", pad=60); image("mark", "brand/mark_empty", pad=40)
    global LOGO; LOGO = json.load(open(os.path.join(ROOT, "assets", "brand", "logo.json")))
    for n in LOGO: image("logo_" + n, "brand/logo_" + n, scale=.8, pad=30)
    for n in OBJ: image(n, f"cut/{n}", scale=.8)
    a = cv2.imread(os.path.join(ROOT, "assets", "brand", "part.png"), -1)[..., 3].astype("f4") / 255; paint("gap", np.dstack([np.broadcast_to(rgb(CRM), a.shape + (3,)), a]), pad=60, mark=True)      # a triangular hole: the paper behind shows
    v = np.linspace(0, 1, 256, dtype="f4")[:, None]; v = v * v * (3 - 2 * v); paint("fade", np.dstack([np.ones((256, 8, 3), "f4"), np.repeat(v, 8, 1)]), mark=True)                              # darkness that grows downwards
    v = np.clip(np.linspace(0, 2.6, 512, dtype="f4"), 0, 1)[:, None]; v = v * v * (3 - 2 * v); paint("dusk", np.dstack([np.ones((512, 64, 3), "f4"), np.repeat(v, 64, 1)]), mark=True)
    label("missing", "Not included", "red"); label("year", "Sarasota, 1958")

# ---------- recurring players ----------
def floor(S, x, y, z, w, op=.4): S.quad(tex("floor"), x, y, z, w=w, h=w * .2, op=op)
def lid_on(S, x, y, w, lift=0., rz=0., sy=1., z=.1, **k):
    """The lid over the open bowl of width w, whose rim is at x, y. The photograph shows it tilted by about 6 degrees."""
    S.quad(tex("lid"), x, y + lift, z, w=w * 1.13, r=(0, 0, 5.6 + rz), anchor=(.552, .53), sy=sy, **k)
def tri(S, x, y, z, w, rz=0, op=1, shadow=HARD, **k): S.quad(tex("part"), x, y, z, w=w, r=(0, 0, rz), op=op, shadow=shadow, **k)
CANVAS = dict(front=(1146, 1344, .515, .957, ((.402, .745), (.588, .745))), three=(1086, 1344, .447, .957, ((.40, .74), (.615, .745))))
def box(S, x, y, z, w, kind="front", slip=0., slip_r=0., step=(0., 0.), lift=(0., 0.), rz=0., sy=1., flip=False, look=False, bob=0., shadow=True, op_slip=1.):
    """The channel's box character, standing with its feet at x, y. slip: how far the paper has risen. step, lift: angle and height of each leg."""
    cw, ch, ax, ay, hips = CANVAS[kind]; u = w / cw; sx = 1 / math.sqrt(sy); a = math.radians(rz); f = -1 if flip else 1
    def at(px, py):                                                                          # a point of the drawing, in the world
        dx, dy = (px - ax) * cw * u * sx * f, (ay - py) * ch * u * sy; return x + dx * math.cos(a) - dy * math.sin(a), y + dx * math.sin(a) + dy * math.cos(a)
    def put(n, px=ax, py=ay, dx=0., dy=0., r=0., fl=flip, **k): X, Y = at(px, py); S.quad(tex(f"{kind}_{n}"), X + dx, Y + dy, z, w=w, sx=sx, sy=sy, r=(0, 0, rz + r), anchor=(1 - px if fl else px, py), flip=fl, **k)
    sh = dict(shadow=(.2, -.14, 16, .34, -.3)) if shadow else {}
    for k, (hx, hy), st, li in zip(("leg_l", "leg_r"), hips, step, lift): put(k, hx, hy, dy=li, r=st * f)
    put("body", dy=bob, **sh)
    if op_slip > 0: put("slip", dx=slip * .26 * f, dy=bob + slip, r=slip_r, op=op_slip); put("lip", dy=bob)
    if look: X, Y = at(.396, .392); S.quad(tex(f"{kind}_eyes"), X, Y + bob, z, w=w, sx=sx, sy=sy, r=(0, 0, rz), anchor=(.396, .392))
def puff(S, t, t0, x, y, r0, r1, n=9, a0=20, a1=160, col=INK, wd=.13):
    """Short strokes that shoot outwards: air, or the knock of a landing."""
    if not t0 - .05 < t < t0 + .8: return
    for i in range(n):
        a = math.radians(mix(a0, a1, i / max(1, n - 1))); far = r0 + (r1 - r0) * (1 + .22 * (i % 2)); u = ez(t, t0 + .015 * (i % 3), .42, e=SPIN); v = ez(t, t0 + .10 + .02 * (i % 2), .46, e=SOFT); ra, rb = mix(r0, far, v), mix(r0, far, u); c, s = math.cos(a), math.sin(a)
        if rb - ra > .02: S.quad(tex("dash"), x + c * (ra + rb) / 2, y + s * (ra + rb) / 2, 1, w=rb - ra + wd, h=wd, r=(0, 0, math.degrees(a)), tint=hexc(col), op=1 - ez(t, t0 + .28, .32))
# ---------- 1: one bowl, one lid, one burp ----------
BX, BY, BW = 0., -3.3, 7.6                                                                    # the bowl: its foot stands at BY - 3
LX = 11.5                                                                                     # the lid waits one screen to the right
def s1(S, t):
    go = ez(t, 1.42, 1.0) - ez(t, 2.62, .86)                                                  # to the lid and back with it
    out = T1.out(t) / T1.k; hit, burp = 3.5, 4.33
    S.camera(Cam(LX * go + drift(t, 1, .12), .25 * go + drift(t, 2, .1) + .25 * ez(t, 3.5, .5), zoom(13.2, 18, ez(t, -.55, 1.5)) - .8 * ez(t, 2.9, 1.5) + .5 * ez(t, 4.3, .5), 0, 0, Track((-.6, -5), (1.0, 0), (1.5, 0), (2.0, 1.5), (3.4, 0))(t), focus=0, ap=.4))
    backdrop(S, "yellow", -10, 20, travel=LX + 3); [S.quad(tex("dots_y"), -8 + 15 * i, -5, -9.8, w=17, h=19) for i in range(4)]
    bg = ez(t, burp - .05, .75, e=SPIN); S.quad(tex("ring"), BX, BY + 2.4, -9, w=.1 + 52 * bg, tint=hexc(CRM), op=clamp(bg * 12))                 # the air blows a new colour across the wall
    # type
    line(S, t, "One", "hero", 4.2, -2.6, 6.1, -4, .40, on="light", out=2.1); line(S, t, "bowl", "hero", 9.4, 0, 1.55, -4, .62, on="light", out=2.1)
    line(S, t, "One", "hero", 4.2, LX - 1.1, 6.1, -4, 1.52, on="light", out=2.72); line(S, t, "lid", "hero", 5.5, LX - .45, 1.25, -4, 1.72, on="light", out=2.76)
    line(S, t, "One", "info", 3.1, 0, 7.55, -3, 3.08, on="light", out=4.7); line(S, t, "burp", "hero", 10.4, 0, 1.75 + .45 * (ez(t, burp - .06, .16) - .5 * ez(t, burp + .1, .4)), -3, 3.78, on="light", key=True)
    # the bowl lands at .62, gives a little under the lid and swells with the burp
    fall = ez(t, -.35, .95, 1, 0, Bez(.5, 0, .8, .9)); y = BY + 9.5 * fall
    sq = 1 - .10 * (ez(t, .56, .12) - ez(t, .68, .42)) - .07 * (ez(t, hit - .04, .14) - ez(t, hit + .16, .4)) - .16 * (ez(t, 4.02, .3) - ez(t, burp, .13)) + .11 * (ez(t, burp, .13) - ez(t, burp + .13, .5))
    puff(S, t, .60, BX, BY - 3.1, 3.4, 5.2, 8, 8, 172, wd=.11); foot = y - 3.32; floor(S, BX + .3, BY - 3.25, -.4, 8.2 * (1 - .35 * fall), .42 * (1 - .8 * fall)); S.quad(tex("open"), BX, foot, 0, w=BW, sy=sq, sx=1 / math.sqrt(sq), anchor=(.5, 1), shadow=(.5, -.1, 34, .3, -1.2), r=(0, 0, 9 * fall))
    rim = foot + 6.64 * .81 * sq
    # the lid: drops in, turns lazily, flies back with the camera and is pressed on
    fly = ez(t, 2.62, .88); inn = ez(t, 1.36, .82); lx = mix(LX, BX, fly); wob = drift(t, 5, 5, 2.2) * (1 - fly)
    ly = mix(-3.0 + 7.5 * (1 - inn), rim, fly) + 3.0 * math.sin(math.pi * fly)
    pop = .85 * (ez(t, burp, .16) - ez(t, burp + .14, .42)); open_ = 11 * (ez(t, burp, .14) - ez(t, burp + .16, .45))
    big = 1 + .16 * (1 - fly)
    if t > .9:
        w = BW * big; floor(S, LX, -6.4, -.4, 8.6, .32 * inn * (1 - fly))
        if out > 0: w, lx, ly = zoom(BW, 62, clamp(out)), mix(BX, 0, clamp(out)), mix(rim, 0, clamp(out)) + 3.4 * math.sin(math.pi * clamp(out)) * (1 - out)
        lid_on(S, lx, ly, w, lift=pop, rz=-16 * (1 - inn) + wob - 8 * math.sin(math.pi * fly) - open_, sy=1 + .35 * (1 - fly) * inn, z=.1, shadow=(.12, -.3, 20, .34 * (1 - clamp(out)), -.05), blur=16 * clamp(out))
    puff(S, t, burp, BX - 3.7, rim + .4, .7, 3.3, 6, 95, 190, col=INKS["red"], wd=.17); puff(S, t, burp + .03, BX + 3.7, rim + .4, .7, 2.9, 5, -10, 80, col=INKS["red"], wd=.17)

# ---------- 2: story not included ----------
def s2(S, t):
    inn = T1.inn(t) / (1 - T1.k); up = 22 * T2.out(t); land = 5.42
    S.camera(Cam(drift(t, 3, .1), up + drift(t, 4, .1), 17.2 + .8 * ez(t, 4.6, 1.6) - .7 * ez(t, 5.9, 1.4, e=GLIDE), 0, 0, Track((4.6, -3.5), (6.1, 0), (7.6, 1.5))(t), focus=0, ap=.35))
    S.quad(tex("blue"), 0, 9, -10, w=26, h=62); S.quad(tex("dots_b"), 0, -7, -9.8, w=22, h=22); S.quad(tex("glow"), 0, -1, -9, w=22, tint=hexc("#7fb0ff"), op=.22, blend=1)
    line(S, t, "Story", "hero", 9.8, 0, 5.0, -4, 5.18)
    drop = ez(t, 4.72, .72, 1, 0, Bez(.45, 0, .75, .95)); sq = 1 - .13 * (ez(t, land - .04, .12) - ez(t, land + .1, .42)) + .05 * (ez(t, 6.3, .16) - ez(t, 6.5, .4)); y = -8.0 + 13 * drop
    slip = .5 * ez(t, 5.5, .4, e=SNAP) - .5 * ez(t, 6.05, .25) + 27 * ez(t, 6.28, 1.05, e=Bez(.5, 0, .75, .6))                                    # the paper peeps out, ducks, and is gone
    floor(S, .1, -7.95, -.4, 8.2 * (1 - .4 * drop), .5 * (1 - .9 * drop)); puff(S, t, land, 0, -7.9, 3.7, 5.3, 8, 6, 174, col=CREAM, wd=.11)
    lean = drift(t, 7, 1.3, 2.4) + 2.2 * (ez(t, 5.72, .1) - ez(t, 5.84, .5)); box(S, 0, y, 0, 9.6, slip=slip, slip_r=-10 * ez(t, 6.3, .7) , rz=lean, sy=sq)
    s = ez(t, 5.57, .3, e=Bez(.5, 0, .8, .7)); S.quad(tex("missing"), .1, -4.55, 1.2 + 6 * (1 - s), w=9.3, r=(0, 0, 5 + 14 * (1 - s) + lean), op=ez(t, 5.55, .14), shadow=(.2, -.28, 12, .45 * s, -.5))
    if inn < -.001: S.quad(tex("lid"), 0, 34 * (-1 - inn), 2, w=70, r=(0, 0, 5.6), anchor=(.552, .53), blur=16)                                                                       # the lid leaves the lens

# ---------- 3: you know what it looked like ----------
def s3(S, t):
    up, go = 22 * T2.inn(t), RUN * T3.out(t); f = ez(t, 7.72, .62)
    S.camera(Cam(go + drift(t, 5, .12), up + drift(t, 6, .1), 19.2 - 1.4 * ez(t, 7.3, 1.8), 0, 0, Track((6.6, -2), (8.0, 0))(t), focus=mix(13.2, .2, f), ap=mix(1.5, .42, f)))
    S.quad(tex("navy"), 4, -8, -10, w=66, h=64); [S.quad(tex("dots_n"), -4 + 18 * i, -7.5, -9.8, w=18, h=20) for i in range(3)]; S.quad(tex("glow"), 0, -1, -9, w=24, tint=hexc("#6f9fe0"), op=.25, blend=1)
    line(S, t, "You know what it", "info", 8.4, 0, 7.6, -3, 7.36); line(S, t, "looked like", "hero", 10.4, 0, 5.05, -3, 7.60)
    set_ = lambda d: ez(t, 6.85 + d, .8, 1, 0) * 1.2
    for n, x, y, z, w, d, r in (("b_box", 2.7, -4.6, -2.6, 6.6, 0, 0), ("b_yellow", -2.7, -4.9, -1.2, 6.9, .1, 0), ("b_blue", 2.0, -6.1, .4, 6.0, .2, 0), ("b_white", -2.5, -7.1, 1.8, 4.3, .3, 0)):
        yy = y - 2.4 * set_(d); hh = w * tex(n).ch / tex(n).cw; floor(S, x + .3, yy + .15, z - .2, w * 1.0, .55); S.quad(tex(n), x, yy, z, w=w, anchor=(.5, 1), shadow=(.5, -.05, 30, .35, -.8))

# ---------- 4: you may still have the lid ----------
def s4(S, t):
    inn, o = RUN * T3.inn(t), T4.out(t); rest = 1 - ez(t, 8.7, 1.5, e=SPIN); w_ = math.sin((t - 8.9) * 15.5) * rest                       # like a dropped coin, slower and flatter
    S.camera(Cam(inn + drift(t, 8, .1), drift(t, 9, .1) + .2, 18 - 1.5 * ez(t, 8.8, 2.1, e=GLIDE), 0, 0, 74 * o, focus=0, ap=.4))
    S.quad(tex("yellow"), 0, 0, -10, w=86, h=60); [S.quad(tex("dots_y"), -18 + 18 * i, -8, -9.8, w=18, h=20) for i in range(3)]
    line(S, t, "You may still have", "info", 9.0, 0, 7.05, -3, 9.14, on="light"); line(S, t, "the lid", "hero", 9.4, 0, 3.2, -3, 9.66, on="light")
    fall = ez(t, 8.35, .75, 1, 0, Bez(.45, 0, .8, .9)); floor(S, .3, -5.05, -.6, 11.5, .5 * (1 - fall))
    lid_on(S, 0, -3.1 + 7 * fall + .28 * rest * abs(w_), 8.7, rz=11 * w_ + drift(t, 3, .8, 3), sy=1 + .42 * w_ * rest, shadow=(.2, -1.0, 26, .32, -.4))
    puff(S, t, 9.02, 0, -4.3, 4.9, 6.2, 8, 0, 180, wd=.1)

# ---------- 5: the seller, and the room (one continuous scene) ----------
PW, PX, PY = 13.4, -1.55, -.6; PH = PW * 392 / 596                                            # the print of 1958
def party(S, t, fall):
    """The photograph as a print. The dealer comes forward, everybody else steps back into the dark."""
    who = ez(t, 11.62, .75); hy = PY - PH / 2; rx = 96 * fall; y = hy - 9.5 * fall ** 2
    q = dict(anchor=(.5, 1), r=(rx, 0, -1.6))
    S.quad(tex("cream"), PX, y - .28, 0, w=PW + .56, h=PH + .56, shadow=(.3, -.5, 34, .55, -.8), **q); S.quad(tex("party"), PX, y, .02, w=PW, **q); S.quad(tex("black"), PX, y, .03, w=PW, h=PH, tint=hexc("#0b1626"), op=.70 * who, **q)
    return who
def s5(S, t):
    fall = ez(t, 13.5, .9, e=Bez(.55, 0, .55, 1)); push = T5.out(t) / T5.k; inn = T4.inn(t); room = t > 13.3; dark = 1 - ez(t, 13.35, .6)
    who = ez(t, 11.62, .75); near = ez(t, 14.2, 1.9, e=GLIDE); aim = ez(t, 14.9, 1.3)
    hx, hy, hz = HOLE; d = zoom(18 - 1.6 * ez(t, 11.55, 1.3) + 1.6 * ez(t, 13.3, 1.0) - 4.3 * near - hz, .40, clamp(push)); ax = mix(drift(t, 11, .12) + .5 * ez(t, 11.5, 1.2) - .5 * ez(t, 13.3, 1), hx, SOFT(clamp(push * 1.35))); ay = mix(drift(t, 12, .1), hy, SOFT(clamp(push * 1.35)))
    ax += .5 * near * (1 - clamp(push * 1.35))
    S.cam_x = ax * (1 - clamp(push)); S.camera(Cam(ax, ay, d + hz, 0, 0, 74 * inn + Track((11.4, 0), (12.8, 1.2), (14.2, 0))(t), focus=mix(0, hz, ez(t, 13.5, .9)), ap=.42 * (1 - clamp(push))))
    if room: living(S, t, push)
    if dark > 0: backdrop(S, "navy", -5.9 if room else -10, 20, extra=2.4, op=dark); S.quad(tex("dots_n"), 0, -6, -9.8, w=24, h=24, op=1 - ez(t, 12.7, .6)) if not room else None; S.quad(tex("glow"), 0, 0, -5.8, w=22, tint=hexc("#6f9fe0"), op=.22 * dark, blend=1)       # the night around the print lifts and the room was there all along
    if fall < .999:
        party(S, t, fall)
        if 11.3 < t < 13.9: line(S, t, "who", "hero", 6.4, -.1, 3.75, .3, 11.5, key=True, out=13.2)
        k = who * (1 - fall); w = PW * 145 / 596; cx = PX + (297 + 72.5 - 2 - 298) / 596 * PW; foot = PY - PH / 2 + (398 - 276) / 392 * PH; g = 1 + .56 * who
        if fall < .999: S.quad(tex("dealer"), cx + (.35 * who) - .1, mix(foot, foot - 1.0, who) - 13 * fall ** 2, .05 + 1.4 * who, w=w * g, r=(0, 0, -1.6 + 1.6 * who - 14 * fall), anchor=(.5, 1), shadow=(.3, -.25, 22, .55 * who, -.6))
        if fall < .999: S.quad(tex("year"), -1.75, 2.75 - 13 * fall ** 2, 1.0, w=3.9 * ez(t, 11.75, .5, .6, 1), r=(0, 0, 4), op=ez(t, 11.75, .3), shadow=(.2, -.28, 12, .42, -.5))
        S.quad(tex("fade"), -1.35, -.8, 1.6, w=12.1, h=3.75, r=(0, 0, -1.6), anchor=(.5, 0), tint=hexc("#0b1626"), op=.94 * ez(t, 11.85, .6) * (1 - ez(t, 13.5, .3)))                    # dusk over the lower part of the print, so the words read
        line(S, t, "sold it to", "info", 5.0, .45, -2.95, 2.4, 11.86, out=13.38); line(S, t, "your mother?", "voice", 7.0, .45, -4.2, 2.4, 12.0, out=13.44)

RZ, RW = -6., 17.4; RH = RW * 2421 / 1379; RYC = -.4                                          # the living room photograph
def on_room(u, v): return (u - .5) * RW, RYC + (.5 - v) * RH
BOWL_W = 3.1; bx, by = on_room(.475, .583); HB = BOWL_W * 841 / 1083; HOLE = (bx + .42, by + HB * .40, RZ + .3)
def living(S, t, push=0.):
    on = ez(t, 14.42, .16); S.quad(tex("room"), 0, RYC, RZ, w=RW)
    dim = .62 - .62 * on; S.quad(tex("black"), 0, RYC, RZ + .01, w=RW, h=RH, tint=hexc("#081528"), op=dim); lx, ly = on_room(.715, .40)
    S.quad(tex("glow"), lx, ly, RZ + .02, w=11, tint=hexc("#ffc56a"), op=.50 * on, blend=1); S.quad(tex("glow"), lx, ly - .1, RZ + .03, w=4.6, tint=hexc("#fff0c8"), op=.42 * on, blend=1)
    # the bowl stands on the family's side table; late, a triangle comes out of it
    cut = ez(t, 15.12, .16); s = tex("b_yellow"); shade = mix(.5, 1., on); floor(S, bx + .1, by + .04, RZ + .1, BOWL_W * 1.0, .7)
    S.quad(s, bx, by, RZ + .2, w=BOWL_W, anchor=(.5 + .055, 1), tint=(shade, shade, shade * .96), shadow=(.25, -.02, 16, .45, -.05)); hx, hy, hz = HOLE
    if cut > 0: S.quad(tex("gap"), hx, hy, hz, w=1.02 * mix(.9, 1, cut), op=cut)
    if cut > 0: v = ez(t, 15.14, .9, e=Bez(.4, 0, .4, 1)); g = ez(t, 15.3, .8, e=Bez(.5, 0, 1, .6)); tri(S, hx + 1.1 * v, hy + 1.2 * math.sin(math.pi * min(1, v * .62)) - 9 * g ** 2, hz + .6 + 3.2 * v, 1.02, rz=-150 * v - 60 * g, op=1 if g < .99 else 0)
    c = S.cam_x if hasattr(S, "cam_x") else 0.; dk = .66 * ez(t, 13.9, .7) * (1 - ez(t, 16.0, .4)); S.quad(tex("dusk"), 0, 1.0, -2.2, w=26, h=14.5, r=(0, 0, 180), anchor=(.5, 0), tint=hexc("#0a1a2c"), op=dk)      # evening above, so the words read
    line(S, t, "and why in a", "voice", 6.4, c, 5.25, -1.5, 13.84, out=16.05); line(S, t, "living room?", "hero", 8.0, c, 3.55, -1.5, 14.36, out=16.05)

# ---------- 6: every ordinary thing has a missing part ----------
GRID = (("kettle", -2.65, 2.75, -.8, 5.0, 0), ("typewriter", 2.35, 3.0, -1.6, 5.9, .13), ("camera", 2.75, -1.55, -.4, 4.7, .26), ("sewing", -2.6, -2.0, -1.0, 5.3, .39), ("bulb", 2.6, -6.55, .2, 4.9, .52), ("shoe", -2.45, -6.25, .4, 5.3, .65))
def s6(S, t):
    d = zoom(18, 42, -T5.inn(t) / (1 - T5.k)); go = RUN * T6.out(t); pull = ez(t, 18.05, .5)
    S.camera(Cam(go + drift(t, 13, .12), drift(t, 14, .1), d - .9 * ez(t, 16.9, 1.6, e=GLIDE) + .5 * ez(t, 18.3, .8), 0, 0, Track((15.8, -6), (17.4, 0), (18.4, 1))(t), focus=0, ap=.3))
    S.quad(tex("cream"), 4, 0, -10, w=80, h=74); [S.quad(tex("dots_c"), -4 + 18 * i, -8, -9.8, w=18, h=22) for i in range(3)]
    line(S, t, "Every", "info", 2.4, 0, 7.65, -2, 16.4, on="light", out=17.58); line(S, t, "ordinary thing", "hero", 9.6, 0, 5.9, -2, 16.48, on="light", out=17.62)
    line(S, t, "has a", "info", 2.4, 0, 7.65, -2, 17.76, on="light", out=19.0); line(S, t, "missing part", "hero", 9.0, 0, 5.9, -2, 17.96, on="light", key=True, out=19.02)
    cx, cy, tz = 0., -1.9, 2.6; lead = ez(t, 18.98, .46); ra, rb, rc, rd = lead7(t)
    for i, (n, x, y, z, w, dl) in enumerate(GRID):
        W_, H_, px, py, pw, rot_ = OBJ[n]; t0 = 16.02 + dl; t1 = 18.06 + .035 * i; u = ez(t, t0, .62, e=SNAP); h = w * H_ / W_; yy = y - 3.4 * (1 - u); r = (1 - u) * (14 if i % 2 else -14) + drift(t, 20 + i, .9, 5) + (3 if i % 2 else -3) * (ez(t, t1, .1) - ez(t, t1 + .1, .4))
        if u <= 0: continue
        S.quad(tex(n + "_hole" if t > t1 else n), x, yy, z, w=w, r=(0, 0, r), op=clamp(u * 3), shadow=SH)
        if t <= t1: continue
        a = math.radians(r); dx, dy = (px - .5) * w, (.5 - py) * h; qx, qy = x + dx * math.cos(a) - dy * math.sin(a), yy + dx * math.sin(a) + dy * math.cos(a)
        v = ez(t, t1, .86); lift = math.sin(math.pi * v); X, Y, Z = mix(qx, cx, v) + (1.1 if x > 0 else -1.1) * lift, mix(qy, cy, v) + .9 * lift, mix(z + .02, tz, v); c = ez(t, t1 + .02, .24)
        if v >= .999 and i: continue                                                         # six have become one
        if c < .999: S.quad(tex(n + "_piece"), X, Y, Z, w=mix(pw * w * 1.004, 3.0, v), r=(0, 0, r * (1 - v)), op=1 - c, shadow=(.14 * v, -.2 * v, 10, .4 * min(1, v * 4), -.3))
        if c > 0: k = lead if i == 0 else 0; tri(S, mix(X, go + ra, k) - .7 * math.sin(math.pi * clamp(k * 1.4)) * (1 - k), mix(Y, rb, k), mix(Z, 1.5, k) + .01, mix(mix(OBJ_W(n, w), 3.6, v), rd, k), rz=mix(mix(rot_ + r, 0, v), rc, k), op=c)
    puff(S, t, 18.88, cx, cy, 2.1, 3.7, 12, 0, 330, col=ORA, wd=.14)
def OBJ_W(n, w):                                                                              # width of the unturned triangle that was cut out of an object
    return dict(kettle=.34, typewriter=.30, camera=.33, sewing=.30, bulb=.27, shoe=.33)[n] * w * 825 / 861

# ---------- 7: we go and find it ----------
BEAT = .2185                                                                                 # half a beat of the music: every step lands on it
def lead7(t): return 3.4 + .22 * math.sin((t - 19.3) * 3.1), .35 + .5 * math.sin((t - 19.3) * 2 * math.pi / (4 * BEAT)), 8 * math.sin((t - 19.3) * 5), 2.4                      # the triangle ahead of the camera: x, y, turn, width
def s7(S, t):
    inn, go = RUN * T6.inn(t), RUN * T7.out(t); cam = inn + go + 5.2 * (t - 20.2)
    S.camera(Cam(cam + drift(t, 15, .08), drift(t, 16, .1), 18, 0, 0, Track((18.8, 2), (20.0, 0), (21.6, -1.5))(t), focus=0, ap=.45))
    S.quad(tex("blue"), 0, 0, -10, w=150, h=52); [S.quad(tex("dots_b"), -45 + 18 * i, -8, -9.8, w=18, h=22) for i in range(7)]
    for n, x, y, z, w in (("typewriter", -8, .4, -7, 6.5), ("b_yellow", 2.5, .8, -7.5, 5.0), ("kettle", 11, .8, -7, 6.0), ("sewing", 21, .6, -7.4, 6.4), ("camera", -17, .7, -7.2, 5.6), ("b_blue", 31, .8, -7.5, 5.0)): S.quad(tex(n), x, y, z, w=w, op=.62, tint=hexc("#8db6ea"), sat=.2, blur=4)
    x0 = cam - 1.95 + 7. * T6.inn(t) - 5.5 * T7.out(t); ph = ((t - 19.32) / BEAT + .5) * math.pi; s = math.sin(ph); hop = abs(math.cos(ph)); y0 = -7.0
    floor(S, x0 + .1, y0 - .05, -.4, 6.6, .5)
    box(S, x0, y0 + .10 * hop, 0, 7.2, kind="three", flip=True, look=True, step=(20 * s, -20 * s), lift=(.36 * max(0., math.cos(ph)), .36 * max(0., -math.cos(ph))), bob=.30 * hop, rz=-3.5 + 2.6 * math.cos(ph), slip=.12 * hop)
    a, b, c, d = lead7(t); tri(S, cam + a, b, 1.5, d, rz=c, shadow=SH)
    for i in range(4): q = (t * 3.1 + i * .25) % 1; S.quad(tex("dash"), cam + a - 1.7 - 1.5 * q, b - .75 + .5 * i, 1.4, w=1.2 * (1 - q) + .1, h=.11, tint=hexc(CREAM), op=.85 * math.sin(math.pi * q))
    line(S, t, "We go and", "info", 5.2, cam - .3 * go, 7.5, -2, 19.46, out=20.85); line(S, t, "find it", "hero", 8.8, cam - .3 * go, 3.85, -2, 19.8, out=20.9)
    for n, x in (("b_yellow", -6.0), ("b_blue", 7.6)): S.quad(tex(n), x, -7.0, 8.0, w=6.0, blur=20)                                                                              # out of focus in front of the lens

# ---------- 8: this is Story Not Included ----------
FW = 9.75; UU = FW / 2657; FX, FY = 0., -2.3                                                  # the finished logo: width, scale of its drawing, centre
MW = 5.6                                                                                      # the box character on top
def at_logo(px, py): cx, cy = 672 + 2657 / 2, 590 + 1297 / 2; return FX + (px - cx) * UU, FY - (py - cy) * UU
def s8(S, t):
    inn = RUN * T7.inn(t); click, back = 21.95, ez(t, 22.22, .80); cy = -2.0 + 2.0 * ez(t, 23.45, .95)
    S.camera(Cam(inn + drift(t, 17, .08), cy + drift(t, 18, .07), 17.4 + .6 * ez(t, 22.2, 1.2) - .5 * ez(t, 23.6, 3.2, e=GLIDE), 0, 0, 0, focus=0, ap=.25))
    S.quad(tex("cream"), 0, 0, -10, w=90, h=52); [S.quad(tex("dots_c"), -18 + 18 * i, -10, -9.8, w=18, h=22) for i in range(3)]; S.quad(tex("glow"), 0, FY, -9, w=26, tint=hexc("#fff6e0"), op=.35, blend=1)
    # box character comes up behind the logo and stands on it
    top = FY + 1297 * UU / 2 - .1; jump = ez(t, 23.62, .5, e=Bez(.3, 0, .4, 1)); dn = ez(t, 24.12, .44, e=Bez(.55, 0, .85, .8)); land, hat = 24.56, 25.0
    yb = -18.0 + (top + 1.8 + 18.0) * jump - 1.8 * dn; sq = 1 - .14 * (ez(t, land - .02, .1) - ez(t, land + .08, .4)) - .10 * (ez(t, hat - .02, .1) - ez(t, hat + .08, .4))
    ho = 1 - ez(t, 25.52, .1) + ez(t, 25.66, .3); blow = ez(t, 25.5, .1) - ez(t, 25.6, .35)
    hero = lambda: box(S, .15, yb, .3 if t > 24.1 else -1.5, MW, sy=sq, rz=drift(t, 7, .7, 2.6) * ez(t, 24.7, .4), slip=-.24 * MW * ez(t, 24.9, .12)) if t > 23.5 else None
    if t <= 24.1: hero()
    p = ez(t, 22.32, .62, e=SNAP); w = LOGO["panel"][2]; S.quad(tex("logo_panel"), FX, FY - 1.2 * (1 - p), -.6, w=w * UU * (.55 + .45 * p), op=clamp(p * 4), shadow=(.25, -.35, 26, .28 * p, -.5))
    names = ["T", "O", "R", "Y"]; sx0, sy0 = at_logo(821 + 270, 724 + 321)
    for i in range(3, -1, -1): u = ez(t, 22.42 + .07 * i, .52, e=SNAP); n = names[i]; px, py, lw, lh = LOGO[n]; X, Y = at_logo(px + lw / 2, py + lh / 2); S.quad(tex("logo_" + n), mix(sx0, X, u), mix(sy0, Y, u), -.4 - .02 * i, w=lw * UU, op=clamp(u * 5), r=(0, 0, 10 * (1 - u)))
    for i in range(11): t0 = 22.78 + (.05 * i if i < 3 else .10 + .045 * i); u = ez(t, t0, .34, e=SNAP); px, py, lw, lh = LOGO[f"n{i}"]; X, Y = at_logo(px + lw / 2, py + lh / 2); S.quad(tex(f"logo_n{i}"), X, Y + .75 * (1 - u), -.35 + 1.2 * (1 - u), w=lw * UU * (1.25 - .25 * u), op=clamp(u * 3))
    # the S and its missing part. 1200 px of the mark are 345.8 px of the logo drawing, which was enlarged twice
    g0, g1 = 7.8 / 1200, 2 * 345.8 * UU / 1200; g = zoom(g0, g1, back); mx, my = at_logo(2 * (426 - 180 * .2881) + 2 * 345.8 / 2, 2 * (378 - 92 * .2881) + 2 * 345.8 / 2); X, Y = mix(.75, mx, back), mix(-2.1, my, back)
    kick = ez(t, click - .02, .08) - ez(t, click + .07, .4); S.quad(tex("mark"), X + .28 * kick, Y, 0, w=1200 * g, r=(0, 0, -2.2 * kick + 7 * (1 - ez(t, 21.0, .8))), shadow=(.25, -.35, 26, .26 * (1 - back), -.5))
    tx, ty = X + (180 + 137.5 - 600) * g + .28 * kick, Y + (600 - 676.5) * g; w = 275 * g * 861 / 825; a, b, c, d = lead7(CUTS[6]); start = RUN * T7.inn(CUTS[6]) + a                                            # where the camera of the search left it
    near = ez(t, 21.05, .82); q = ez(t, 21.67, .30, e=Bez(.5, 0, .8, .7)); u0 = ez(CUTS[6], 21.05, .82); near = (near - u0) / (1 - u0); wait = -4.15 - .35 * ez(t, 21.52, .2)      # the S catches up, the triangle draws back and goes in
    tri(S, mix(mix(start, wait, near), tx, q), mix(mix(-2.0 + b, ty + .1, near), ty, q), mix(1.5, .05, q), mix(mix(d, w * .94, near), w, q), rz=c * (1 - near) - 2.2 * kick, shadow=(.14, -.2, 10, .4 * (1 - q), -.3))
    puff(S, t, click, tx, ty, 2.3, 4.0, 7, 120, 240, col=ORA, wd=.16)
    if t > 24.1: puff(S, t, land, .1, top, 2.9, 4.1, 7, 8, 172, wd=.1); hero()
    if t > 24.3:
        l = ez(t, 24.38, .62, 1, 0, Bez(.45, 0, .85, .85)); rimy = yb + MW * 1344 / 1146 * (.957 - .115) * sq
        lid_on(S, .1 + 1.6 * l, rimy + 9.5 * l, 3.7, lift=.62 * blow, rz=26 * l + 2 + 9 * blow, z=.5, shadow=(.06, -.2, 9, .5, -.05), tint=(.90, .94, .95)); puff(S, t, 25.5, -1.95, rimy + .3, .35, 1.5, 5, 100, 190, col=INKS["red"], wd=.12)

def scene(S, t):
    S.bg = hexc(NAVY); s = (s1, s2, s3, s4, s5, s6, s7, s8)[sum(t >= c for c in CUTS)]; s(S, t)
    glow = ez(t, 13.7, .8) - ez(t, 15.9, .45); S.fx = dict(grain=.014, scratch=.0, bloom=.008 + .04 * glow, edge=.8)        # flat brand colours stay true, only the lamp may glow
