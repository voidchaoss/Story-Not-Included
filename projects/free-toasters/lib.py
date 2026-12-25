"""Shared by all chapters: the pictures, the look, and the few objects that come back (toaster, red line, tags)."""
from kit import *

GREEN, LEDGER, BRASS, VAULT = "#1f3a31", "#e9dfc4", "#b58a4a", "#0f1311"
INK, CREAM, RED = INKS["ink"], INKS["cream"], INKS["red"]
SH = (.22, -.32, 24, .5, -.5); SOFTSH = (.4, -.6, 46, .45, -.8)
STEEL, WARM, COLD, NIGHT = (.88, .955, 1.035), (1.10, .99, .82), (.88, .97, 1.04), (.80, .84, 1.02)      # tints that pull black and white archive pictures into one world

def pictures():
    """Every photograph once, with its grading."""
    s = lambda n, scale=1., **k: image(n, "set/" + n, scale=scale, **{"pad": 0, **k})
    s("hear72", .9, tint=WARM, gain=.92, gamma=1.12); s("senate", .8, tint=WARM, gain=.8, gamma=1.2); s("senate2", .7, tint=WARM, gain=.8, gamma=1.2); s("teller", .9, tint=(1.08, .99, .84), gain=.86, gamma=1.15); s("crowd33", .8, tint=STEEL, gain=.9, gamma=1.15)
    s("vault", tint=COLD, gain=.85, gamma=1.15); s("fedvault", .8, tint=COLD, gain=.85, gamma=1.15); s("dome", .85, tint=(1.05, .99, .88), gain=.95, gamma=1.1); s("hall", .85, tint=WARM, gain=.85, gamma=1.15)
    s("chicago", .9, gain=1.15, gamma=.95, sat=1.05); s("aisle76", .8, tint=COLD, gain=.9, gamma=1.1); s("check80", .8, tint=COLD, gain=.9, gamma=1.1); s("byob74", .8, tint=COLD, gain=.9, gamma=1.1); s("seniors", .85, tint=WARM, gain=.92, gamma=1.1)
    s("kitchen", .85, gain=1.15, gamma=.95, sat=.75); s("peoples", .85, tint=WARM, gain=.8, gamma=1.2); s("tellers2", .8, tint=WARM, gain=.9, gamma=1.15); s("teller95", .85, tint=WARM, gain=.8, gamma=1.2); s("boston5", sat=.8, gain=.95); s("wall27", .8, tint=STEEL, gain=.9, gamma=1.1)
    s("marble", .9, tint=(1.06, .99, .86), gain=.92, gamma=1.1); s("springfield", tint=WARM); s("seamen", tint=WARM); s("outlet", gain=1.05, sat=.8); s("doc_act", .9, pad=60); s("doc_frb", pad=60); s("doc_memo", pad=60); s("tv81", .8, tint=WARM, gain=.8, gamma=1.2); s("super57", .8, tint=WARM, gain=.9)
    c = lambda n, scale=1., f=None, **k: image(n, "cut/" + (f or n), scale=scale, **{"pad": 60, **k})
    for n in ("toA", "toA_mid", "toA_front"): c(n, contrast=.06); c(n.replace("toA", "toG"), .7, n, tint=(.80, .80, .56), sat=.62, contrast=.05); c(n.replace("toA", "toO"), .7, n, tint=(1.10, .84, .56), sat=.85, contrast=.05)          # the same toaster in avocado and harvest gold light
    c("toB", 1., "toB0", contrast=.1, gain=1.1); c("toastS"); c("billS"); c("car", 1., "car0", contrast=.08); c("eldo", 1., "eldo0"); c("proxmire", .8, tint=WARM); c("patman", .8, "patman0", tint=WARM, gain=.92, gamma=1.12); c("dog", 1., "dogF", contrast=.04); c("hatbox"); c("case", 1., "case0"); c("lens", 1., "lens0")
    c("umb", 1., gain=1.25); c("bow", 1., "bow0"); c("bankA", .8, sat=.75, pad=80); c("bankB", .85, "bankB2", sat=.8, pad=80); c("bankD", 1., tint=WARM, pad=80); c("vaultdoor", tint=COLD, gain=.85, gamma=1.15); c("coin", contrast=.05); c("bill"); c("plug", .8, "plug3", gain=.95); c("capitol", .9, sat=.8, pad=100); c("seniorW", .8, tint=WARM, gain=.92, gamma=1.1)
    c("tvset", tint=(1.08, .98, .84), contrast=.05); c("crowdL", tint=STEEL, gain=.8, gamma=1.15, pad=120); c("crowdM", tint=STEEL, gain=.8, gamma=1.15, pad=120); c("crowdR", tint=STEEL, gain=.8, gamma=1.15, pad=120)
    # light, shadow, plain paper and the red line: marks, not pictures
    paint("glow", disc("#ffffff", 512, soft=.8), mark=True); paint("blob", disc("#000000", 512, soft=.55), mark=True); paint("speck", disc("#cfd6dc", 96), pad=50, mark=True)
    paint("wallG", paper(GREEN, 1200, 1800, 5, .02), mark=True); paint("wallC", paper(LEDGER, 1200, 1800, 6, .022), mark=True); paint("wallK", paper(VAULT, 1200, 1800, 7, .012), mark=True)
    y, x = np.mgrid[0:256, 0:64].astype("f4"); u = np.abs((x + .5) / 32 - 1); e = np.clip((.94 + .05 * np.sin(y / 256 * 6.283 * 3) - u) * 14, 0, 1); paint("red", np.dstack([np.broadcast_to(rgb(RED), (256, 64, 3)) * (1 - .12 * u[..., None] ** 2), e]), pad=6, wrap=True, mark=True)
    paint("cream", np.dstack([np.broadcast_to(rgb(CREAM), (256, 64, 3)), e]), pad=6, wrap=True, mark=True); paint("cord", strand("#d8d2c4", twist=0), pad=6, wrap=True, mark=True)
    g = np.linspace(0, 1, 512)[:, None] * np.ones((1, 16)); paint("fall", np.dstack([np.zeros((512, 16, 3)), g ** 1.5]).astype("f4"), mark=True)                   # a dark gradient, for calm behind type
    b = np.clip(1 - np.abs(np.linspace(-1, 1, 512))[None] ** 2.2, 0, 1) * np.linspace(1, .0, 512)[:, None] ** 1.2; paint("beam", np.dstack([np.ones((512, 512, 3)), b]).astype("f4"), mark=True)

