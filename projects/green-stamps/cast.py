"""The film's cast: look, word times, camera rig, and every object that appears more than once (book, stamps, coins, tags, counters, shelves, people)."""
import json, math, os, random
from kit import *
ORIENT, FPS = "9:16", 30
_J = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "words.json"))); DUR = _J["duration"]
INK, CREAM, RED = (hexc(INKS[k]) for k in ("ink", "cream", "red")); REDL = tuple(v*g for v, g in zip(RED, (1.2, 1.3, 1.3)))          # the three colours of the reference. REDL: red on a dark ground
PAPER, GREY, SAVER = hexc("#e6dcc6"), hexc("#7c7a74"), (0., 1., 0.)                   # plain paper; a grey bar; SAVER: this person holds stamps (a real stamp is laid on them)

# ---------- time: by line and by spoken word ----------
def L(i): return _J["lines"][i-1]["start"]
def LE(i): return _J["lines"][i-1]["end"]
_n = lambda s: "".join(c for c in s.lower() if c.isalnum())
def W(i, w, n=0):
    q = [(_n(x[2]), x[0]) for x in _J["lines"][i-1]["words"]]; w = _n(w); r = [b for a, b in q if a == w] or [b for a, b in q if a.startswith(w)]
    if len(r) <= n: raise SystemExit(f"line {i}: no word '{w}' in {[a for a, _ in q]}")
    return r[n]

