"""2.5D stage: a real perspective camera, flat cutouts at any depth, eased tracks, motion blur, focus and lens finish.

World units: 1 unit = 100 px of a full-size film (short side 1080) on the plane z=0 when the camera sits at z=18 with zoom 1.
So the frame shows 10.8 x 19.2 units in 9:16 and 19.2 x 10.8 units in 16:9.
Draw order is call order (back to front). Everything is evaluated as a pure function of time.
"""
import ctypes, math, os
import cv2, numpy as np, uharfbuzz as hb
from PIL import Image, ImageDraw, ImageFont

D0 = 18.0
_dir = os.path.dirname(os.path.abspath(__file__))
_home = os.environ.get("VIDEO_HOME", os.path.expanduser("~/.cache/video-studio"))
_so = os.environ.get("COMPOSITOR_SO") or next((p for p in (os.path.join(_home, "compositor.so"), os.path.join(_dir, "compositor.so")) if os.path.exists(p)), None)
if not _so: raise SystemExit("The compositor is not built yet. Run: bash scripts/setup.sh")
_l = ctypes.CDLL(_so)
_fp = ctypes.POINTER(ctypes.c_float); _ip = ctypes.POINTER(ctypes.c_int)
_l.tex_add.argtypes = [_fp, ctypes.c_int, ctypes.c_int, ctypes.c_int]
_l.draw.argtypes = [_fp, ctypes.c_int, ctypes.c_int, ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p, _ip]
DRAW = np.dtype([(n, "i4") for n in ("tex", "v0", "nv", "t0", "nt", "blend")] + [(n, "f4") for n in ("op", "blur", "r", "g", "b", "sat")])

# ---------- colour ----------
def lin(c): c = np.asarray(c, "f4"); return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4).astype("f4")
def srgb(c): c = np.clip(c, 0, None); return np.where(c <= .0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - .055)
def hexc(h): h = h.lstrip("#"); return tuple(float(x) for x in lin([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]))

# ---------- easing (see references/motion.md) ----------
_s = np.linspace(0, 1, 513)
class Bez:
    def __init__(s, x1, y1, x2, y2):
        s.x = 3 * (1 - _s) ** 2 * _s * x1 + 3 * (1 - _s) * _s ** 2 * x2 + _s ** 3; s.y = 3 * (1 - _s) ** 2 * _s * y1 + 3 * (1 - _s) * _s ** 2 * y2 + _s ** 3
        s.xl, s.yl = s.x.tolist(), s.y.tolist(); d = np.gradient(s.y, np.maximum(1e-6, s.x)); s.peak = float(s.x[int(np.argmax(d[2:-2])) + 2])
    def __call__(s, u):
        if u <= 0: return 0.0
        if u >= 1: return 1.0
        import bisect
        i = bisect.bisect_right(s.xl, u); a, b = s.xl[i - 1], s.xl[i]; return s.yl[i - 1] + (s.yl[i] - s.yl[i - 1]) * ((u - a) / (b - a) if b > a else 0)
HERO = Bez(.45, 0, .25, 1)     # default: every move eases in and out, long landing
SOFT = Bez(.42, 0, .35, 1)
SNAP = Bez(.30, 0, .10, 1)     # small objects: short ease-in, long ease-out
GLIDE = Bez(.40, 0, .60, 1)    # symmetric, for drifts and long travels
def clamp(x, a=0., b=1.): return a if x < a else b if x > b else x
def mix(a, b, u):
    if isinstance(a, (tuple, list)): return tuple(p + (q - p) * u for p, q in zip(a, b))
    return a + (b - a) * u
def ez(t, t0, dur, a=0., b=1., e=HERO): return mix(a, b, e((t - t0) / dur))
class Track:
    """Keys (t, value[, ease]). Each segment eases in and out. Overlapping moves: add tracks together."""
    def __init__(s, *k): s.k = [(x[0], x[1], x[2] if len(x) > 2 else HERO) for x in k]
    def __call__(s, t):
        k = s.k
        if t <= k[0][0]: return k[0][1]
        for (a, va, _), (b, vb, e) in zip(k, k[1:]):
            if t < b: return mix(va, vb, e((t - a) / (b - a)))
        return k[-1][1]
