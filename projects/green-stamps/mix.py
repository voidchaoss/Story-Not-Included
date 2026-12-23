"""GREEN STAMPS, the mix. Run with: python soundmix.py PROJECT

Every sound belongs to something you see: paper, stamps, coins, tills, crates, a fire. Times come from the spoken words (words.json), with the same
formulas the picture uses, so a sound cannot drift away from its frame. Contact sounds land where the eased move arrives (`land`).
A name such as "coin" means a family of different recordings (coin1, coin2, ...). Each use takes the next one, slightly retuned, so nothing repeats by accident."""
import glob, json, math, os, re
from soundstage import *

J = json.load(open("words.json")); DUR = J["duration"]; N = int(DUR * SR)
_n = lambda s: "".join(c for c in s.lower() if c.isalnum())
def L(i): return J["lines"][i - 1]["start"]
def W(i, w, n=0): q = [(_n(x[2]), x[0]) for x in J["lines"][i - 1]["words"]]; w = _n(w); return ([b for a, b in q if a == w] or [b for a, b in q if a.startswith(w)])[n]
def rng(i, a=0., b=1., s=0): return a + (b - a) * (math.sin((i + 1) * 127.1 + s * 311.7) * 43758.5453 % 1)
def land(a, d, e=SNAP, v=.955): u = np.linspace(0, 1, 801); return a + d * float(u[np.argmax(e(u) >= v)])      # when an eased move touches down
def peak(a, d, e=HERO): return a + d * e.peak                                                                  # when it is fastest

ROOMS = dict(void=room(2.6, 160, 3600, .03, seed=2), home=room(.32, 220, 7000, .004, ((.006, .4), (.013, .3)), seed=3), desk=room(.20, 260, 8000, .002, ((.004, .5), (.009, .3)), seed=4),
             store=room(.95, 200, 6000, .012, ((.017, .4), (.031, .3)), seed=5), ware=room(2.3, 130, 3800, .028, ((.036, .4), (.062, .3)), seed=6), street=room(.55, 260, 5000, .035, ((.045, .35),), seed=7),
             court=room(1.5, 180, 5000, .02, ((.024, .4),), seed=8), lab=room(.45, 300, 9000, .006, ((.008, .4),), seed=9))
S = SoundStage(DUR, "audio/sfx", ROOMS); S.solo = []
FAM = {}
for f in sorted(glob.glob("audio/sfx/*.flac"), key=lambda f: (re.sub(r"\d+\.flac", "", f), int(re.search(r"(\d+)\.flac", f)[1]))): FAM.setdefault(re.sub(r"\d+$", "", os.path.basename(f)[:-5]), []).append(os.path.basename(f)[:-5])
use = {}; missing = set()
def nxt(fam):
    if fam in FAM: k = use.get(fam, 0); use[fam] = k + 1; v = FAM[fam]; r = k // len(v); return v[(k + r * 2) % len(v)], (0 if r == 0 else rng(k, -1.6, 1.6, 7))
    if os.path.exists(f"audio/sfx/{fam}.flac"): return fam, 0
    missing.add(fam); return None, 0
P_ = lambda x: float(np.clip(x / 6.5, -.85, .85))
TONE = dict(coins=8000, coin=8800, chain=7500, cslide=8000, abacus=8200, rope=7500, lamp=9000, knife=9000, tkey=9000, cart=8500, gun=8500, off=9000, plank=9500)     # the needle edge of small metal things, taken off
TRIM = dict(whoof=-3.5, leave=0, cloth=-2, pat=-1.5, flap=.5, coins=-1.5, step=1.0)                                                                      # families that sit too far forward or back
_st = {}
def strike(n):
    """Where the real contact of a clip is. Handling noise before it is trimmed, so the hit lands on its frame."""
    if n not in _st: y = np.abs(S.clip(n).mean(1)); h = 96; e = np.sqrt(np.add.reduceat(y ** 2, np.arange(0, len(y), h)) / h); _st[n] = int(np.argmax(e > .35 * e.max())) * h / SR
    return _st[n]
def H(fam, at, g=0, x=0, room="desk", wet=.22, semi=0, **k):
    """A contact. x: where it is on screen, in the picture's units."""
    n, s = nxt(fam)
    if n: k.setdefault("lp", TONE.get(fam, 11000)); q = strike(n); o = max(0., q - .035); r_ = 2 ** ((semi + s) / 12); k.setdefault("sync", (q - o) / r_); S.play(n, at, g + TRIM.get(fam, 0), pan=P_(x), room=room, wet=wet, semi=semi + s, off=o, fi=k.pop("fi", .004), **k); S.solo[-1] = (*S.solo[-1][:5], True, *S.solo[-1][6:])
def M(fam, at, g=0, x0=0, x1=None, d=1.0, room="desk", wet=.18, semi=0, **k):
    """A movement, loudest at `at`. It travels from x0 to x1 in d seconds."""
    n, s = nxt(fam)
    k.setdefault("lp", TONE.get(fam, 11000)); g += TRIM.get(fam, 0)
    if n: c = S.clip(n); S.play(n, at, g, sync=swell(c, semi + s), fi=k.pop("fi", .07), fo=k.pop("fo", .14), pan=glide(at - d / 2, d, P_(x0), P_(x1)) if x1 is not None else P_(x0), room=room, wet=wet, semi=semi + s, **k)
def T(fam, cut, g=-3, d=1.4, x0=5, x1=-5, room="desk", semi=0, **k):
    """A change of place: what the camera passes on its way. Swells with the camera and moves with it."""
    n, s = nxt(fam)
    k.setdefault("lp", TONE.get(fam, 11000)); g += TRIM.get(fam, 0)
    if n: c = S.clip(n); S.play(n, cut, g, sync=swell(c, semi + s), fi=.10, fo=.25, gain=across(cut, d * 1.5, p=.7), pan=glide(cut - d / 2, d, P_(x0), P_(x1)), room=room, wet=.2, semi=semi + s, **k)
def bed(name, a, b, g, *k, **o):
    if not os.path.exists(f"audio/sfx/{name}.flac"): return missing.add(name)
    S.play(name, a, g, sync=0, loop=True, dur=b - a, fi=o.pop("fi", .9), fo=o.pop("fo", .9), gain=keys(*k) if k else None, bus="bed", **o)
def cap(t0, room="desk", n=4, g=-9):
    for i in range(n): H("key", t0 + .02 + i * .085, g - rng(i, 0, 3), x=-1.2 + .8 * i, room=room)              # every date caption is typed: the film's own habit
def group(fam, ts, g, xs=None, room="desk", drop=.0, **k):
    for i, t in enumerate(ts): H(fam, t, g - drop * i - rng(i, 0, 2, 3), x=xs[i] if xs else rng(i, -4, 4, 5), room=room, **k)