# ---------- camera: a circle around a target, moves add up, so they may overlap ----------
def rig(t, base, *moves, seed=1, amp=.13, ap=.30, add=None):
    """base: dict x y z d az el ro f. moves: (start, length, dict of new values[, ease]). d (distance) moves in equal steps of scale. f: the sharp depth, else the target."""
    v = dict(x=0, y=0, z=0, d=18, az=0, el=0, ro=0); v.update(base); f = v.pop("f", None); v["d"] = math.log(v["d"]); g = dict(v); q = f if f is not None else v["z"]; gf = q
    for m in moves:
        u = (m[3] if len(m) > 3 else HERO)((t - m[0])/m[1]); tgt = dict(m[2])
        if "d" in tgt: tgt["d"] = math.log(tgt["d"])
        nf = tgt.pop("f", tgt.get("z", gf) if f is None else gf); q += (nf - gf)*u; gf = nf
        for k, b in tgt.items(): v[k] += (b - g[k])*u; g[k] = b
    d = math.exp(v["d"] + .016*math.sin(2*math.pi*t/9.3 + seed)); s = min(1.2, d/18)                      # a slow breath, so a held picture never freezes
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
    for n in ("cream", "kraft", "cool", "night", "dim", "sky", "dusk", "ledger", "desk", "wood", "counter", "road", "ground"): I(n, "ex_" + n, .7 if n != "ledger" else 1., 0)
    I("plank", "ex_plank", .8, 40); I("bookedge", "ex_bookedge", 1., 40); I("wall46", None, 1., 40)
    # groceries of 1942, 1955, 1957 and 1965, cut from photographs and newspaper advertisements
    for n, f, s in (("can1", "g_juice", .7), ("can2", "g_tom", .7), ("can3", "g_orange", .7), ("milk", "g_two", .8), ("cereal", "g_box2", .8), ("soap", "g_box", .8), ("deal", "g_deal", .8), ("catsup", "g_catsup", .5), ("nut", "g_nut", .7), ("bag", "p_bag", .7), ("bags", "p_bags", .8), ("cl_milk", "cl_milk", .8), ("cl_oats", "cl_oats", .8), ("cl_jell", "cl_jell", .8), ("cl_sugar", "cl_sugar", .8)): I(n, f, s, 70, contrast=.30, gamma=1.15, gain=.80)
    I("olives", "p_olives", .9, 70, sat=.55); I("glass", "p_glass", .8, 70, gamma=1.35)
    I("bread", "r_bread", .9, 70, sat=.12, contrast=.2, gain=.95)
    for n, s in dict(pot=1., cup=.6, lamp=.9, lamp_on=.9, beaker=.6, till=.7, plate=.8, house=.45, scale_post=.8, scale_beam=.8, scale_pan=.8, sparks=.8, coin50=.9, coin50b=.7, coin10=.9, coin10b=.7, coin5=.7, coin5b=.7, coin1=.9, coin1b=.7).items(): I(n, "p_" + n, s, 70)
    I("crate", "p_crate", .7, 70, gain=.74, contrast=.15)
    I("till_open", "ph_register", .55, 60); I("shop", "s_shop", .6, 40); I("roofsign", "s_roof", .7, 40); I("sign_sh", "r_sign", .6, 60); [I("m_" + n, None, .9, 0) for n in ("card", "card2", "tag", "cash", "cash2")]; [I("m_" + n, None, .7, 60) for n in ("shopper", "man")]
    for n in "ab": I(f"store_{n}_on", "s_" + n, .75, 70, sat=.1); I(f"store_{n}_off", "s_" + n, .75, 70, gain=.26, sat=.1)
    for n in ("green", "green2", "ten", "fifty", "tens", "gold", "top", "blue", "plaid"): I("st_" + n, None, .8, 40)
    I("st_sheet", None, .6, 60); [I("doc_" + n, None, .8, 60) for n in ("eagle", "lion", "crown")]
    for n in ("full_a", "full_b", "blank_a", "blank_b", "one_a", "one_b", "gap_b", "cover"): I("bk_" + n, None, .62, 60)
    for n in ("tag_gift", "tag_blank", "tag_3", "tag_cent", "tag_store", "receipt", "receipt_back", "bill", "rep295", "rep147", "rep169", "repnm", "repnber", "notice", "news", "quote", "sign0", "sign1", "sign2", "sticker", "folder", "bingo", "game", "survey", "dollar", "eshelf", "banner", "banner2", "week1", "week2", "week3", "week4", "week5", "shelfblank", *(f"shelf{i}" for i in range(10))): I(n, "pp_" + n, .8 if n not in ("notice", "banner", "banner2") else 1., 60)
    for n in ("cl_chops", "cl_orange", "cl_coffee", "cl_coupon1", "cl_coupon2", "cl_shield", "ad_head", "ad_who", "ad_dont", "ad_page", "ad_always1", "ad_always2", "nat_page", "nat_head"): I(n, None, .7, 40)
    I("ph_puck", None, .8, 60); I("ph_stamps", None, 1., 60); I("ph_customer", None, 1., 60, sat=.45)
    for n, s in dict(pair=1., checkout_bg=.55, counter_bg=.75, clerk=.8, head=.7, cart=.7, aisle=.8, shelf=.8, floor=.8, front=.9, wald=.9, line=.8, carts=.8, bags=.8, produce=.8, home=.8, aerial=.9, court=.5, till=.8).items(): I("ph_" + n, None, s, 0 if n in ("checkout_bg", "counter_bg", "aisle", "shelf", "floor", "front", "wald", "court", "aerial", "line", "carts", "bags", "produce", "home", "till") else 60, sat=.30)
    for c, f in SIL.items(): I("sil_" + c, f, .6, 90)
    I("sc_page", None, 1., 20); I("map_east", None, .8, 20); I("map_west", None, .8, 20)
    for f in range(36): I(f"fire{f:02d}", None, 1., 24)
    paint("blob", disc("#000000", 256, .8), mark=True); paint("glow", disc("#fff0d8", 256, 1.2), mark=True); paint("eglow", disc("#ff9a4a", 256, 1.2), mark=True); paint("dot", disc("#ffffff", 128), mark=True); paint("string", strand("#d8cbab", twist=9), wrap=True, mark=True); paint("cord", strand("#f4eee0", 32, 128, 4), wrap=True, mark=True)
    yy, xx = np.mgrid[-1:1:360j, -1:1:360j]; pane = lambda v, a, b: np.clip((v - a)/.05, 0, 1)*np.clip((b - v)/.05, 0, 1); q = np.zeros((360, 360, 4), "f4"); q[..., :3] = rgb("#fff3dc"); sk = xx + .22*yy; q[..., 3] = cv2.GaussianBlur(((pane(sk, -.72, -.06) + pane(sk, .06, .72))*(pane(yy, -.92, -.05) + pane(yy, .05, .92))).astype("f4"), (0, 0), 9); paint("winlight", q, mark=True)          # sunlight through a window
    x = np.linspace(-1, 1, 512); g = np.dstack([np.zeros((512, 8, 3)), np.repeat((np.clip(np.abs(x), 0, 1)**2.4)[:, None], 8, 1)]).astype("f4"); paint("vfade", g, mark=True)
    m = np.ones((600, 600, 4), "f4"); paint("bar", m, pad=3, mark=True); r = np.ones((200, 200, 4), "f4"); yy, xx = np.mgrid[-1:1:200j, -1:1:200j]; r[..., 3] = np.clip((.985 - np.maximum(np.abs(xx), np.abs(yy)))*200, 0, 1)*np.clip((np.maximum(np.abs(xx), np.abs(yy)) - .93)*200, 0, 1); paint("frame", r, mark=True)
    for i, (c, w2) in enumerate((("#ffffff", 6), )):                                  # dashed box for 'something is missing here'
        q = np.zeros((300, 520, 4), "f4"); q[..., :3] = 1
        for x0 in range(0, 520, 52): q[0:12, x0:x0+30, 3] = q[-12:, x0:x0+30, 3] = 1
        for y0 in range(0, 300, 50): q[y0:y0+28, 0:12, 3] = q[y0:y0+28, -12:, 3] = 1
        paint("dash", q, mark=True)