# ---------- placing things ----------
def cover(S, name, z, dist, x=0, y=0, tx=0, ty=0, fx=.5, fy=.5, extra=1.14, k=1., **o):
    """A photograph as the far wall. Never stretched, always larger than the view. (fx, fy): the spot of the picture that sits at (x, y). tx, ty: how far the camera travels."""
    hw, hh = view(dist - z); W, H = 2 * (hw * extra + tx), 2 * (hh * extra + ty); T = tex(name); a = T.cw / T.ch; w = max(W, H * a) * k; h = w / a; qx, qy = (w - W) / 2, (h - H) / 2
    S.quad(T, x + clamp((.5 - fx) * w, -qx, qx), y + clamp((fy - .5) * h, -qy, qy), z, w=w, **o)
def fall(S, y, z, w, h, op=.6, up=False): S.quad(tex("fall"), 0, y, z, w=w, h=h, op=op, sy=-1 if up else 1)
def glow(S, x, y, z, w, col="#ffffff", op=.4, h=None): S.quad(tex("glow"), x, y, z, w=w, h=h or w, tint=hexc(col), op=op, blend=1)
def blob(S, x, y, z, w, h, op=.5): S.quad(tex("blob"), x, y, z, w=w, h=h, op=op)
def specks(S, n, box, z0=-6, z1=6, op=.4, seed=0, t=0, fall_=0., size=.06, tint=(1, 1, 1)):
    """Dust at many depths: makes the travel of the camera visible."""
    for i in range(n): a, b, c = (.618 * (i + seed)) % 1, (.754 * (i + seed) + .13) % 1, (.382 * (i + seed) + .7) % 1; z = mix(z0, z1, c); S.quad(tex("speck"), box[0] + (box[1] - box[0]) * a + drift(t, i, .25), box[2] + (box[3] - box[2]) * ((b - fall_ * t * (.5 + c)) % 1), z, w=size * (.6 + a), blur=max(0, z) * 1.5, op=op * (.4 + .6 * b), tint=tint)

PX = dict(toastS=(490, 564), billS=(470, 477))                              # size of the slices in pixels of the toaster picture
SLOTS = ((326, 73, 1.), (486, 67, .92))                                  # front and rear slot of the toaster in the photograph: left end (px), size of the slice
def toaster(S, x, y, z, w, pop=(0, 0), what="toastS", kind="toA", r=(0, 0, 0), flip=False, heat=0., shadow=SH, floor=.55, dim=1., **k):
    """The real toaster in layers, so that a slice comes out from between the metal. pop: 0 inside, 1 up, per slot (front, rear). heat: glow of the coils."""
    u = w / 1170; M = (rot(*r), np.array([x, y, z], "f8")); m = -1 if flip else 1; T = (dim,) * 3; q = dict(M=M, flip=flip, tint=T, **k); whats = what if isinstance(what, tuple) else (what, what)
    if floor: S.quad(tex("blob"), .02 * w * m, -.36 * w, -.05, w=1.35 * w, h=.52 * w, op=floor, M=M)
    S.quad(tex(kind), 0, 0, 0, w=w, shadow=shadow, **q)
    for i, layer in ((1, "_mid"), (0, "_front")):
        x0, y0, s = SLOTS[i]
        if heat > 0: S.quad(tex("glow"), m * (x0 + 245 * s - 585) * u, -(y0 + 90 - 573) * u, 0, w=640 * u, h=120 * u, r=(0, 0, -20 * m), tint=hexc("#ff7a1e"), op=.9 * heat, blend=1, M=M)
        if pop[i] > .001:
            tx = tex(whats[i]); W, H = (v * s for v in PX[whats[i]]); rise_ = pop[i] * (H - 190) * (1.28 if whats[i] == "billS" else 1); X = m * (x0 + W / 2 - 585) * u; Y = -(y0 + 46 - rise_ + H / 2 - 573) * u; S.quad(tx, X, Y, 0, w=W * u, **q)
        S.quad(tex(kind + layer), 0, 0, 0, w=w, **q)
    if heat > 0: S.quad(tex("glow"), 0, .55 * w, 0, w=1.5 * w, h=1.1 * w, tint=hexc("#ff7a1e"), op=.22 * heat, blend=1, M=M)