# ================================================ 1. The gift (0-38) ================================================
bed("hall1", 0, 38.6, -9, lp=1100); bed("perk1", 13.2, 23.4, -7, (13.2, 0), (15, 1), (22.2, 1), (23.4, 0), room="void", wet=.2, lp=5200)            # the dark room of the opening; the pot perks when it is on
M("stear", .28, -1, 0, 1, room="void"); M("page", 1.0, -6, 1, -1, room="void", semi=-2)                                              # out of the page of stamps
M("adding", 2.35, -9, 0, room="void", dur=1.6); H("tkey", W(1, "twenty") + .22, -3, 0, room="void")                                   # the shopping adds up
M("bag", 3.0, -10, 3, -3, d=1.6, room="void"); M("bag", 4.5, -11, -3, 3, d=1.5, room="void")                                         # groceries tumble past
M("page", 5.6, -6, -2, 0, room="void"); H("book", 6.24, -3, 0, room="void")                                                          # the book shuts
M("pslide", W(2, "three") - .1, -7, 0, room="void"); H("coin", W(2, "three") + .12, -4, 1, room="void"); H("coin", W(2, "three") + .30, -8, -1, room="void")
T("flutter", 8.15, -5, 1.35, 2, -2, "void"); M("rope", 8.95, -10, 0, room="void"); H("box", 8.72, -9, 0, room="void", semi=5)          # the tag drops in on its string
M("cloth", peak(W(4, "who") - .5, 1.25), -9, -2, 2, room="void")                                                                     # it turns round
T("rope", 12.62, -6, 1.25, 0, 0, "void", semi=-3); H("pan", 12.78, -10, 0, room="void", wet=.5)                                      # through the eyelet
H("lid", 14.15, -4, 0, room="void", wet=.35)                                                                                         # the pot settles
M("page", peak(L(6) - .4, 1.4), -5, -5, 0, d=1.4, room="void"); M("marker", L(7) + .2, -3, 3, 4, d=.8, room="void", dur=.7); H("rubber", land(W(8, "eight") - .3, .55), -2, 3, room="void", semi=-2)
T("page", 23.0, -5, 1.4, 0, 0, "void", semi=-3)
for i in range(8): H("book", land(W(9, "eight") - .45 + i * .33, .42), -4.5 + .35 * i, rng(i, -.6, .6), room="void", semi=-1.5 + .35 * i, wet=.3)      # eight books, one after another
H("lid", land(L(10) + .15, .55), -5, -.5, room="void", wet=.3); M("rope", W(10, "twentyfour") + .1, -11, 2, room="void"); H("tkey", W(10, "twentyfour") + .15, -7, 2, room="void")
M("pslide", peak(L(11) - .1, 1.6), -5, 0, 1, d=1.6, room="void", semi=-3); H("book", land(L(11) + .25, .8, SOFT), -6, 0, room="void", semi=-3); H("book", land(L(11) + .55, 1.1, HERO), -5, 1, room="void", semi=-1)

# ================================================ 2. At the checkout (38-90) ================================================
bed("store1", 36.9, 44.4, -5, (36.9, 0), (38.4, 1), (43.2, 1), (44.4, 0)); T("cart", 37.88, -5, 1.4, 6, -6, "store"); H("proj", 38.55, -7, 0, room="store")          # an old photograph, clicked into place
cap(L(12) + .35, "store"); M("till", W(13, "paid") + .25, -4, 2, room="store"); H("coin", W(13, "groceries") + .1, -9, 1, room="store")
M("stear", W(13, "handed") + .1, -2, 2, 0, room="store"); M("flutter", W(13, "handed") + .75, -10, 2, -2, room="store")
bed("birds1", 43.0, 58.8, -10, (43, 0), (45, 1), (57.6, 1), (58.8, 0)); bed("home1", 43.4, 58.8, -8, (43.4, 0), (45.5, 1), (57.4, 1), (58.8, 0))                      # at home, a window and a clock
T("pslide", 43.92, -5, 1.35, 1, -1, "home"); H("coin", land(L(14) - .25, .7), -1, -2.3, room="home"); H("rubber", land(W(14, "one") - .15, .6), -3, -2.3, room="home"); M("marker", W(14, "one") + .2, -11, -3, 3, d=.9, room="home", dur=.8)
T("page", L(15) + .05, -7, 1.5, 0, 0, "home")
for i in range(0, 50, 2): H("pat", land(L(15) + .55 + 3.6 * (1 - (1 - i / 50) ** 1.6), .55, HERO), -5 - .11 * i, -1.6 + .8 * (i % 5), room="home", wet=.15, semi=rng(i, -1.5, 1.5, 2))   # pasted, faster and faster
M("riffle", W(16, "twelve") + .35, -3, 1, -1, room="home"); H("book", W(16, "twelve") + 1.12, -7, 0, room="home")
T("pslide", W(17, "typical") + .1, -8, 1.4, 0, 0, "home", semi=-2)
group("can", [W(17, "typical") - .1 + i * .12 for i in (1, 3)], -9, (.3, 4), "home"); group("box", [W(17, "typical") + .02 + i * .12 for i in (0, 2)], -9, (-3.2, -1.4), "home")
_f = W(17, "five"); _t = W(17, "typical")
for i in range(5): M("stear", land(_t + .75 + i * (_f - _t - .85) / 4, .65), -7 + .5 * i, (-3.1, .1, 3.3, -1.6, 1.7)[i], room="home", semi=(0, 1.5, -1, 2.5, -2)[i])   # five calendar leaves
bed("store2", 57.6, 67.6, -7, (57.6, 0), (59.2, 1), (62.4, 1), (64, .45), (67.6, 0)); T("cloth", 58.45, -5, 1.4, 6, -6, "store"); M("sbell", 58.95, -10, -3, room="store"); cap(L(18) + .4, "store")
M("cloth", W(18, "carried") + .5, -9, -3, 1, d=2, room="store"); H("book", W(18, "traded") - .15, -4, 1, room="store"); H("rubber", W(18, "traded") + .28, -4, 1.5, room="store")
T("pslide", L(19) - .05, -7, 1.6, 5, -5, "home"); H("glass", land(L(19) - .5, .9), -7, .4, room="home", semi=-5); H("lamp", W(19, "lamp"), 0, .4, room="home")
for i in range(6): H("glass", land(W(19, "six") - .35 + i * .13, .5), -4 + .3 * i, -3.9 + 1.56 * i, room="home", wet=.25)                                           # six glasses, six recordings
bed("horse1", 66.4, 72.9, -5, (66.4, 0), (68, 1), (71.6, 1), (72.9, 0)); bed("men1", 66.6, 72.9, -12, (66.6, 0), (68, 1), (71.6, 1), (72.9, 0), lp=3000)                 # 1907
T("news", 67.42, -4, 1.4, 1, -1, "street"); M("news", 70.0, -9, 0, room="street"); cap(W(20, "old") - .1); H("rubber", W(20, "1896") - .45, -1, 0, semi=-3)
bed("street1", 71.6, 78.4, -6, (71.6, 0), (73, 1), (77, 1), (78.4, 0)); T("cloth", 72.55, -5, 1.4, -6, 6, "street"); _b = W(21, "exploded") - .75; _p = W(21, "supermarkets")
for i, t in enumerate((_p - .1 + .3, _p + .42, _p + .83, _p + .95, _p + 1.07)): H("breaker", t, -7 + i * .5, (-3, 3, -2, 2, 0)[i], room="street"); i < 3 and M("flap", t + .34, -9, (-3, 3, -2)[i], room="street")     # each shop lights up, its banner drops
M("flutter", _b + .45, 0, 0, room="void", semi=-2); M("coins", _b + .75, -5, 3, room="void"); M("flap", _b + .15, -3, -2, room="street", semi=-3); M("flutter", _b + 1.15, -4, -3, 3, room="void")           # and it exploded
bed("hall2", 77.0, 84.7, -11, lp=1500); T("stear", 77.82, -6, 1.35, 1, -1, "court", semi=-4)
group("step", [77.0 + i * .09 + .42 for i in range(10)], -9, [(i % 5 - 2) * 2 for i in range(10)], "court"); H("tkey", W(22, "six") + .1, -4, 0, room="court")
for k in range(6): H("pat", W(22, "six") - .05 + k * .10 + .2, -3, (-1, 3, 1, 3.8, -3, 0)[k], room="court", semi=-3)
bed("store1", 83.2, 88.6, -10, (83.2, 0), (84.4, 1), (87, 1), (88.6, 0), lp=2600); T("pslide", 84.15, -8, 1.3, 5, -5, "store")
M("receipt", 84.75, -4, 0, room="store", dur=2.2); M("receipt", 86.0, -7, 0, room="store", dur=1.2, semi=1); M("marker", W(23, "single") - .1, -7, -2, 2, room="store", dur=.8)
M("page", peak(W(24, "somebody") - .55, 1.25), -4, 1, -1, room="store")                                                                                             # the receipt turns over; the music is out

