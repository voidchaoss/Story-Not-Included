"""The film's cast: look, word times, camera rig, and every object that appears more than once (book, stamps, coins, tags, counters, shelves, people)."""
import json, math, os, random
from kit import *
ORIENT, FPS = "9:16", 30
_J = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "words.json"))); DUR = _J["duration"]
INK, CREAM, MANILA, STEEL, SAGE, GREEN, AMBER = (hexc(h) for h in ("#13211b", "#efe8d8", "#d9b982", "#aeb8b6", "#9fb0a4", "#0f9d58", "#e8833a")); DGREEN, NIGHT, DIM, GREY = hexc("#0b7a45"), hexc("#0e1a15"), hexc("#2a3831"), hexc("#7d8a82")
TYPE.update(hero=("Ultra-400", -.012), voice=("Yellowtail-400", 0), info=("BarlowCondensed-700", .004), mono=("CourierPrime-700", -.02))

# ---------- time: by line and by spoken word ----------
def L(i): return _J["lines"][i-1]["start"]
def LE(i): return _J["lines"][i-1]["end"]
_n = lambda s: "".join(c for c in s.lower() if c.isalnum())
def W(i, w, n=0):
    q = [(_n(x[2]), x[0]) for x in _J["lines"][i-1]["words"]]; w = _n(w); r = [b for a, b in q if a == w] or [b for a, b in q if a.startswith(w)]
    if len(r) <= n: raise SystemExit(f"line {i}: no word '{w}' in {[a for a, _ in q]}")
    return r[n]

# ---------- camera: a circle around a target, moves add up, so they may overlap ----------
def rig(t, base, *moves, seed=1, amp=.09, ap=.30, add=None):
    """base: dict x y z d az el ro f. moves: (start, length, dict of new values[, ease]). d (distance) moves in equal steps of scale. f: the sharp depth, else the target."""
    v = dict(x=0, y=0, z=0, d=18, az=0, el=0, ro=0); v.update(base); f = v.pop("f", None); v["d"] = math.log(v["d"]); g = dict(v); q = f if f is not None else v["z"]; gf = q
    for m in moves:
        u = (m[3] if len(m) > 3 else HERO)((t - m[0])/m[1]); tgt = dict(m[2])
        if "d" in tgt: tgt["d"] = math.log(tgt["d"])
        nf = tgt.pop("f", tgt.get("z", gf) if f is None else gf); q += (nf - gf)*u; gf = nf
        for k, b in tgt.items(): v[k] += (b - g[k])*u; g[k] = b
    d = math.exp(v["d"]); s = min(1.2, d/18)
    for k, b in (add or {}).items():
        if k == "d": d *= math.exp(b)
        else: v[k] += b
    return orbit(v["x"] + drift(t, seed, amp*s, 6.1), v["y"] + drift(t, seed + 3, amp*s, 7.3), v["z"], d, v["az"] + drift(t, seed + 5, amp*9, 8.7), v["el"] + drift(t, seed + 7, amp*4, 9.1), v["ro"] + drift(t, seed + 9, amp*3, 10.3), focus=q, ap=ap)
def add_(*k):                                                                       # sum of several moves for one object: (t, v0, (t0, dur, change[, ease]), ...)
    t, v, *m = k; return v + sum(x[2]*(x[3] if len(x) > 3 else HERO)((t - x[0])/x[1]) for x in m)
def rng(i, a=0., b=1., s=0): return a + (b - a)*(math.sin((i + 1)*127.1 + s*311.7)*43758.5453 % 1)
def pulse(t, t0, up=.25, down=.6): return ez(t, t0, up, e=SOFT) - ez(t, t0 + up, down, e=SOFT)

def P0(T, t): return T.out(t)/T.k                                                    # 0 to 1, reached exactly at the cut
def P1(T, t): return T.inn(t)/(1 - T.k)                                              # -1 at the cut to 0

