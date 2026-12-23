"""What all chapters share: the cast, the look, the times of the words, and a few helpers."""
import json
from kit import *
INK, CREAM, RED = INKS["ink"], INKS["cream"], INKS["red"]; GREEN, DEEP, PAPER = "#10291f", "#0a1a14", "#eee4ce"
SH = (.25, -.35, 26, .45, -.6); SHS = (.10, -.14, 12, .42, -.2)                                        # one soft shadow for cutouts, a tighter one for flat paper
L_ = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "words.json")))["lines"]
def wt(i, w, k=0): """Start of a spoken word: line number, word, k-th time it is said."""; h = [q[0] for q in L_[i]["words"] if q[2].strip(".,?!").lower() == w.lower()]; return h[k]
def le(i): return L_[i]["end"]
def ls(i): return L_[i]["start"]
BW = dict(sat=0, contrast=.12, tint=(.985, 1., .945))
CUT = dict(pot=.95, shopper=.62, cashier=.62, clerk=.78, cust_left=.6, coat=.62, polka=.72, blond=.62, dollars=1., register=.5, milk=1.)
PRINT = ("pr_showroom", "pr_showroom2", "pr_shipping", "pr_office", "pr_fed", "pr_checkout", "pr_aisle52"); COLOR = ("pr_store42", "pr_store39", "pr_gas")
BG = ("bg_soup", "bg_cans", "bg_cans_full", "bg_frozen", "bg_busy", "bg_blond", "bg_till", "bg_gifts", "counter", "pennies", "bg_checkout74", "bg_soup_f", "counter_f", "bg_gifts_f", "bg_busy_f", "bg_frozen_f", "bg_blond_f")
def build_common():
    for n, s in CUT.items(): image(n, "cut/" + n, scale=s, pad=120, **BW)
    image("milk", "cut/milk", scale=1.6, pad=60, sat=0, contrast=.1, gain=1.25, tint=(1, 1, .96))
    for n in PRINT: image(n, "cut/" + n, scale=1., pad=70, sat=0, contrast=.1, tint=(1., .99, .94))
    for n in COLOR: image(n, "cut/" + n, scale=.8, pad=70, sat=.72, contrast=.04)
    for n in BG: image(n, "cut/" + n, scale=.55, pad=0, **BW)
    for n in ("doc_cover", "doc_p19", "doc_p20", "doc_p27", "doc_summary", "doc_mark"): image(n, "cut/" + n, scale=.85, pad=60, gain=.97, tint=(1, .985, .94))
    image("stamp", "cut/stamp", scale=1., pad=110); image("strip", "cut/strip", scale=.8, pad=6, wrap=True); image("pennies_col", "cut/pennies_col", scale=1., pad=0, wrap=True, **BW)
    for n in ("page_full", "page_some", "page_empty"): image(n, "cut/" + n, scale=.8, pad=60)
    image("gas", "cut/gas", scale=1., pad=80, sat=.8); image("terminal", "cut/terminal", scale=1., pad=90, sat=.85); image("wallet", "cut/wallet", scale=1., pad=80, sat=.5)
    paint("green", paper(GREEN, seed=5, amount=.012), mark=True); paint("cream", paper(PAPER, seed=9), mark=True); paint("glow", disc("#ffffff", 512, soft=.8), mark=True); paint("speck", disc("#e9e2c8", 96), pad=50, mark=True)
    paint("line", np.ones((16, 16, 4), "f4") * np.r_[rgb(RED), 1].astype("f4"), pad=2, wrap=True, mark=True); paint("cord", strand("#cbb98f"), pad=6, wrap=True, mark=True)
    y, x = np.mgrid[-1:1:900j, -1:1:900j].astype("f4"); r = np.hypot(x, y); a = np.arctan2(y, x); q = r + .018 * np.sin(3 * a + 1) + .012 * np.sin(5 * a); w = .028 + .014 * np.sin(a * 2 + .6); paint("ring", np.dstack([np.broadcast_to(rgb(RED), (900, 900, 3)), np.clip((w - np.abs(q - .92)) / .012, 0, 1)]).astype("f4"), pad=20, mark=True)

# ---------- helpers ----------
def cover(S, n, z, dist, x=0, y=0, travel=0, extra=1.22, up=0, **k):
    """A photograph as a far plane that always fills the view and keeps its proportions."""
    T = tex(n); hw, hh = view(dist - z); w = max(2 * (hw * extra + abs(travel)), 2 * (hh * extra + abs(up)) * T.cw / T.ch); return S.quad(T, x, y, z, w=w, **k)