# ================================================ 3. The book, backwards (90-178) ================================================
_x = W(25, "not"); bed("press1", 88.7, _x + 1.5, -5, (88.7, 0), (90.0, 1), (_x, 1), (_x + 1.4, 0), room="ware", rate=lambda t: np.interp(t, [_x - .1, _x + 1.3], [1, .30]))    # the press runs down: no store prints these
M("off", _x + .2, 3, 0, room="ware"); M("marker", _x + .15, -5, -3, 3, d=.7, room="desk", dur=.7); _b = W(26, "bought")
H("crate", land(_b - .45, .9), 0, 0, room="ware", wet=.35); M("creakw", _b + .55, -8, 0, room="ware"); M("flutter", _b + .95, -5, 0, room="ware"); H("rubber", W(26, "s") - .08, -1, 0, room="ware", semi=-4, wet=.35)
bed("room1", 97.6, 106.4, -13); T("page", 99.0, -6, 1.35, 5, -5); group("pat", [98.75 + i * .15 + .3 for i in range(6)], -7, [(i % 4 - 1.5) * 2.3 for i in range(6)], semi=-3)
_t = W(27, "two"); _s = W(27, "sixtyfive"); M("pslide", _t - .35, -6, 0, 0, semi=-2); [M("page", land(_t - .5 + i * .18, .7), -6, -1 + i, semi=2) for i in range(2)]
for i in range(3): H("coin", land(_s - .45 + i * .16, .65), -1, (-2.7, .1, 2.5)[i], semi=(-3, 2, 0)[i])
H("tkey", _s + .35, -5, 0); M("pslide", L(28) + .45, -7, 0, semi=-4)
_a = W(29, "sixtyfive") - 1.0; _b = W(29, "three") - .5
T("chain", 106.1, -4, 1.4, 1, -1, "court"); M("creakm", _a + .85, -8, 0, room="court"); H("pan", land(_a, .7), -5, -3.5, room="court"); [H("coin", land(_a + i * .1, .7), -5, -3.5, room="court") for i in (2, 3, 4)]
H("pan", land(_b, .75), -4, 3.5, room="court"); H("glass", land(_b + .14, .75), -6, 3.5, room="court"); M("creakm", _b + 1.1, -6, 0, room="court", semi=-2); M("chain", _b + 1.7, -8, 3, room="court"); M("chain", _b + 3.0, -13, -3, room="court")   # tips the wrong way
bed("hall1", 114.2, 122.6, -6, (114.2, 0), (115.6, .6), (119.5, .6), (121, 1), (122.6, 0), room="ware"); T("creakw", 115.2, -6, 1.35, 4, -4, "ware"); H("box", W(31, "three") - .15, -4, 2.3, room="ware", semi=3); M("rope", W(31, "three") + .25, -11, 2.3, room="ware")
H("breaker", L(32) + .15, -2, -2, room="ware", wet=.5); H("breaker", L(32) + .55, -4, 3, room="ware", wet=.5, semi=-2); H("crate", L(32) + 1.0, -7, -4, room="ware", wet=.5, semi=-3); H("crate", W(32, "wholesale") + .1, -5, 3, room="ware", wet=.45, semi=-1)     # the lights come on over the crates
bed("office1", 121.2, 132.9, -9, (121.2, 0), (122.8, 1), (131.4, 1), (132.9, 0), lp=4200); T("page", 122.1, -7, 1.35, 1, -1); H("folder", land(L(33) - .5, .9), -3, 0); _c = W(34, "spent") - .5
for i in range(0, 12, 2): H("coin", land(_c + i * .05, .6), -6, (i % 4 - 1.5) * 2.3, semi=-3)
for i in range(6): H("abacus", W(34, "half") - .15 + i * .05, -5, (i % 4 - 1.5) * 2.3)
for i in range(2): H("abacus", W(34, "two") + .02 + i * .09, -3, (i - .5) * 4, semi=-2)
bed("wind1", 131.4, 140.0, -5, (131.4, 0), (133, 1), (138, 1), (140, 0)); T("riffle", 132.5, -4, 1.4, 5, -5, "void"); M("flutter", 134.3, -5, -1, 5, d=2.5, room="void"); M("flutter", 136.0, -7, -1, -5, d=2.5, room="void"); M("flap", 135.1, -11, 4, room="void", semi=5)
for i in range(5): H("tkey", land(W(36, "trillion") - 1.1 + i * .17, .55), -4 + .7 * i, -2 + i, room="void", semi=-i * .8)                                                      # a trillion, row by row
bed("room2", 138.8, 162.4, -13); T("stear", 139.62, -6, 1.35, 1, -1, semi=-2); M("riffle", 139.9, -9, -3, 3, d=1.6); _t = W(37, "fourteen"); cap(W(37, "supreme") - .2)
[M("stear", _t + .35 + .32 * i, -8, (-3, 3, 0)[i], semi=(2, 0, 4)[i]) for i in range(3)]; H("tkey", _t + .1, -5, 0)
T("page", 145.55, -5, 1.35, 5, -5, "desk"); H("rubber", W(38, "no") + .05, -1, 2, semi=-1); M("pslide", peak(L(39) - .45, 1.9), -4, 0, 0, d=1.9, semi=-2)
_p = W(41, "paste"); _b = W(41, "bring"); [M("marker", t, g, -3, 1, d=.9, dur=.8) for t, g in ((L(41) + .25, -8), (_p + .1, -8), (_b + .2, -7))]                                 # a pen follows the rule, line by line
bed("court1", 161.0, 169.8, -9, (161, 0), (162.4, 1), (168.4, 1), (169.8, 0)); T("folder", 162.0, -5, 1.3, 1, -1, "court"); _f = W(42, "fortythree")
for i in range(43):
    t = 162.25 + (_f + .25 - 162.25) * (i / 42) ** .60 + .21
    if i % 3 == 0 or i > 38: H("folder", t, -6 + (3 if i == 42 else 0) - (2 if 6 < i < 38 else 0), rng(i, -1.5, 1.5), room="court", semi=rng(i, -2.5, 2.5, 1) + i * .04, wet=.2)