# ---------- sets ----------
def tiles(S, n, ys, z, w=46, h=30.2, x=0, **k):
    """A tall background from one picture: every second tile stands on its head, so the joints do not show. ys: any height, the grid is fixed."""
    for y in ys: S.quad(tex(n), x, y, z, w=w, h=h, dof=False, sy=-1 if round(y/30) % 2 else 1, **k)
def wall(S, n, z=-14, d=18, travel=4, y=0, **k): backdrop(S, n, z, d, y=y, travel=travel, extra=1.7, **k)
def _skip0(q):                                                                      # nothing is drawn for a width or height of zero (lines that grow)
    def f(s, tx, x=0, y=0, z=0, w=None, h=None, *a, **k): return None if (w is not None and w < .004) or (h is not None and h < .004) else q(s, tx, x, y, z, w, h, *a, **k)
    return f
if not getattr(Stage, "_skip0", False): Stage.quad = _skip0(Stage.quad); Stage._skip0 = True
def floor(S, n, y, z=-4, w=44, d=30, haze=.5, op=1., **k):
    """Lies flat. Built from strips, so the part behind the camera can be left out."""
    m = 45; mx = 40; q = tex(n); Z = np.linspace(z - d/2, z + d/2, m + 1); X = np.linspace(-w/2, w/2, mx + 1); P = np.array([(x, y, zz) for zz in Z for x in X], "f8"); uv = np.array([(j/mx, i/m) for i in range(m + 1) for j in range(mx + 1)], "f4"); dd = -((P - S.C) @ S.R.T)[:, 2]; K = mx + 1
    T = [tr for i in range(m) for j in range(mx) for tr in ((K*i + j, K*i + j + 1, K*i + K + j + 1), (K*i + j, K*i + K + j + 1, K*i + K + j)) if min(dd[k_] for k_ in tr) > .3]
    if T: S.add(q, P, uv, T, op=op, dof=False, **k)
    if haze: S.quad(tex("blob"), 0, y + .6, z - d/2 + 5, w=w*1.6, h=13, op=haze, dof=False)
def glow(S, x, y, z, w, op, n="glow"): S.quad(tex("glow" if n == "gglow" else n), x, y, z, w=w, h=w, blend=1, op=op, dof=False)
def pool(S, x, y, z, w, d, op, n="glow"): S.quad(tex("glow" if n == "gglow" else n), x, y, z, w=w, h=d, r=(-90, 0, 0), blend=1, op=op, dof=False)          # light lying on a floor
def wid(n, h): q = tex(n); return h*q.cw/q.ch
def stand(S, n, x, y, z, h, rz=0, sh=.55, w=None, ry=0, lift=0, spread=1.25, **k):
    """A thing standing at floor height y, with its contact shadow. lift: how far it is above the floor."""
    ww = w or wid(n, h); s = max(0., 1 - lift/3.); o = sh*k.get("op", 1)*s
    if o > .01: S.quad(tex("blob"), x + ww*.08 + lift*.1, y + .02, z + .1, w=ww*spread*(1 + lift*.12), h=max(.5, ww*.55), r=(-90, 0, 0), op=o)
    return S.quad(tex(n), x, y + lift, z, h=h, anchor=(.5, 1), r=(0, ry, rz), **k)