class Through:
    """One eased move that spans a cut. Before `tc` the outgoing scene gets 0..k, after it the incoming scene gets k-1..0.
    The cut falls at peak speed, so direction and velocity match on both sides."""
    def __init__(s, tc, dur, e=HERO): s.tc, s.dur, s.e = tc, dur, e; s.t0 = tc - dur * e.peak; s.k = e(e.peak)     # s.k: progress reached at the cut
    def out(s, t): return s.e((t - s.t0) / s.dur)
    def inn(s, t): return s.e((t - s.t0) / s.dur) - 1
def drift(t, seed=0, amp=1., per=7.):
    p = seed * 2.399; return amp * (.62 * math.sin(2 * math.pi * t / per + p) + .38 * math.sin(2 * math.pi * t / (per * .618) + p * 1.7))

# ---------- textures ----------
class Tex:
    __slots__ = ("id", "w", "h", "pad", "cw", "ch")
def add_tex(rgba, pad=0, wrap=False, scale=None):
    """rgba: float sRGB straight-alpha HxWx4 (0..1). pad: transparent border in px so focus blur can spread."""
    a = np.ascontiguousarray(rgba, "f4")
    if scale and scale != 1: p = a.copy(); p[..., :3] *= p[..., 3:]; p = cv2.resize(p, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA); p[..., :3] /= np.maximum(p[..., 3:], 1e-4); a = p.clip(0, 1)
    ch, cw = a.shape[:2]
    out = np.empty_like(a); out[..., :3] = lin(a[..., :3]) * a[..., 3:]; out[..., 3] = a[..., 3]
    if pad: out = cv2.copyMakeBorder(out, 0 if wrap else pad, 0 if wrap else pad, pad, pad, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
    out = np.ascontiguousarray(out); t = Tex(); t.h, t.w = out.shape[:2]; t.pad = pad; t.cw, t.ch = cw, ch
    t.id = _l.tex_add(out.ctypes.data_as(_fp), t.w, t.h, int(wrap)); return t
def load(path, **k):
    if not os.path.exists(path): path = os.path.splitext(path)[0] + ".webp"
    im = cv2.imread(path, cv2.IMREAD_UNCHANGED); m = 65535. if im.dtype == np.uint16 else 255.
    if im.ndim == 2: im = cv2.cvtColor(im, cv2.COLOR_GRAY2BGR)
    if im.shape[2] == 3: im = np.dstack([im, np.full(im.shape[:2], int(m), im.dtype)])
    return im[..., [2, 1, 0, 3]].astype("f4") / m

# ---------- type ----------
class Font:
    def __init__(s, path, size): s.f = ImageFont.truetype(path, size); s.size = size; s.hb = hb.Font(hb.Face(hb.Blob.from_file_path(path))); s.up = s.hb.face.upem; s.asc, s.desc = s.f.getmetrics(); s.g = {}
    def shape(s, txt, track=0):
        b = hb.Buffer(); b.add_str(txt); b.guess_segment_properties(); hb.shape(s.hb, b, {"kern": True, "liga": False}); x = 0; r = []
        for i, p in zip(b.glyph_infos, b.glyph_positions): r.append((txt[i.cluster], x)); x += p.x_advance * s.size / s.up + track * s.size
        return r, x - track * s.size
    def glyph(s, ch):
        if ch not in s.g:
            l, t, r, b = s.f.getbbox(ch, anchor="ls"); p = max(16, int(s.size * .30)); im = Image.new("L", (max(1, r - l) + 2 * p, max(1, b - t) + 2 * p)); ImageDraw.Draw(im).text((p - l, p - t), ch, 255, font=s.f, anchor="ls")
            a = np.asarray(im, "f4") / 255; s.g[ch] = (add_tex(np.dstack([np.ones(a.shape + (3,), "f4"), a])), l - p, t - p)
        return s.g[ch]
class Word:
    """A run of glyphs. height = cap/em size in world units."""
    def __init__(s, font, txt, em, track=0., align="c"): s.f, s.em = font, em; s.k = em / font.size; s.run, w = font.shape(txt, track); s.w = w * s.k; s.ox = {"c": -s.w / 2, "l": 0, "r": -s.w}[align]; s.n = len(s.run)

# ---------- stage ----------
class Cam:
    """focus: the depth (world z) that is sharp, 0 by default. ap: how fast things blur away from it, 0 = everything sharp, .2 to .5 natural."""
    def __init__(s, x=0, y=0, z=D0, rx=0, ry=0, rz=0, zoom=1, focus=0., ap=0): s.x, s.y, s.z, s.rx, s.ry, s.rz, s.zoom, s.focus, s.ap = x, y, z, rx, ry, rz, zoom, focus, ap
def orbit(tx, ty, tz, dist, az=0, el=0, roll=0, **k):
    """Camera that circles a target point. az/el in degrees. Sharp at the target unless focus is given."""
    k.setdefault("focus", tz); a, e = math.radians(az), math.radians(el); return Cam(tx + dist * math.sin(a) * math.cos(e), ty + dist * math.sin(e), tz + dist * math.cos(a) * math.cos(e), -el, az, roll, **k)
def rot(rx, ry, rz):
    a, b, c = (math.radians(v) for v in (rx, ry, rz)); ca, sa, cb, sb, cc, sc = math.cos(a), math.sin(a), math.cos(b), math.sin(b), math.cos(c), math.sin(c)
    return np.array([[cb, 0, sb], [0, 1, 0], [-sb, 0, cb]]) @ np.array([[1, 0, 0], [0, ca, -sa], [0, sa, ca]]) @ np.array([[cc, -sc, 0], [sc, cc, 0], [0, 0, 1]])
QT = np.array([0, 1, 2, 0, 2, 3], "i4")
class Stage:
    def __init__(s, W, H): s.W, s.H = W, H; s.k = min(W, H) / 1080; s.white = add_tex(np.ones((8, 8, 4), "f4")); s.reset()
    def reset(s): s.d, s.v, s.t, s.nv, s.nt = [], [], [], 0, 0; s.bg = (0, 0, 0); s.fx = {}; s.camera(Cam())
    def camera(s, c): s.c = c; s.R = rot(c.rx, c.ry, c.rz).T; s.C = np.array([c.x, c.y, c.z], "f8"); s.F = 100 * D0 * c.zoom * s.k; s.fd = max(.3, (c.z - c.focus) / max(.2, s.R[2, 2]))     # fd: distance to the sharp plane along the view
    def project(s, P):
        q = (np.asarray(P, "f8") - s.C) @ s.R.T; d = -q[:, 2]; w = np.where(d > .25, 1 / np.maximum(d, .25), -1); return s.W / 2 + s.F * q[:, 0] * w, s.H / 2 - s.F * q[:, 1] * w, w, d
    def coc(s, d):
        if not s.c.ap: return 0.
        return s.c.ap * 10 * s.k * s.c.zoom * abs(1 - s.fd / max(d, .3))
    def add(s, tex, P, uv, tri, op=1., tint=(1, 1, 1), blur=0., sat=1., shade=None, blend=0, dof=True):
        if op <= .001: return
        x, y, w, d = s.project(P); n = len(x); v = np.empty((n, 6), "f4"); v[:, 0], v[:, 1], v[:, 2] = x, y, w; v[:, 3:5] = uv; v[:, 5] = 1 if shade is None else shade
        md = float(np.median(d)); b = math.hypot(s.coc(md) if dof else 0, blur * s.k); s.v.append(v); t = np.asarray(tri, "i4").ravel(); s.t.append(t)
        s.d.append((tex.id, s.nv, n, s.nt, len(t) // 3, blend, op, b, *tint, sat)); s.nv += n; s.nt += len(t) // 3
    def quad(s, tex, x=0, y=0, z=0, w=None, h=None, r=(0, 0, 0), anchor=(.5, .5), shadow=None, flip=False, sx=1, sy=1, M=None, **k):
        """w/h: size of the picture content in world units. anchor: pivot in the picture, (0,0) top left."""
        if w and h and tex.w != 8: sy *= (h / tex.ch) / (w / tex.cw)     # both given: stretch
        u = w / tex.cw if w else h / tex.ch; p = tex.pad; ax, ay = anchor; X0, X1 = (-p - ax * tex.cw) * u * sx, (tex.w - p - ax * tex.cw) * u * sx; Y0, Y1 = (p + ay * tex.ch) * u * sy, -(tex.h - p - ay * tex.ch) * u * sy
        if tex.w == 8: X0, X1, Y0, Y1 = -ax * w * sx, (1 - ax) * w * sx, ay * (h or w) * sy, -(1 - ay) * (h or w) * sy
        L = np.array([[X0, Y0, 0], [X1, Y0, 0], [X1, Y1, 0], [X0, Y1, 0]]); R = rot(*r) if any(r) else np.eye(3); P = L @ R.T + (x, y, z)
        if M is not None: P = P @ M[0].T + M[1]
        uv = np.array([[1, 0], [0, 0], [0, 1], [1, 1]] if flip else [[0, 0], [1, 0], [1, 1], [0, 1]], "f4")
        if shadow: dx, dy, bl, so = shadow[:4]; dz = shadow[4] if len(shadow) > 4 else 0; s.add(tex, P + (dx, dy, dz), uv, QT, op=so * k.get("op", 1), tint=(0, 0, 0), blur=bl)
        s.add(tex, P, uv, QT, **k); return P
    def ribbon(s, tex, P, width, tile=None, a=0., b=1., shadow=None, **k):
        """Thread or wire: camera-facing strip along points P. Only the part a..b of its length is drawn."""
        P = np.asarray(P, "f8"); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
        if b <= a or L[-1] <= 0: return P[-1]
        la, lb = a * L[-1], b * L[-1]; m = (L > la) & (L < lb); q = np.r_[la, L[m], lb]; P = np.stack([np.interp(q, L, P[:, i]) for i in range(3)], 1)
        if shadow: dx, dy, bl, so = shadow[:4]; s._rib(tex, P + (dx, dy, 0), q, width, tile, op=so * k.get("op", 1), tint=(0, 0, 0), blur=bl)
        s._rib(tex, P, q, width, tile, **k); return P[-1]
    def _rib(s, tex, P, q, width, tile, op=1., tint=(1, 1, 1), blur=0., sat=1., blend=0, shade=None):
        x, y, w, d = s.project(P); n = len(x); tx, ty = np.gradient(x), np.gradient(y); ln = np.maximum(np.hypot(tx, ty), 1e-6); full = tex.w / tex.cw; hw = .5 * width * full * s.F * w; nx, ny = -ty / ln * hw, tx / ln * hw; tl = tile or width * tex.ch / tex.cw
        v = np.empty((2 * n, 6), "f4"); v[0::2, 0], v[0::2, 1] = x + nx, y + ny; v[1::2, 0], v[1::2, 1] = x - nx, y - ny; v[:, 2] = np.repeat(w, 2); v[0::2, 3], v[1::2, 3] = 0, 1; v[:, 4] = np.repeat(q / tl, 2); v[:, 5] = 1 if shade is None else np.repeat(shade, 2)
        i = np.arange(n - 1) * 2; tri = np.stack([i, i + 1, i + 3, i, i + 3, i + 2], 1).reshape(-1, 3); vis = (v[tri, 2] > 0).all(1); c = np.array([s.coc(z) for z in d[:: max(1, n // 24)]]); step = max(1, n // 24)
        tri = tri[vis]; seg = np.repeat(np.arange(n - 1), 2)[vis] // step                                        # focus varies along the thread: draw in chunks
        s.v.append(v)
        for g in np.unique(seg): t = tri[seg == g].astype("i4").ravel(); s.t.append(t); s.d.append((tex.id, s.nv, 2 * n, s.nt, len(t) // 3, blend, op, math.hypot(float(c[min(g, len(c) - 1)]), blur * s.k), *tint, sat)); s.nt += len(t) // 3
        s.nv += 2 * n
    def word(s, wd, x, y, z=0, r=(0, 0, 0), fn=None, shadow=None, **k):
        """fn(i, n) -> dict(dx, dy, dz, rz, sc, op, blur) animates each glyph."""
        R = rot(*r) if any(r) else np.eye(3); todo = []
        for i, (ch, gx) in enumerate(wd.run):
            if ch == " ": continue
            tx, l, t = wd.f.glyph(ch); m = fn(i, wd.n) if fn else {}; sc = m.get("sc", 1); cx = wd.ox + (gx + l + tx.w / 2) * wd.k; cy = -(t + tx.h / 2) * wd.k; hw, hh = tx.w / 2 * wd.k * sc, tx.h / 2 * wd.k * sc
            L = np.array([[-hw, hh, 0], [hw, hh, 0], [hw, -hh, 0], [-hw, -hh, 0]]);
            if m.get("rz"): L = L @ rot(0, 0, m["rz"]).T
            if m.get("rx") or m.get("ry"): L = L @ rot(m.get("rx", 0), m.get("ry", 0), 0).T
            todo.append((tx, (L + (cx + m.get("dx", 0), cy + m.get("dy", 0), m.get("dz", 0))) @ R.T + (x, y, z), {**k, "op": k.get("op", 1) * m.get("op", 1), "blur": math.hypot(k.get("blur", 0), m.get("blur", 0)), **({"tint": m["tint"]} if "tint" in m else {})}))
        uv = np.array([[0, 0], [1, 0], [1, 1], [0, 1]], "f4")
        if shadow:
            for tx, P, kk in todo: s.add(tx, P + (shadow[0], shadow[1], 0), uv, QT, op=shadow[3] * kk["op"], tint=(0, 0, 0), blur=math.hypot(shadow[2], kk["blur"]))
        for tx, P, kk in todo: s.add(tx, P, uv, QT, **kk)
    def arrays(s): return (np.array(s.d, DRAW), np.concatenate(s.v) if s.v else np.zeros((0, 6), "f4"), np.concatenate(s.t).astype("i4") if s.t else np.zeros(0, "i4"))
    def raster(s, arr, bg):
        b = np.empty((s.H, s.W, 4), "f4"); b[...] = (*bg, 1); d, v, t = arr
        if len(d): d = np.ascontiguousarray(d); v = np.ascontiguousarray(v); _l.draw(b.ctypes.data_as(_fp), s.W, s.H, d.ctypes.data, len(d), v.ctypes.data, t.ctypes.data_as(_ip))
        return b

def render_frame(S, scene, f, fps, shutter=.62, max_sub=24, step_px=2.6):
    """Evaluates the scene through the open shutter and averages the light: true motion blur for camera and objects."""
    t = f / fps; dt = shutter / fps
    def ev(tt): S.reset(); scene(S, tt); return S.arrays(), S.bg, S.fx
    A, bg, fx = ev(t); B, _, _ = ev(t + dt)
    if len(A[1]) == len(B[1]) and len(A[0]) == len(B[0]) and len(A[1]):
        on = (A[1][:, 2] > 0) & (B[1][:, 2] > 0) & (A[1][:, 0] > -S.W) & (A[1][:, 0] < 2 * S.W) & (A[1][:, 1] > -S.H) & (A[1][:, 1] < 2 * S.H); mv = float(np.abs(A[1][on, :2] - B[1][on, :2]).max()) if on.any() else 0
    else: mv = 30 * S.k
    n = int(clamp(math.ceil(mv / (step_px * S.k)), 1, max_sub)); acc = None
    for i in range(n):
        arr, bg, _ = (A, bg, 0) if n == 1 else ev(t + dt * (i + .5) / n); b = S.raster(arr, bg); acc = b if acc is None else cv2.add(acc, b, dst=acc)
    return acc[..., :3] / n, fx, n

# ---------- lens finish ----------
class Finish:
    def __init__(s, W, H, seed=1):
        s.W, s.H = W, H; k = s.k = min(W, H) / 1080; y, x = np.mgrid[0:H, 0:W].astype("f4"); s.nx, s.ny = (x - W / 2) / (W / 2), (y - H / 2) / (H / 2); r = np.sqrt((s.nx * .92) ** 2 + (s.ny * .92) ** 2); s.r = r
        s.vig = 1 - .42 * np.clip((r - .45) / .95, 0, 1) ** 1.7; s.edge = np.clip((r - .78) / .5, 0, 1)[..., None] ** 1.3; rng = np.random.default_rng(seed); s.grain = []
        for i in range(8): g = rng.standard_normal((H, W)).astype("f4"); g = cv2.GaussianBlur(g, (0, 0), .75 * max(k, .5)); s.grain.append(g / g.std())
        ca = .0011; s.mr = ((x - W / 2) * (1 - ca) + W / 2, (y - H / 2) * (1 - ca) + H / 2); s.mb = ((x - W / 2) * (1 + ca) + W / 2, (y - H / 2) * (1 + ca) + H / 2); s.rng = rng
        s.scr = []
        for i in range(10):
            m = np.zeros((H, W), "f4")
            for _ in range(rng.integers(0, 3)): X = int(rng.uniform(0, W)); a = int(rng.uniform(0, H)); L = int(rng.uniform(.1, .6) * H); cv2.line(m, (X, a), (X + int(rng.uniform(-6, 6) * k), a + L), float(rng.uniform(.15, .5)), 1, cv2.LINE_AA)
            for _ in range(rng.integers(2, 9)): c = (int(rng.uniform(0, W)), int(rng.uniform(0, H))); cv2.ellipse(m, c, (max(1, int(rng.uniform(1, 3.2) * k)), max(1, int(rng.uniform(1, 2) * k))), rng.uniform(0, 180), 0, 360, float(rng.uniform(.3, .9)), -1, cv2.LINE_AA)
            s.scr.append(cv2.GaussianBlur(m, (0, 0), .6))
    def __call__(s, a, f, bloom=.06, edge=1., grain=.020, scratch=.5, exposure=1., flash=0., flash_col=(1, .9, .8), sat=1.):
        k = s.k; a = np.ascontiguousarray(a, "f4") * exposure
        if edge: a = a + (cv2.GaussianBlur(a, (0, 0), 7 * k) - a) * (s.edge * edge)
        a = np.dstack([cv2.remap(a[..., 0], s.mr[0], s.mr[1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE), a[..., 1], cv2.remap(a[..., 2], s.mb[0], s.mb[1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)])
        if bloom: q = cv2.resize(np.clip(a - .55, 0, 4), (s.W // 4, s.H // 4), interpolation=cv2.INTER_AREA); q = cv2.GaussianBlur(q, (0, 0), 9 * k) * .6 + cv2.GaussianBlur(q, (0, 0), 34 * k) * .7; a = a + cv2.resize(q, (s.W, s.H), interpolation=cv2.INTER_LINEAR) * bloom * 6
        a *= s.vig[..., None]
        if flash: a = a + np.array(flash_col, "f4") * flash
        if sat != 1: l = (a @ np.array([.2126, .7152, .0722], "f4"))[..., None]; a = l + (a - l) * sat
        a = np.where(a > .8, .8 + .2 * np.tanh((a - .8) / .2 * .8), a); o = srgb(a).astype("f4"); g = s.grain[(f // 2) % 8]
        if (f // 2) & 8: g = g[:, ::-1]
        lum = o.mean(2); o += (g * grain * (.55 + .9 * np.sqrt(np.clip(lum * (1 - lum), 0, 1))))[..., None]
        if scratch: o += (s.scr[(f // 3) % 10] * scratch * .32)[..., None]
        return (np.clip(o, 0, 1) * 255 + .5).astype("u1")