H("gavel", _f + .62, -2, 0, room="court", wet=.45)
bed("hall1", 168.2, 178.8, -12, lp=1200); T("cloth", 169.2, -7, 1.35, -5, 5, "void"); _g = W(43, "gift"); _s = L(44); M("knife", _g + .2, -3, 1.6, room="void"); M("pslide", peak(_s - .75, 1.5), -6, -2, 3, d=1.5, room="void"); H("pat", _s + .72, 0, 0, room="void", semi=-5)     # the string is cut
M("drawer", peak(L(45) - .5, 1.2), -7, 0, room="store"); M("till", W(45, "money") - .2, -2, 0, room="store")                                                                             # the till, and it opens empty

# ================================================ 4. Why pay (178-266) ================================================
bed("street1", 177.0, 187.9, -7, (177, 0), (179, 1), (186.8, 1), (187.9, 0)); bed("birds2", 177.0, 187.9, -13, (177, 0), (179, 1), (186.8, 1), (187.9, 0)); T("cloth", 178.1, -7, 1.4, 1, -1, "street"); _s = W(47, "stamps")
M("flap", _s - .2, -3, -2, room="street"); M("rope", _s + .4, -11, -2, room="street")
bed("store2", 186.8, 196.4, -8, (186.8, 0), (188.2, 1), (195, 1), (196.4, 0)); M("sbell", 187.75, -6, 0, room="store"); _j = W(48, "jumped") - .25
[H("bag" if False else "box", 187.5 + i * .16, -9, (i % 5 - 2) * 2, room="store", semi=-2) for i in range(3)]; [M("bag", land(_j + i * .13, .7), -5 + i * .5, -3 + 2 * i, room="store", semi=i * .7) for i in range(4)]; M("till", W(48, "forty") + .05, -5, 1, room="store")
T("cart", L(49) + .3, -5, 1.6, 5, -5, "store"); _n0 = L(49) - .30; _s = W(49, "stamp") - .35
for i, f in enumerate(("box", "can", "glass", "box", "can", "bag", "can", "box")): (M if f == "bag" else H)(f, land(_n0 + i * .30, .6), -5 + .2 * i, (-1.9, .75, 2.7, -.9, 1.1, -.5, 1.5, -.1)[i], room="home", semi=i * .3)
H("pat", land(_s - .1, .6), 0, .6, room="home"); H("glass", _s + .5, -10, 0, room="home", semi=-7); H("glass", _s + .95, -14, 0, room="home", semi=-7)                         # one stamp, and the pile rocks
bed("street2", 195.0, 205.4, -7, (195, 0), (196.8, 1), (204, 1), (205.4, 0)); T("cloth", 196.0, -6, 1.3, 5, -5, "street"); _a = W(51, "answered")
for i in range(22): H("step", L(50) - .1 + i * .235 + rng(i, 0, .08), -9 - (abs(i - 11) * .25), -3.5 + 6 * i / 22 + rng(i, -1, 1, 2), room="street")                                      # they cross the road
M("flap", _a - .05, -4, 0, room="street"); [M("flap", W(51, "stamps") - .15 + i * .2, -6, (-3, 3, 0)[i], room="street", semi=-1.5 * i) for i in range(3)]
_w = [W(52, k) for k in ("gold", "top", "blue", "plaid")]
for i, w in enumerate(_w): H("rubber", land(w - .42, .55), 1, (0, 0, 0, 0)[i], room="ware", semi=(-1, -3, -4.5, -6)[i], wet=.3); i and M("pslide", w - .3, -9, (-3, 3, -3)[i - 1], (3, -3, 3)[i - 1], room="void", d=.8)     # four brands, four thumps
T("creakw", 209.95, -8, 1.1, 1, -1, "home"); M("page", peak(L(53) + .15, 1.0), -7, -5, 0, d=1.0, room="home"); M("news", L(54) + .30, -11, 0, room="home", semi=3); [H("cup", land(208.9 + c * .12, .7), -3, (-3.3, 0, 3.3)[c], room="home") for c in range(3)]; bed("room1", 209.0, 217.9, -13)
for i, (a, b) in enumerate(((0, 1), (1, 2), (0, 2), (1, 2), (0, 1))): M("cupsl", 210.2 + i * .62 + .3, -4, (a - 1) * 3.3, (b - 1) * 3.3, d=.6, room="home")                          # the shell game
[H("cup", W(54, "giving") - .25 + c * .14 + .1, -6, (-3.3, 0, 3.3)[c], room="home", semi=4) for c in range(3)]; H("pat", W(54, "stamps") + .1, -3, 0, room="home", semi=-4)
bed("room2", 216.6, 227.3, -13); T("page", 217.5, -6, 1.3, -5, 5); _o = W(55, "one") - .15; _f = W(56, "fortyseven") - .55
[H("abacus", 217.05 + i * .10, -11, -4 + i, semi=-2) for i in range(9)]; H("abacus", _o + .2, 1, 0, semi=-3); H("tkey", _o + .28, -7, 0)
for k in range(1, 47, 2): H("abacus", _f + (k - 1) * .022 + .12, -7 + .10 * k, rng(k, -4.5, 4.5), semi=-1 + .08 * k)                                                                      # one shop in a hundred, then forty-seven
H("tkey", _f + 1.3, -4, 2)
bed("street1", 226.6, 237.9, -8, (226.6, 0), (228, 1), (236.4, 1), (237.9, 0), semi=-1); T("flap", 227.05, -1, 1.5, 0, 0, "street", semi=-4); group("step", [227.5 + i * .19 for i in range(10)], -11, None, "street")
M("squeak", L(58) + .3, -13, -3, room="street"); M("flap", W(59, "disappears") + .2, -11, 3, room="street", semi=2); H("folder", land(W(59, "bill") - .35, .75), 0, 0, room="street", semi=-3)                       # the bill lands
bed("room1", 236.4, 248.6, -13); T("pslide", 237.45, -5, 1.3, 1, -1); M("page", W(61, "dollar") - .4, -7, 0, semi=2); M("coins", W(61, "the") + .35, -3, -2, 2, d=1.2)
M("cslide", W(61, "over") + .2, -7, 0, -2.7); H("coin", land(W(61, "over") - .15, .95, HERO), 0, -2.75); M("marker", W(61, "kept") + .05, -10, 0, dur=.6); [H("coin", land(W(62, "more") - .25 + i * .15, .95, HERO), 0, (1.75, 3.55)[i]) for i in range(2)]
bed("street2", 247.2, 258.2, -8, (247.2, 0), (248.8, 1), (255, .8), (258.2, 0)); T("cloth", 248.2, -7, 1.3, -5, 5, "street"); _d = W(64, "did"); _l = W(65, "lost")
H("snap", _d - .2, -3, -3, room="street"); M("flap", _d + .45, -5, -2, room="street"); H("plank", _d + 1.22, -1, 0, room="street"); H("plank", _d + 1.42, -8, 1, room="street", semi=2)
for i in range(18): H("step", _l + i * .17 + rng(i, 0, .07), -7 - .35 * i, (-1 if i % 2 else 1) * (1 + .3 * i), room="street")                                                                 # eight of ten walk off
M("off", _l + .7, -7, 0, room="street")
bed("store1", 256.6, 266.8, -11, (256.6, 0), (258.4, 1), (265.6, 1), (266.8, 0), lp=3000); T("news", 257.75, -8, 1.3, 1, -1, "store"); _s = L(66); _c = W(66, "carrying")
H("crate", land(_s - .15, .7), -3, -3, room="store"); H("crate", land(_c - .15, .7), -2, 3, room="store", semi=-1); M("creakw", _c + .5, -5, 0, room="store", semi=-2)                                       # squeezed from both sides
T("pslide", L(67) + .5, -7, 1.6, 0, 0, "store", semi=-3); M("pslide", peak(W(67, "put") - .15, 1.35), -4, 0, room="store"); H("gun", W(67, "put") + 1.05, 0, 0, room="store")                                  # the bill goes behind the price