MID = dict(hero=.43, info=.365, voice=.30, mono=.355)                                  # half the height of the letters: y is the middle of the line
_SHD = {True: dict(hero=(.1, -.16, 20, .65), info=(.05, -.06, 14, .6), voice=(.06, -.09, 14, .9)), False: dict(voice=(.05, -.08, 8, .3))}          # shadows of the reference, on dark and on light
def lab(S, s, x, y, z=1, w=5., t=0, t0=0, out=None, c=INK, role="info", h=.62, fn=None, al="c", shadow=0, **k):
    """A label. h: largest letter size. Never smaller than .45 on screen. Colour: INK, CREAM or RED (REDL on dark)."""
    wd = textw(s, role, w, height=h, align=al); sh = _SHD[c in (CREAM, REDL)].get(role) if shadow == 0 else shadow
    S.word(wd, x, y - wd.em*MID[role], z, fn=(fn or rise)(t, t0, wd.em, out=out), tint=c, shadow=sh, **k); return wd
def heroh(s, w): return 1.95*w/sum(.55 if ch in "1.,I :'" else 1. for ch in s)            # Anton is narrow: short words would grow far taller than their place
def hero(S, s, x, y, z=1, w=8., t=0, t0=0, out=None, c=INK, h=99, al="c", **k): return lab(S, s, x, y, z, w, t, t0, out, c, "hero", min(h, heroh(s, w)), None, al, **k)
def voice(S, s, x, y, z=1, w=6., t=0, t0=0, out=None, c=INK, h=99, **k): return lab(S, s, x, y, z, w, t, t0, out, c, "voice", h, focusin, **k)
def slip(S, s, x, y, z, t, t0, out=None, w=6., stock="paper", role="info", rz=0., seed=1, top=1.15, op=1.):
    """A torn paper label as in the reference: it slides in from the side, settles, and leaves the same way. top: tallest it may be."""
    import kit
    n = f"slip:{stock}:{role}:{s}"; n in kit._SPEC or label(n, s, stock, role, seed); q = tex(n); w = min(w, top*q.cw/q.ch); u = ez(t, t0 - .1, .85); v = ez(t, out, .6) if out else 0; o = min(1, max(0., u)*2.2)*(1 - v)*op
    if o > .01: S.quad(q, x - (1 - u)*1.6 + v*1.4, y, z, w=w, r=(0, 0, rz - (1 - u)*7 + v*5), op=o, shadow=(.14, -.2, 14, .42, -.05))
    return w
def dateline(S, s, x, y, z, t, t0, out=None, w=6., **k): return slip(S, s, x, y, z, t, t0, out, w, rz=-1.2, top=1.0)          # what and when an archive picture is
def digits(S, s, x, y, z, em, c=INK, op=1., al="c", role="hero", blur=0, shadow=0, **k):
    """A number that may change every frame: every figure keeps its own cell, so nothing jitters."""
    d0 = text("0", role, em).w; w = [d0*(1.0 if ch.isdigit() and ch != "1" else 0) or text(ch, role, em).w + (.04*em if ch == "1" else 0) if ch != " " else .25*em for ch in s]; X = x - {"c": sum(w)/2, "l": 0, "r": sum(w)}[al]; sh = _SHD[c in (CREAM, REDL)].get(role) if shadow == 0 else shadow
    for ch, a in zip(s, w):
        if ch != " ": S.word(text(ch, role, em), X + a/2, y - em*MID[role], z, tint=c, op=op, blur=blur, shadow=sh, **k)
        X += a
    return sum(w)

def hud(S, d=9.):                                                                   # a plane fixed to the camera, d away: M for things that pass in front of the lens (half size at d=9: 5.4 x 9.6)
    R = S.R.T; return R, S.C + R @ np.array([0, 0, -d], "f8")
def street(S, t, FY=-5.2, road=True, sky="sky", seed=0, ground="cream", shade=.82, sw=300):
    S.quad(tex(sky), 0, 12, -72, w=sw, h=130, dof=False)
    floor(S, ground, FY - .1, z=-26, w=120, d=90, shade=shade)
    if road:
        for i in range(8): S.quad(tex("road"), 0, FY - .04, 12 - 10*i, w=7.2, h=10.05, r=(-90, 0, 0), dof=False)