# ---------- groups: turn a stack of cutouts as one ----------
def G(x=0, y=0, z=0, r=(0, 0, 0), s=1.): return rot(*r)*s, np.array([x, y, z], "f8")
def GG(A, B): return A[0] @ B[0], A[0] @ B[1] + A[1]
def at(M, p): return M[0] @ np.array(p, "f8") + M[1]

def build_all():
    I = lambda n, f=None, s=1., pad=60, **k: image(n, "cut/" + (f or n), scale=s, pad=pad, **k)
    for n in ("cream", "kraft", "cool", "night", "dim", "sky", "dusk", "ledger", "desk", "wood", "counter", "road"): I(n, "ex_" + n, .7 if n not in ("ledger",) else 1., 0)
    for n in ("plank", "plate", "cloud", "winlight", "bookedge", "house0", "house1", "house2", "window", "shop"): I(n, "ex_" + n, 1. if n != "plank" else .8, 40)
    for n, s in dict(pot=.85, cup=.7, olives=.8, glass=.6, lamp=.8, lamp_on=.8, can1=.6, can2=.6, can3=.6, milk=.7, cereal=.7, soap=.7, bread=.7, bag=.7, reader=.8, reader_on=.8, scale_post=.8, scale_beam=.8, scale_pan=.8, crate=.7, store_a_on=.85, store_a_off=.85, store_b_on=.85, store_b_off=.85, till=.7, till_open=.7, coin50=.6, coin25=.5, coin10=.6, coin5=.5, coin1=.6).items(): I(n, "p_" + n, s, 70)
    for n in ("green", "blank", "eagle", "lion", "crown", "gold", "top", "blue", "plaid"): I("st_" + n, None, 1., 40)
    I("st_sheet", None, .6, 60)
    for n in ("full", "blank", "one", "cover", "back", "inside"): I("bk_" + n, None, .75, 60)
    for n in ("tag_gift", "tag_blank", "tag_3", "tag_cent", "tag_store", "receipt", "receipt_back", "bill", "rep295", "rep147", "rep169", "repnm", "repnber", "notice", "news", "quote", "sign0", "sign1", "sign2", "sticker", "folder", "bingo", "game", "survey", "dollar", "card", "eshelf", "banner", "banner2", "week1", "week2", "week3", "week4", "week5", "shelfblank", *(f"shelf{i}" for i in range(8))): I(n, "pp_" + n, .8 if n not in ("notice", "banner", "banner2") else 1., 60)
    for n, s in dict(pair=1., customer=1., green=1., checkout_bg=.55, counter_bg=.75, clerk=.8, head=.7, cart=.7, coat=.7, aisle=.8, shelf=.8, floor=.8, front=.9, wald=.9, puck=.8).items(): I("ph_" + n, None, s, 0 if n in ("checkout_bg", "counter_bg", "aisle", "shelf", "floor", "front", "wald") else 60)
    for c in "abcdegh": I("sil_" + c, None, .8, 90)
    I("sc_page", None, 1., 20); I("map_east", None, .8, 20); I("map_west", None, .8, 20)
    for f in range(36): I(f"fire{f:02d}", None, 1., 24)
    paint("blob", disc("#000000", 256, .8)); paint("glow", disc("#fff0cf", 256, 1.2)); paint("gglow", disc("#4fe39a", 256, 1.2)); paint("eglow", disc("#ff9a4a", 256, 1.2)); paint("dot", disc("#ffffff", 128)); paint("string", strand("#d8cbab", twist=9), wrap=True); paint("cord", strand("#f4eee0", 32, 128, 4), wrap=True)
    x = np.linspace(-1, 1, 512); g = np.dstack([np.zeros((512, 8, 3)), np.repeat((np.clip(np.abs(x), 0, 1)**2.4)[:, None], 8, 1)]).astype("f4"); paint("vfade", g)
    m = np.ones((600, 600, 4), "f4"); paint("bar", m, pad=3); r = np.ones((200, 200, 4), "f4"); yy, xx = np.mgrid[-1:1:200j, -1:1:200j]; r[..., 3] = np.clip((.985 - np.maximum(np.abs(xx), np.abs(yy)))*200, 0, 1)*np.clip((np.maximum(np.abs(xx), np.abs(yy)) - .93)*200, 0, 1); paint("frame", r)
    for i, (c, w2) in enumerate((("#ffffff", 6), )):                                  # dashed box for 'something is missing here'
        q = np.zeros((300, 520, 4), "f4"); q[..., :3] = 1
        for x0 in range(0, 520, 52): q[0:12, x0:x0+30, 3] = q[-12:, x0:x0+30, 3] = 1
        for y0 in range(0, 300, 50): q[y0:y0+28, 0:12, 3] = q[y0:y0+28, -12:, 3] = 1
        paint("dash", q)