# ================================================ 5. Did stamps make food cost more (266-326) ================================================
bed("office2", 265.0, 274.2, -11, (265, 0), (267, 1), (273, 1), (274.2, 0), lp=3600); T("rope", 266.2, -7, 1.4, 5, -5, "store"); M("pslide", peak(266.35, 1.0), -7, -4, 0, d=1.0, room="store"); M("page", peak(266.70, 1.0), -6, 4, 0, d=1.0, room="store", semi=-2); H("pat", 267.62, -6, 0, room="store", semi=-4)
M("rope", W(69, "more") + .1, -10, 0, room="store"); T("page", W(70, "department") + .1, -7, 1.6, 0, 0); H("folder", land(W(70, "department") - .7, .95), -2, 0)
bed("office1", 273.0, 287.9, -10, (273, 0), (274.4, 1), (286.4, 1), (287.9, 0), lp=4200); T("stear", 273.75, -8, 1.3, 1, -1, semi=-4); _c = W(71, "compared") - .4
for i in range(21): H("key", 273.5 + i * .085 + .3, -7 - rng(i, 0, 2), (i % 3 - 1) * 3, room="desk")                                                                                               # twenty-one cities, typed on the map
M("coins" if False else "cslide", _c + .7, -9, 0); M("drawer", _c + 1.0, -8, -2, 2, d=1.4, semi=-2); M("creakm", L(73) - .1, -11, 0, semi=5); H("tkey", L(73) + .3, -2, 0); M("marker", L(73) + .7, -8, -2, dur=.7)          # the lens closes in on the difference
bed("room2", 286.6, 304.0, -13); T("page", 287.35, -6, 1.3, 5, -5); H("book", land(W(74, "put") - .5, .85), -2, 0); H("key", W(75, "hundred") - .1, -5, 2.4); H("key", W(75, "comes") + .1, -5, 2.4)
_s = W(75, "seventytwo") - .4; M("marker", W(75, "comes") + .3, -8, -4, 4, d=.8, dur=.8); [H("coin", land(_s + .1 + i * .12, .65), -1.5, (-2.3, -.2, 1.1, -.4, 2.5)[i], semi=(-3, 2, 1, 4, 3)[i]) for i in range(5)]       # seventy-two cents: five coins
T("pslide", L(76) + .45, -8, 1.6, 0, 0, semi=-2); _s = W(76, "seventytwo") - .1; [H("coin", land(_s + i * .12, .65), -6, -3 + .5 * i, semi=(-3, 2, 1, 4, 3)[i] + 1) for i in range(5)]; [M("page", land(W(76, "three") - .15 + i * .14, .65), -6, 2.6, semi=1 + i) for i in range(3)]
_w = W(77, "winning") - 1.5; _k = L(78) - .2; T("chain", 299.35, -5, 1.4, 1, -1, "home"); M("creakm", _w + .7, -7, 1, room="home"); M("chain", _w + 1.4, -11, 3, room="home")
H("knock", _k + .10, 0, -3, room="home", semi=-4); H("pan", _k + .16, 0, -3.5, room="home"); M("chain", _k + .45, -4, 0, room="home"); H("coin", _k + .35, -5, -4, room="home"); H("coin", _k + .52, -9, -3.6, room="home")       # something knocks the scale; the music stops with it
bed("wind2", 303.6, 316.4, -9, (303.6, 0), (305.6, 1), (314.6, .8), (316.4, 0)); T("news", 304.85, -4, 1.4, 5, -5); M("news", 305.9, -9, 2)                                                                                 # a map unfolds
H("folder", land(W(79, "university") - .5, .9), -3, 0); H("rubber", W(79, "four") - .08, 0, 0, semi=-3); T("pslide", L(80) + .5, -8, 1.6, 0, 0); _t = W(80, "three") - .3; _f = W(80, "four") - .3
[M("page", land(_t + i * .12, .65), -7, -2.6, semi=1 + i) for i in range(3)]; [M("page", land(_f + .05 + i * .12, .65), -6, 2.6, semi=-i) for i in range(4)]; [H("coin", land(_f + .55 + i * .1, .6), -3, 1.2 + i, semi=(-3, 2, 1, 3)[i]) for i in range(4)]
bed("room1", 314.8, 327.0, -13); T("cloth", 315.95, -9, 1.3, 0, 0); [H("folder", 316.3 + i * .16, -6, (-2.5, 2.7)[i]) for i in range(2)]; M("pslide", L(82) + .3, -6, 2, 4, d=1.2); M("marker", W(82, "saver") + .1, -9, -3, 3, dur=.8)
T("cloth", L(83) + .4, -6, 1.8, 5, -5, "void", semi=-2); [H("step", L(83) - .1 + i * .28, -7, 3 - i, room="void", semi=-2) for i in range(5)]