# ---------- the book: real pages, spine lying across, the upper page turns up over it ----------
BA, BU = 1388/1864, 1462/1864                                                         # height of the lower and of the upper page for a width of 1
def book(S, M, w=6., page="full", op=180., sh=(.35, -.45, 30, .5), pages=3, draw=None, a=1., cover="bk_cover", inside=None):
    """Lies in M with its spine along x at y=0: the lower page hangs below, the upper one stands above. op: 0 = shut, cover on top, 180 = open. draw(M): put things on the pages."""
    q = lambda n, y, z, ww, h, anc, rx=0, **k: S.quad(tex(n), 0, y, z, w=ww, h=h, anchor=(.5, anc), r=(rx, 0, 0), M=M, op=a, **k)
    q("bk_cover", .03, -.12, w*1.03, w*BA*1.035, 0, shade=.62, shadow=(*sh, -.2) if sh else None)
    for i in range(pages, 0, -1): q("bk_blank_b", -.02*i, -.028*i, w*(1 + .002*i), w*BA*(1 + .004*i), 0, shade=.80 - .06*i)
    q(f"bk_{page}_b", 0, 0, w, w*BA, 0)
    if op < 90: q(cover, .02, .03, w*1.02, w*BA*1.03, 0, -op, shade=1 - .35*math.sin(math.radians(op)))
    else:
        u = 180 - min(op, 178.5)
        if u < 60: q("bk_cover", -.01, -.10, w*1.03, w*BU*1.03, 1, u, shade=.62, shadow=(*sh[:2], sh[2], sh[3]*.8*min(1, 2 - u/30), -.2) if sh else None)
        q(inside or f"bk_{page}_a", 0, .01, w, w*BU, 1, u, shade=1 - .30*math.sin(math.radians(op)))
    if draw and op > 40: draw(M)
def cell(i, w, side="b"):                                                             # centre of stamp i (0-49, ten to a row) on the lower (b) or upper (a) page of a book of width w
    c, r = i % 10, i // 10; k = w/1864; return (118 + (c + .5)*169.4 - 932)*k, (-(110 + (r + .5)*253.2) if side == "b" else 1334 - (r + .5)*256)*k
CELLW = 148/1864                                                                      # width of a pasted stamp for a book of width 1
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
    return S.quad(tex(nm), x, y, z, h=h, anchor=(.555, .135), r=(0, a if f else a - 180, rz), shadow=sh, shade=1 - .35*abs(math.sin(math.radians(a))), **k)
def swing(t, t0, a, per=1.9, dec=1.1): return 0 if t < t0 else a*math.sin((t - t0)*2*math.pi/per)*math.exp(-(t - t0)*dec)*min(1, (t - t0)*4)

# ---------- people: shoppers of 1942, 1957 and 1965, from behind or from the side, none of them named ----------
SIL = dict(a="w_floral", b="w_man", c="w_back", d="w_queue", e="w_coat", g="w_queue")
def person(S, n, x, y, z, h, c=CREAM, flip=False, sh=.5, lift=0, rz=0, saver=None, **k):
    """c: how much light falls on the person (its brightness counts). SAVER, or a mix with it: a real stamp is laid on them."""
    c = np.array(c); g = clamp((c[1] - c[0]*1.05)/max(1e-6, c[1])) if c[1] > .2 and c[2] < c[1]*.6 and c[0] < c[1]*.8 else 0.; g = g if saver is None else saver; l = max(.30, min(1., (float(c.max()) if g else float(c @ [.21, .72, .07]))**.45*1.04)); P = stand(S, "sil_" + n, x, y, z, h, tint=(l, l, l), flip=flip, sh=sh, lift=lift, rz=rz, **k)
    if g > .02: w = h*.135; S.quad(tex("st_green"), x + (-.02 if flip else .02)*h, y + lift + h*.62, z + .04, w=w*(1.5 - .5*g), r=(0, 0, -7), op=min(1, g*1.5)*k.get("op", 1), shadow=(.04, -.06, 7, .45))
    return P
def fire(S, t, x, y, z, h, seed=0, op=1., flip=False, rate=13):
    f = (t*rate + seed*7.3) % 36; i = int(f); u = f - i
    for j, o in ((i, 1 - u), ((i+1) % 36, u)): S.quad(tex(f"fire{j:02d}"), x, y, z, h=h, anchor=(.5, .97), blend=1, op=op*o, flip=flip)