def popup(t, t0, d=.42, over=.12):
    """A slice jumps up, a little too far, and settles."""
    return ez(t, t0, d * .62, 0, 1 + over, Bez(.12, .75, .35, 1)) - ez(t, t0 + d * .5, .5, 0, over, SOFT)
def pen(x0, x1, y, z, n=60, wob=.05, seed=1, tilt=0.): X = np.linspace(x0, x1, n); return np.stack([X, y + tilt * (X - x0) + wob * (np.sin(X * .9 + seed) + .5 * np.sin(X * 2.3 + seed * 2)), np.full(n, z)], 1)      # a line drawn by hand
def tag(S, name, x, y, z, w, rz=-3, u=1., drop=1.6, **k): S.quad(tex(name), x, y + (1 - u) * drop, z, w=w, r=(0, 0, rz * (2 - u)), op=clamp(u * 2.5), shadow=(.2, -.28, 14, .45, -.4), **k)
def cutbill(name, frac, seed=0):
    """The dollar bill cut in two along a torn edge: name + "L" and name + "R"."""
    import kit
    a = load(os.path.join(kit.ROOT, "assets/cut/bill.webp")); w = a.shape[1]; c = int(w * frac); y = np.arange(a.shape[0]); j = (np.sin(y * .11 + seed) * 3 + np.sin(y * .31 + seed * 2) * 1.6).astype(int); m = np.arange(w)[None] < (c + j)[:, None]
    for n, k in (("L", m), ("R", ~m)): b = a.copy(); b[..., 3] *= k; paint(name + n, b, pad=60, mark=True)
def pile(S, x, y0, z, n, w=6.2, step=.115, seed=0):
    """Real dollar bills lying on each other. n of them."""
    for i in range(int(n) + 1):
        f = min(1, n - i); a = (.618 * (i + seed)) % 1; S.quad(tex("bill"), x + .25 * (a - .5), y0 + step * i + 1.2 * (1 - f) ** 2, z + .3 * (((.754 * i) % 1) - .5), w=w, r=(-76, 0, (a - .5) * 9), op=clamp(f * 3), tint=(.62 + .38 * (i / max(1, n)) ** 2,) * 3) if f > 0 else None
def roll(a, b, u, fmt="{:,.0f}"): return fmt.format(mix(a, b, u))
def finish(**k): return {**dict(grain=.022, scratch=.4, bloom=.06, edge=1.), **k}

_CAP = {}
def cap(role):
    """Height of the capitals (voice: of a small letter with its ascender) as a part of the letter size."""
    if role not in _CAP: b = ImageFont.truetype(os.path.join(FONTS, TYPE[role][0] + ".ttf"), 1000).getbbox("d" if role == "voice" else "H", anchor="ls"); _CAP[role] = -b[1] / 1000
    return _CAP[role]
def stack(S, t, rows, y, z, x=0, gap=.42, on="dark", out=None):
    """Lines of type under each other, the first one with its top at y. rows: (words, role, width, start[, options]). A voice line tucks up to the foot of the big word above it: over it when one of the two is red, only touching it when both have the same colour."""
    red = [bool(q[4:] and q[4].get("key")) for q in rows]
    for i, (w, role, width, t0, *o) in enumerate(rows):
        o = dict(o[0]) if o else {}; tuck = -.10 if red[i] != red[i - 1] else .07; h = textw(w, role, width, height=o.get("height", 99)).em * cap(role); y -= h if i == 0 else h + o.pop("gap", gap if role != "voice" else tuck * h if rows[i - 1][1] == "hero" else .20 * h); o.pop("gap", None)
        line(S, t, w, role, width, x + o.pop("dx", 0), y, z, t0, on=o.pop("on", on), out=o.pop("out", out), **o)
    return y
def table(S, name, y, z0, z1, w=30, front=9, tint=(1, 1, 1), x=0):
    """A real surface, laid flat from the wall (z0) to its front edge (z1), with the front below."""
    d = z1 - z0; T = tex(name); S.quad(T, x, y, (z0 + z1) / 2, w=w, h=d, r=(-90, 0, 0), tint=tuple(1.04 * v for v in tint)); S.quad(T, x, y, z1, w=w, h=front, anchor=(.5, 0), tint=tuple(.62 * v for v in tint)); S.quad(tex("fall"), x, y, z1 + .01, w=w, h=.5, anchor=(.5, 0), op=.5, sy=-1) if 0 else None
def stand(y, w): return y + .47 * w                                       # centre of a toaster of width w that stands at height y