# ================================================ 6. The shopper behind you (326-394) ================================================
bed("queue1", 324.8, 335.8, -9, (324.8, 0), (326.6, 1), (330, .8), (332, .3), (335.8, 0), lp=3200, room="store"); T("cart", 326.05, -9, 1.5, 6, -6, "store"); M("cloth", W(84, "behind") - .1, -7, 1, -3, room="store")                    # we step back to her
T("pslide", L(85) + .35, -9, 1.8, 0, 0, "void", semi=-4); _m = W(85, "milk") - .35; _b = W(85, "bread") - .35; _p = W(85, "prices") - .75
[H("box", land(_m + r * .1, .7), -5 - r, -1.4, room="home", semi=-3) for r in range(2)]; [M("bag", land(_b + r * .1, .7), -8 - r, 1.7, room="home") for r in range(2)]
for r in range(2): [H("gun", land(_p + i * .14 + r * .08, .6), -4, (-1.4, 1.7)[i], room="store") for i in range(2)]                                                                                                         # the same four price tags
[H("pat", land(W(86, "stamps") - .55 + i * .12, .65), -4, 4.3, room="home") for i in range(3)]                                                                                                                                 # stamps for one; nothing for the other
_y = W(87, "seventytwo") - .55; _h = W(87, "goes") - .3; T("breaker", 335.5, -9, 1.2, 0, 0, "store"); M("cloth", _h + .25, -7, -2.7, d=.8, room="store"); bed("neon1", 334.8, 345.8, -17, room="store")
for i in range(5): H("coin", _y + i * .13 + 1.08, -1, 2.9, room="store", semi=(-3, 2, 1, 4, 3)[i], wet=.3)                                                                                                                     # her coins go into the same till
M("drawer", _y + 1.9, -5, 2.9, room="store"); M("leave", _h + 1.3, -4, -3, -5, d=2.6, room="store", wet=.4, dur=3.4)                                                                                                            # and she walks away
_g = L(88) - .5; _a = W(88, "charges") - .4; T("pslide", _g + .9, -8, 1.8, 5, -5, "store"); H("box", land(_g + .1, 1.0), -4, 0, room="store", semi=2); M("squeak", _g + 1.0, -14, 0, room="store"); [H("pat", land(_a + i * .12, .7), -3, (i - 2) * 2.1, room="store", semi=-5) for i in range(5)]
bed("queue1", 344.2, 351.4, -12, (344.2, 0), (346, 1), (349.4, 1), (351.4, 0), lp=2200, room="void"); T("cloth", 345.2, -7, 1.4, 1, -1, "void"); group("step", [345.3 + i * .16 for i in range(12)], -9, [-3 + .6 * i for i in range(12)], "void", drop=.3)
bed("cricket1", 349.6, 360.8, -10, (349.6, 0), (351.6, 1), (359.2, 1), (360.8, 0)); bed("night1", 349.6, 360.8, -13, (349.6, 0), (351.6, 1), (359.2, 1), (360.8, 0)); _h = L(90) - .45; T("page", _h + .8, -9, 1.8, 0, 0, "void", semi=-3)
[H("knock", _h + .55 + i * .11, -12, -4 + 1.1 * i, room="street") for i in range(8)]; _1 = W(91, "one") - .5; _2 = W(92, "one") - .5
for k in range(7): H("breaker", _1 + k * .07 + .25, -9, rng(k, -4, 4), room="street", semi=5)                                                                                                                                   # seven houses go dark
for k in range(9): H("lamp", _2 + k * .06 + .25, -4, rng(k, -4, 4, 2), room="street")                                                                                                                                           # nine light up
bed("room2", 359.4, 396.0, -14); T("page", 360.35, -7, 1.35, 5, -5); H("folder", land(L(93) - .65, .9), -4, 0); T("pslide", L(94) + .2, -9, 1.6, 0, 0)
_tm = [w[0] for w in J["lines"][93]["words"]]
for i, a in enumerate(_tm): H("key", a - .05, -6.5 + (2.5 if i == 7 else 0), -4 + 8 * ((i % 4) / 3), room="desk"); len(_tm) - 1 == i and H("tbell", a + .75, -8, 4)                                                                    # one careful sentence, typed word by word, with no music
T("folder", 369.6, -7, 1.3, 1, -1); H("book", land(369.1, .9), -3, 0); H("rubber", W(95, "rough") - .1, -2, 0, semi=-1); [H("pat", land(W(95, "numbers") - .35 + i * .16, .7), -3, (-3, 0, 3)[i], semi=-3) for i in range(3)]
_s = L(96) - .3; _a = L(97) - .25; _e = W(97, "everybody") - .35; M("drawer", _s + .55, -6, -2.7, semi=-3); H("tkey", W(96, "two") + .1, -4, -2.7); M("knife", _a + .35, -4, -2.7); [H("coin", land(W(97, "seventy") - .2 + i * .13, .65), -1, 1.1 + 1.6 * i, semi=(-3, 2, 1)[i]) for i in range(3)]
group("step", [land(_e + .15 + i * .1, .65) for i in range(6)], -8, [.35 + (i % 3) * 1.95 for i in range(6)], "home")
_r = W(98, "almost") - .4; M("pslide", _r + .25, -6, -2.7, 0, d=1.3, semi=-3); H("box", _r + .85, -5, 0, semi=-4); _s = L(99) - .35; _p = W(99, "profit") - .4; H("crate", land(_s + .1, .85), -7, -2.5, room="home"); M("till", land(_p, .85), -6, 2.5, room="home")

# ================================================ 7. Down go prices (394-480) ================================================
bed("street2", 393.0, 399.6, -9, (393, 0), (394.8, 1), (398.2, 1), (399.6, 0)); T("cloth", 394.2, -7, 1.4, 5, -5, "street"); _e = W(100, "enough") - .7; H("snap", _e + .06, -1, -3, room="street"); M("squeak", _e + .45, -10, -2, room="street"); H("plank", _e + 1.45, 0, 0, room="street"); H("plank", _e + 1.66, -8, 1, room="street", semi=3)      # the sign comes down
T("flap", L(101) + .35, -7, 1.8, 5, -5, "street"); cap(W(101, "waldbaums") - .1); _q = L(102) - .85; T("pslide", _q + .9, -8, 1.8, 5, -5); M("riffle", _q + 1.0, -8, -3, 3, d=1.5)
[H("rubber", W(102, "four") - .3 + k * .12 + .2, -4, (-2.5, 2.5, 3.4, -1.5)[k], semi=k - 1) for k in range(4)]                                                                                                                   # four cards in a hundred
bed("room1", 404.4, 411.4, -13); T("flutter", 405.65, -6, 1.3, 1, -1); _t = W(103, "threw") - .3; M("pslide", _t + .55, -3, 0, -6, d=1.1, semi=-2); M("flutter", _t + .8, -3, 1, -6, d=1.2); H("book", _t + 1.45, -5, -5, semi=-2)                       # swept off the table
H("folder", land(W(103, "newspaper") - .55, 1.0), -1, 0, semi=-3); M("news", W(103, "newspaper") - .05, -4, 5, 0, d=1.0); M("news", W(103, "down") + .5, -11, 0)
T("news", 410.95, -7, 1.3, 5, -5); [H("pat", 410.65 + i * .13, -6, (-3, 2.7, -2.6, 2.9)[i], semi=-4) for i in range(4)]; _c = W(104, "climbing") - .75; [H("gun", land(_c + .15 + i * .16, .5), -1, (-1, 4.5, -.7, 4.8)[i], room="store") for i in range(4)]              # new prices, click, click
bed("protest1", 412.8, 418.0, -7, (412.8, 0), (414.6, .7), (416.2, 1), (417, .8), (418, 0), room="street"); _w = W(104, "housewives") - .55; [H("knock", _w + .4 + i * .23, -7, rng(i, -4, 4), room="street") for i in range(9)]; group("step", [_w + .5 + i * .17 for i in range(14)], -11, None, "street")
bed("home1", 416.4, 431.0, -9, (416.4, 0), (418.4, 1), (429.4, 1), (431, 0)); bed("birds1", 416.4, 431.0, -12, (416.4, 0), (418.4, 1), (429.4, 1), (431, 0)); M("bag", 417.35, -10, 0, room="home"); cap(L(105), "home"); H("glass", W(106, "one") + .05, -4, 0, room="home", semi=-6)
[H("gun", land(W(106, "four") - .35 + i * .24, .45), 0, (-1, .9, -.7, .9)[i], room="home", semi=.6 * i) for i in range(4)]; M("news", W(107, "stick") - .1, -4, 0, room="home"); H("pat", W(107, "stick") + .05, -2, 0, room="home", semi=-5)                                   # four stickers in one month
_f = W(108, "five") - 1.0; bed("neon1", 429.6, 435.0, -13, (429.6, 0), (431, 1), (_f + 1.3, .8), (_f + 1.5, 0), room="street"); bed("wind1", 429.6, 435.4, -9); T("cloth", 430.55, -8, 1.3, -5, 5, "street")
for i in range(5): H("breaker", _f + i * .26 + .2, -1, (0, -3, 3, -4.5, 4.5)[i], room="street", wet=.4, semi=-.8 * i); H("knock", _f + i * .26 + .52, -9, (0, -3, 3, -4.5, 4.5)[i], room="street")                                                                     # five chains, five switches
bed("fire1", 433.6, 445.6, 0, (433.6, 0), (435.2, .8), (440, .9), (444.6, 1), (445.6, .2)); bed("cricket1", 433.6, 440.6, -13, (433.6, 0), (435.5, 1), (438, .8), (440.6, 0)); bed("men1", 433.8, 445.4, -13, (433.8, 0), (436, 1), (444, 1), (445.4, 0), lp=2200)
T("whoof", 434.75, -2, 1.4, 0, 0, "street"); _i = [W(110, "bingo") - .7 + i * .17 for i in range(4)] + [W(110, "game") - .6 + i * .17 for i in range(4)] + [W(110, "books") - .7 + i * .15 for i in range(6)]
for i, a in enumerate(_i):
    s = -1 if i % 2 else 1
    if i % 2 == 0: M("page" if i < 8 else "flutter", a + .45, -8, 5 * s, 1 * s, d=.9, room="street")
    if i % 2 == 1: M("whoof" if i % 4 == 1 else "burnp", a + 1.12, -4, .5 * s, room="street")                                                                                                                                           # tickets, cards, books, into the fire