def dim(S, op, x=0, y=0, z=0, w=60, h=60, c=DEEP): S.quad(S.white, x, y, z, w=w, h=h, tint=hexc(c), op=op, dof=False) if op > .002 else None
def glow(S, x, y, z, w, c=CREAM, op=.5): S.quad(tex("glow"), x, y, z, w=w, tint=hexc(c), op=op, blend=1)
def dust(S, t, x0, x1, y0=-10, y1=10, n=40, seed=0, op=.45):
    for i in range(n): z = -7 + 13 * ((i * .618 + seed * .37) % 1); S.quad(tex("speck"), x0 + (x1 - x0) * ((i * .382 + seed * .71) % 1) + drift(t, i, .3, 9), y0 + (y1 - y0) * ((i * .271) % 1) + drift(t, i + 7, .3, 11), z, w=.05 + .04 * (i % 3), blur=max(0, z) * 1.5, op=op)
def tag(S, t, n, x, y, z, w, t0, rz=-2, out=None, dur=.6, **k):
    """A paper label drops in with a small turn, casts its shadow and settles."""
    u = ez(t, t0, dur, e=SNAP); o = u * (1 if out is None else 1 - ez(t, out, .4, e=SOFT)); T = tex(n); S.quad(T, x, y + (1 - u) * 1.1, z + (1 - u) * 2.2, w=w, r=(0, 0, rz + (1 - u) * 9 + drift(t, len(n), .35)), op=o, blur=(1 - u) * 14, shadow=(.16, -.22, 14, .42, -.4), **k)
def roll(S, t, txt, role, width, x, y, z, t0, dur=1.1, on="dark", key=False, out=None, spins=9, height=99, st=.07):
    """A number that rolls to its value like a till, every digit with its own ease. After it has stopped it is a normal line of type."""
    w = textw(txt, role, width, height=height); c = hexc(INKS["red" if key else "cream" if on == "dark" else "ink"]); c = tuple(v * g for v, g in zip(c, (1.2, 1.3, 1.3))) if key and on == "dark" else c; D = [i for i, (ch, _) in enumerate(w.run) if ch.isdigit()]; end = t0 + dur + st * len(D)
    sh = dict(hero=(.1, -.16, 20, .65), info=(.05, -.06, 14, .6), mono=None)[role] if on == "dark" else None; fade = 1 - ez(t, out, .4, e=SOFT) if out is not None else 1
    if t >= end: return S.word(w, x, y, z, tint=c, shadow=sh, op=fade)
    uv = np.array([[0, 0], [1, 0], [1, 1], [0, 1]], "f4"); pitch = w.em * 1.02; a0 = ez(t, t0 - .15, .35, e=SOFT)
    for sd in ((True, False) if sh else (False,)):
        for i, (ch, gx) in enumerate(w.run):
            if ch == " ": continue
            if i in D: j = D.index(i); p = (1 - HERO((t - t0) / (dur + st * j))) * (spins + 2 * j); S0 = [(str((int(ch) - k) % 10), (p - k)) for k in range(int(p) - 1, int(p) + 3)]
            else: S0 = [(ch, 0)]
            gl = [w.f.glyph(q) for q, _ in S0]; tx0, l0, _ = w.f.glyph(ch); mid = w.ox + (gx + l0 + tx0.w / 2) * w.k
            for (q, off), (tx, l, tt) in zip(S0, gl):
                cy = -(tt + tx.h / 2) * w.k + off * pitch; hw, hh = tx.w / 2 * w.k, tx.h / 2 * w.k; o = a0 * fade * clamp(1.25 - abs(off) * 1.25); P = np.array([[-hw, hh, 0], [hw, hh, 0], [hw, -hh, 0], [-hw, -hh, 0]]) + (x + mid, y + cy, z)
                if sd: S.add(tx, P + (sh[0], sh[1], 0), uv, QT, op=o * sh[3], tint=(0, 0, 0), blur=sh[2])
                else: S.add(tx, P, uv, QT, op=o, tint=c, blur=min(10, abs(off - round(off)) * 6))
def floor_strip(S, x, y, z, w, h=.2, op=.5): S.quad(tex("glow"), x, y, z, w=w, h=h, tint=(0, 0, 0), op=op)
GX, GY = 236 / 1300, 156 / 1716                                                                         # the grid of a stamp page, as parts of the page
def cell(i, w):
    """Centre of stamp number i on a page of width w, relative to the centre of the page."""
    h = w * 1716 / 1300; return (-.5 + (60 / 1300) + GX * (i % 5 + .5)) * w, (.5 - (78 / 1716) - GY * (i // 5 + .5)) * h
def book(S, t, x, y, z, w, rz=0, n=6, op=1, sp=.07, **k):
    """A full book: a small pile of stamp pages, seen from the front."""
    for i in range(n)[::-1]: S.quad(tex("page_full"), x + i * sp, y - i * sp * .7, z - i * .05, w=w, r=(0, 0, rz + (i % 3 - 1) * .5), op=op, shadow=SHS if i in (0, n - 1) else None, tint=(1, 1, 1) if not i else (.80 - .03 * (i % 2),) * 3, **k)