# ---------- sets ----------
def wall(S, n, z=-14, d=18, travel=4, y=0, **k): backdrop(S, n, z, d, y=y, travel=travel, extra=1.7, **k)
def _skip0(q):                                                                      # nothing is drawn for a width or height of zero (lines that grow)
    def f(s, tx, x=0, y=0, z=0, w=None, h=None, *a, **k): return None if (w is not None and w < .004) or (h is not None and h < .004) else q(s, tx, x, y, z, w, h, *a, **k)
    return f
if not getattr(Stage, "_skip0", False): Stage.quad = _skip0(Stage.quad); Stage._skip0 = True
def floor(S, n, y, z=-4, w=44, d=30, haze=.5, op=1., **k):
    """Lies flat. Built from strips, so the part behind the camera can be left out."""
    m = 30; q = tex(n); Z = np.linspace(z - d/2, z + d/2, m + 1); P = np.array([(x, y, zz) for zz in Z for x in (-w/2, w/2)], "f8"); uv = np.array([(u, i/m) for i in range(m + 1) for u in (0, 1)], "f4"); dd = -((P - S.C) @ S.R.T)[:, 2]
    T = [tr for i in range(m) for tr in ((2*i, 2*i + 1, 2*i + 3), (2*i, 2*i + 3, 2*i + 2)) if min(dd[j] for j in tr) > .3]
    if T: S.add(q, P, uv, T, op=op, dof=False, **k)
    if n == "desk" and haze: S.quad(tex("blob"), 0, y + .6, z - d/2 + 5, w=w*1.6, h=13, op=haze, dof=False)
def glow(S, x, y, z, w, op, n="glow"): S.quad(tex(n), x, y, z, w=w, h=w, blend=1, op=op, dof=False)
def pool(S, x, y, z, w, d, op, n="glow"): S.quad(tex(n), x, y, z, w=w, h=d, r=(-90, 0, 0), blend=1, op=op, dof=False)          # light lying on a floor
def wid(n, h): q = tex(n); return h*q.cw/q.ch
def stand(S, n, x, y, z, h, rz=0, sh=.55, w=None, ry=0, lift=0, spread=1.25, **k):
    """A thing standing at floor height y, with its contact shadow. lift: how far it is above the floor."""
    ww = w or wid(n, h); s = max(0., 1 - lift/3.); o = sh*k.get("op", 1)*s
    if o > .01: S.quad(tex("blob"), x + ww*.08 + lift*.1, y + .02, z + .1, w=ww*spread*(1 + lift*.12), h=max(.5, ww*.55), r=(-90, 0, 0), op=o)
    return S.quad(tex(n), x, y + lift, z, h=h, anchor=(.5, 1), r=(0, ry, rz), **k)
def lab(S, s, x, y, z=1, w=5., t=0, t0=0, out=None, c=INK, role="info", h=.62, fn=None, al="c", **k):
    """A label. h: largest letter size. Never smaller than .45 on screen."""
    wd = textw(s, role, w, height=h, align=al); S.word(wd, x, y - wd.em*.34, z, fn=(fn or rise)(t, t0, wd.em, out=out), tint=c, **k); return wd