bed("fire2", 444.7, 451.6, -7, (444.7, 0), (445.8, 1), (449, .7), (450.4, .5), (451.6, 0), lp=2400); M("page", W(111, "one") + .45, -4, 2, -3, d=1.4, semi=-2); cap(W(111, "time"))                                                                                          # empty: the music stops here
bed("office2", 450.4, 462.8, -10, (450.4, 0), (452, 1), (461.4, 1), (462.8, 0), lp=3600); T("pslide", 451.0, -6, 1.3, -5, 5); H("folder", land(450.75, .8), -6, 0); M("marker", W(113, "irresponsible") + .2, -7, -3, 3, d=1.0, dur=.9); [H("key", t, -7, x) for t, x in ((W(113, "promise"), -2), (W(113, "lower"), 0), (W(113, "without"), 2))]
_g = L(114) - .45; T("pslide", _g + .9, -8, 1.8, 5, -5); M("drawer", _g + 1.7, -8, -2, semi=-4); H("tkey", W(114, "six") + .05, -2, 2)
bed("wind1", 461.2, 467.6, -7, (461.2, 0), (463, 1), (466, 1), (467.6, 0)); T("news", 462.35, -9, 1.3, 1, -1, "street"); _s = W(115, "several") - .75
for i in range(4): H("snap", _s + i * .28 + .05, -5, (3, -4, 0, 4)[i] * .6, room="street"); M("flap", _s + i * .28 + .4, -8, (0, -4, 4, 0)[i], room="street"); i < 3 and H("plank", _s + i * .28 + 1.25, -3 - 2 * i, (0, -4, 4)[i], room="street", wet=.3, semi=(0, -2, 1.5)[i])                 # one sign after another
bed("court1", 465.8, 476.4, -11, (465.8, 0), (467.6, 1), (472, .7), (474, .3), (476.4, 0)); T("page", 467.05, -7, 1.3, 5, -5, "court"); H("gavel", W(116, "supreme") - .15, -4, 0, room="court", wet=.5); cap(W(116, "supreme") + .5, "court")
M("marker", W(117, "gifts") - .3, -5, -1, 1, d=.7, dur=.7); [H("key", W(117, "quotation") - .25 + i * .22, -1, (-3, 3)[i], room="court", semi=-2) for i in range(2)]                                                                                              # quotation marks: two keys
bed("wind2", 475.0, 480.6, -8, (475, 0), (477, 1), (479.4, .8), (480.6, 0)); T("riffle", 475.95, -8, 1.3, 1, -1, "void"); M("flutter", W(118, "faded") + .2, -7, 0, 4, d=2, room="void", semi=-2); M("flutter", W(118, "faded") + 1.1, -11, 0, -4, d=2, room="void", semi=-4)

# ================================================ 8. The bill did not (480-517) ================================================
bed("modern1", 479.0, 486.2, -8, (479, 0), (480.8, 1), (485, 1), (486.2, 0)); H("folder", W(119, "not") - .05, -5, -2.9, room="lab", semi=-3); _p = W(120, "tap") - .15; M("pslide", peak(W(120, "today") - .35, 1.15), -6, 5, 0, d=1.1, room="lab"); H("cardp", _p + .12, -2, 2.5, room="lab"); H("beep", _p + .30, -6, 2.5, room="lab", sync=0)                    # tap, and it says yes
T("page", 485.75, -6, 1.3, 5, -5, "lab"); bed("room1", 485.0, 494.8, -13); _f = W(121, "fee") - .5; _g = L(122) - .45
for i in range(16): a = _f - .25 + i * .09 if i < 8 else _g + .25 + (i - 8) * .09; i % 2 == 0 and H("coin", a + .90, -4 + .3 * (i % 8), 0 if i < 8 else 2.6, room="lab", semi=rng(i, -2, 2))                                                                                       # the store pays, then and now
H("blip", W(121, "one") - .1, -5, 0, room="lab"); M("cslide", W(121, "most") + .15, -8, 0, room="lab"); H("pat", _g + 1.1, -4, 2.6, room="lab", semi=-3)
bed("modern2", 493.2, 504.0, -9, (493.2, 0), (495, 1), (502.6, 1), (504, 0)); T("cloth", 494.4, -8, 1.3, 1, -1, "lab"); H("blip", W(123, "cant") - .1, -4, 0, room="lab", semi=-3); _m = L(124) - .4; _b = W(124, "behind") - .35
[H("step", _m + .18 + i * .30, -5 - i, -5 + i * .9, room="lab") for i in range(3)]; [H("step", _b + .18 + i * .30, -5 - i, 6 - i * 1.1, room="lab", semi=2) for i in range(3)]; M("page", peak(_m + .35, 1.0), -7, -5, -2.7, d=1.0, room="lab"); M("pslide", peak(W(124, "cash") - .5, 1.0), -7, 5, 2.7, d=1.0, room="lab", semi=2)
H("blip", W(124, "same") - .1, -4, 0, room="lab"); H("beep", W(124, "gets") - .42, -11, -2.7, room="lab", semi=3, sync=0); H("knock", W(124, "no") - .10, -5, 2.6, room="lab", semi=-3)                                                           # points for one; a dull knock for the other
bed("room2", 502.6, 517.4, -13); T("page", 503.5, -7, 1.3, 5, -5, "lab"); H("tkey", W(126, "thirty") - .08, -2, 0, room="lab"); H("tkey", W(126, "billion") - .08, -1, 0, room="lab", semi=-3)
M("coins", W(127, "cash") + .55, -3, -2, 1, d=1.6, room="lab"); M("coins", W(127, "to") + .45, -4, 2, -1, d=1.6, room="lab"); M("coins", W(127, "credit") + .25, -5, 0, 3, d=1.6, room="lab"); M("pslide", peak(L(127) - .25, 1.1), -7, -5, 0, d=1.1, room="lab", semi=-2); M("page", peak(W(127, "to") - .45, 1.1), -7, 5, 0, d=1.1, room="lab")                                    # money moves upstairs