def hero(S, s, x, y, z=1, w=8., t=0, t0=0, out=None, c=INK, h=99, al="c", **k): return lab(S, s, x, y, z, w, t, t0, out, c, "hero", h, None, al, **k)
def voice(S, s, x, y, z=1, w=6., t=0, t0=0, out=None, c=GREEN, h=99, **k): return lab(S, s, x, y, z, w, t, t0, out, c, "voice", h, focusin, **k)
def dateline(S, s, x, y, z, t, t0, out=None, w=6., c=CREAM, bg=INK):
    """Caption on a dark paper strip: what and when an archive picture is."""
    wd = textw(s, "mono", w - .7, height=.62); u = ez(t, t0 - .15, .7)*(1 - (ez(t, out, .5) if out else 0)); L_ = wd.w + .7
    if u > .01: S.quad(tex("bar"), x - L_/2*(1 - u)*0, y, z - .02, w=L_*u, h=wd.em*1.75*min(1, .12 + 1.5*u), tint=bg, shadow=(.08, -.1, 12, .35)); S.word(wd, x, y - wd.em*.30, z, fn=rise(t, t0, wd.em, out=out), tint=c)
_CW = {"1": .62, ".": .36, ",": .36, "$": .74, "%": 1.08, " ": .3, "¢": .62}
def digits(S, s, x, y, z, em, c=INK, op=1., al="c", role="hero", blur=0, **k):
    """A number that may change every frame: every figure keeps its own cell, so nothing jitters."""
    w = [_CW.get(ch, .72)*em for ch in s]; X = x - {"c": sum(w)/2, "l": 0, "r": sum(w)}[al]
    for ch, a in zip(s, w):
        if ch != " ": S.word(text(ch, role, em), X + a/2, y - em*.34, z, tint=c, op=op, blur=blur, **k)
        X += a
    return sum(w)

def hud(S, d=9.):                                                                   # a plane fixed to the camera, d away: M for things that pass in front of the lens (half size at d=9: 5.4 x 9.6)
    R = S.R.T; return R, S.C + R @ np.array([0, 0, -d], "f8")
def street(S, t, FY=-5.2, road=True, sky="sky", seed=0, ground="cream", shade=.82):
    S.quad(tex(sky), 0, 12, -72, w=300, h=130, dof=False)
    for i in range(3): S.quad(tex("cloud"), (-15, 13, 2)[i] + .22*(t % 60 - 30) + seed, (21, 27, 34)[i], -60, w=(20, 26, 18)[i], op=.7 if sky == "sky" else .2)
    floor(S, ground, FY - .1, z=-26, w=120, d=90, shade=shade)
    if road:
        for i in range(8): S.quad(tex("road"), 0, FY - .04, 12 - 10*i, w=7.2, h=10.05, r=(-90, 0, 0), dof=False)

# ---------- the book ----------
BA = 1840/1290                                                                       # height for a width of 1
def book(S, M, w=5., page="bk_full", op=180., cover="bk_cover", inside="notice", sh=(.35, -.45, 30, .5), pages=3, draw=None, a=1.):
    """Lies in M, spine at x=0, pages to the right. op: 0 = shut, 180 = cover folded back. draw(M): put things on the page."""
    h = w*BA; q = lambda n, x, y, z, ww, **k: S.quad(tex(n), x, y, z, w=ww, h=ww*BA, anchor=(0, .5), M=M, op=a, **k)
    q("bk_back", 0, -.05, -.10, w*1.012, shadow=(*sh, -.2) if sh else None)
    for i in range(pages, 0, -1): q("bk_blank", .012*i, -.016*i, -.02*i, w*.985, shade=.86 - .05*i)
    q(page, 0, 0, 0, w*.985)
    if draw and op > 40: draw(M)
    if op < 179.9 or op >= 180:
        if op < 90: q(cover, 0, 0, .02, w, r=(0, -op, 0), shade=1 - .3*math.sin(math.radians(op)))
        else: q(inside, 0, 0, .02, w, r=(0, -min(op, 178), 0), flip=True, shade=1 - .28*math.sin(math.radians(op)))