# ================================================ 9. The price (517-548) ================================================
bed("fridge1", 515.6, 548, -9, (515.6, 0), (518, 1), (537, 1), (541, .45), (546, .3), (547.8, 0), lp=1600, room="void"); bed("perk1", 516.8, 522.6, -13, (516.8, 0), (518.4, 1), (521, 1), (522.6, 0), room="void", lp=4200)                                                      # the pot again, alone in a dark shop
H("lid", 517.55, -4, 0, room="void", wet=.4); _s = L(129) - .55; _c = L(130) - .45; H("breaker", _s + .65, -2, -3, room="void", wet=.4); H("pat", W(129, "paid") - .12, 0, -2, room="void", semi=-6, wet=.35)
H("breaker", _c + .1, -5, 3, room="void", wet=.4, semi=-1); _l = W(130, "lost") - .4
for i in range(11): H("step", _l + .15 + i * .19, -7 - .5 * i, 2.5 - .6 * i, room="void", wet=.4)
M("off", _l + .8, -8, 3, room="void", wet=.4); T("cloth", 527.05, -9, 1.5, 5, -5, "void", semi=-3); _f = W(131, "few") - .5; _n1 = W(131, "never") - .5
for i in range(22):
    t = _f + i * .17 + 1.02
    if t < 533.5: H("coin", t, -3 - .22 * i, -1.5 + rng(i, 0, 1.4), room="void", wet=.35, semi=rng(i, 2, 5, 4))                                                                                                                                          # a few cents at a time
M("cloth", _n1 + .15, -9, -2.5, d=.8, room="void", wet=.4); M("leave", _n1 + 1.3, -6, -3, -6, d=2.6, room="void", wet=.5, dur=3.0)                                                                                                                                                                                    # her steps again
T("creakw", 533.75, -10, 1.5, 5, -5, "void"); M("marker", W(132, "price") - .05, -9, -1, 1, room="void", dur=.7)
_e = W(133, "everything") - .55; ds = sorted((math.hypot(c, r), c, r) for r in range(-4, 5) for c in range(-3, 4) if (r, c) != (0, 0))
for i, (d, c, r) in enumerate(ds):
    if i % 3 == 0: H("gun", _e + .10 * d + .30 + rng(i, 0, .05), -4 - 1.6 * d, c * 1.6, room="void", wet=.3, semi=rng(i, -1, 2, 6))                                                                                                                       # a tag gun, on every shelf in the shop
if missing: print("NO SOUND YET:", sorted(missing))

# ================================================ music ================================================
t = np.arange(N) / SR; track = level(stereo(read("music.wav" if os.path.exists("music.wav") else "music.flac")), -20); BEATS = np.array(json.load(open("music.json"))["beats"]); music = np.zeros((N, 2))
def put(a, b, at, m, fi=.35, fo=1.2, g=0., lp=None):
    """Film a..b plays the track so that its moment m falls on film second `at`. The entry is moved to the nearest beat."""
    off = at - m; k = BEATS[np.abs(BEATS - (a - off)).argmin()]; a = max(0, k + off - .02); i0, i1 = int(a * SR), int(min(b, DUR) * SR); j = int((a - off) * SR); x = track[j:j + i1 - i0]; i1 = i0 + len(x); x = flt(x, hi=lp) if lp else x.copy()
    u = np.arange(len(x)) / SR; e = np.clip(u / fi, 0, 1) * np.clip((len(x) / SR - u) / fo, 0, 1); music[i0:i1] += x * (np.sin(e * np.pi / 2) * db(g))[:, None]; print(f"music {a:6.1f} to {i1 / SR:6.1f} s: track {a - off:5.1f} to {a - off + len(x) / SR:5.1f}")
_boom = W(21, "exploded") - .05
put(.9, L(24) + .1, _boom, 75.9, fi=.5, fo=1.6)                                                          # the theme; the lift falls on "exploded"; it leaves before "somebody had been charged"
put(L(26) - .1, W(45, "money") + 1.0, L(44) + .35, 173.8, fi=.5, fo=.9)                                   # follows the money back; its hush falls on "a lot of stamps never made it back" and "not yours"
put(L(47) - .35, W(59, "bill") - .15, L(47), 76.0, fi=.15, fo=.35)                                        # the stamp war; stopped by the bill
put(257.9, L(78) - .08, W(77, "winning") - 1.4, 173.9, fi=.8, fo=.10)                                     # weighing it; cut dead when the scale is knocked
put(L(83) - .5, 361.2, 326.0, 2.0, fi=1.8, fo=2.6, g=-2.5, lp=3600)                                       # the shopper behind you: the first bars again, far away
put(371.4, W(112, "empty") + .02, W(103, "down"), 75.95, fi=1.6, fo=.12)                                  # restless; the lift is DOWN GO PRICES; stops on "empty"
put(L(114) - .1, 479.8, W(117, "quotation") - .3, 134.0, fi=1.0, fo=3.0, g=-1)                            # the bass drops out for the quotation marks
put(L(120) - .1, 517.2, W(123, "cant"), 152.4, fi=1.0, fo=1.6, g=-1.5)                                    # today, cooler
put(518.6, DUR, 541.0, 193.95, fi=1.4, fo=.4, g=-1)                                                       # and its own ending under the last picture

# ================================================ mix ================================================
def even(v):
    """Small words the voice almost swallows ("and", "but") come up a little; nothing else moves."""
    W_ = [w for l in J["lines"] for w in l["words"] if w[1] - w[0] > .02]; R = [10 * np.log10((v[int(a * SR):int(e * SR)] ** 2).mean() + 1e-12) for a, e, _ in W_]; m = np.median(R); g = np.zeros(N)
    for (a, e, _), r_ in zip(W_, R): g[int(a * SR):int(e * SR)] = np.clip((m - 4 - r_) * .7, 0, 7)
    return v * db(smooth(g, 35))[:, None]
def soft_s(v):
    """De-esser: only the hiss of a sharp s comes down, and only while it is sharp."""
    h = flt(v.mean(1), 4800); e = np.sqrt(np.maximum(smooth(h ** 2, 4), 1e-12)); top = np.percentile(e[e > 1e-4], 93); g = np.minimum(1, (top / np.maximum(e, 1e-9)) ** .75); return v - flt(v, 4800) * (1 - smooth(g, 3))[:, None]
V = soft_s(even(voice_chain(read("voice_film.wav"), N, air=.26))); said = np.zeros(N); [said.__setitem__(slice(max(0, int(a * SR) - 1500), int(e * SR)), 1.) for l in J["lines"] for a, e, _ in l["words"]]
act = np.maximum(speaking(V), np.clip(smooth(said, 90), 0, 1))                                      # everything else also makes way for the quiet words
q = keys((0, 1), (L(93) + .5, 1), (L(94) - .2, .75), (369.4, .75), (371, 1), (DUR, 1))(t)[:, None]                                    # the quoted sentence stands almost alone
music = make_way(music * q, act, .66, .40); beds = make_way(S.render("bed"), act, .66, .30); fx = make_way(limit(S.render("fx"), .42, .0015), act, .62, .26)
master(dict(voice=.50 * V, music=.42 * music, beds=.52 * beds, foley=.80 * fx), "mix.wav", ".mix", solo=S.solo, fade_out=.6)