def cell(i, w):                                                                      # centre of stamp i (0-29) on a page of width w, spine at x=0
    c, r = i % 5, i // 5; k = w*.985/1320; return (60 + c*240 + 115)*k, (903 - (60 + r*281 + 135.5))*k
def bstack(S, x, y, z, n, w=5.2, hh=.72, jit=.10, lift=None, top=True, M=None, skip=(), **k):
    """n books lying on each other, seen from the open side. lift(i): extra height of book i."""
    for i in range(n):
        if i in skip: continue
        l = lift(i) if lift else 0; yy = y + i*hh + l; xx = x + rng(i, -jit, jit)
        S.quad(tex("bookedge"), xx, yy + hh/2, z, w=w, h=hh, shadow=(.10, -.12, 10, .35, -.05), **k)
def book3(S, x, y, z, w=5.2, hh=.72, cover="bk_cover", **k):
    """One closed book as a real box: front edge and cover on top."""
    d = w*BA; S.quad(tex(cover), x, y + hh, z - d/2, w=w, h=d, r=(-90, 0, 0), **k); S.quad(tex("bookedge"), x, y + hh/2, z, w=w, h=hh, **k)

# ---------- stamps, coins, notes, tags ----------
def stamp(S, x, y, z, w=1., rz=0, kind="green", rx=0, ry=0, sh=(.05, -.07, 8, .35), **k): return S.quad(tex("st_" + kind), x, y, z, w=max(w, .01), r=(rx, ry, rz), shadow=sh, **k)
def coin(S, v, x, y, z, w=2., rz=0, ry=0, rx=0, sh=(.12, -.16, 14, .5), **k): return S.quad(tex(f"coin{v}"), x, y, z, w=w, r=(rx, ry, rz), shadow=sh, **k)
def note(S, x, y, z, w=5., rz=0, rx=0, ry=0, sh=(.12, -.16, 16, .45), **k): return S.quad(tex("dollar"), x, y, z, w=w, r=(rx, ry, rz), shadow=sh, **k)
def tag(S, n, x, y, z, h=6., rz=0, ry=0, string=None, back="tag_blank", sh=(.25, -.3, 24, .4, -.4), **k):
    """Hangs from its hole at (x, y). string: point where the cord is tied. ry past 90 shows the back."""
    a = (ry + 180) % 360 - 180; f = abs(a) < 90; nm = n if f else back
    if string is not None: p = np.array([x, y, z]); q = np.array(string, "f8"); m = (p + q)/2; S.ribbon(tex("string"), curve([q, m + (.10*h*.3, 0, .05), p + (0, .02, .03)], 40), .07*h/6 + .03, shadow=(.1, -.12, 8, .3))
    return S.quad(tex(nm), x, y, z, h=h, anchor=(.5, 144/1180), r=(0, a if f else a - 180, rz), shadow=sh, shade=1 - .35*abs(math.sin(math.radians(a))), **k)
def swing(t, t0, a, per=1.9, dec=1.1): return 0 if t < t0 else a*math.sin((t - t0)*2*math.pi/per)*math.exp(-(t - t0)*dec)*min(1, (t - t0)*4)

# ---------- people: plain paper shapes, nobody in particular ----------
SIL = "abcdeg"
def person(S, n, x, y, z, h, c=CREAM, flip=False, sh=.5, lift=0, rz=0, **k): return stand(S, "sil_" + n, x, y, z, h, tint=c, flip=flip, sh=sh, lift=lift, rz=rz, **k)
def fire(S, t, x, y, z, h, seed=0, op=1., flip=False, rate=13):
    f = (t*rate + seed*7.3) % 36; i = int(f); u = f - i
    for j, o in ((i, 1 - u), ((i+1) % 36, u)): S.quad(tex(f"fire{j:02d}"), x, y, z, h=h, anchor=(.5, .97), blend=1, op=op*o, flip=flip)
