"""Building blocks every film uses: assets, fonts, framing, type entrances and paths. `from kit import *` also brings in stage.py."""
import math, os
import cv2, numpy as np
from stage import *

ROOT, W, H, TS = ".", 1080, 1920, 1.0
_TX, _SPEC, _FN, _WD = {}, {}, {}, {}
_FALLBACK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "fonts")
# The three voices of a film's type: role -> (font file without .ttf, tracking). Change them per film.
TYPE = {"hero": ("Anton-Regular", 0), "voice": ("VoiceSerif-600i", -.022), "info": ("InterTight-800", -.018), "mono": ("RobotoMono-500", 0)}

def setup(root, w, h):
    """Called by render.py before the film is built. TS shrinks textures for small previews."""
    global ROOT, W, H, TS
    ROOT, W, H = root, w, h; TS = 1.0 if min(w, h) >= 1000 else max(.3, min(w, h) / 1080 * 1.25)

# ---------- framing ----------
def tall(): return H > W
def pick(portrait, landscape): return portrait if tall() else landscape                    # one film file, two layouts
def view(dist=D0): k = dist / D0; s = min(W, H) / 1080 * 100; return W / 2 / s * k, H / 2 / s * k     # half width and half height, in world units, seen at this distance

def zoom(a, b, u): return a * (b / a) ** u                                                    # for camera distances: equal steps look like equal speed. mix() rushes at the near end
def backdrop(S, name, z, dist, x=0, y=0, travel=0, extra=1.25, **k):
    """A far plane fixed in the world. travel: how far the camera moves sideways while it is seen. Always bigger than the view, so its edge never shows."""
    hw, hh = view(dist - z); S.quad(tex(name), x, y, z, w=2 * (hw * extra + abs(travel)), h=2 * hh * extra, **k)

# ---------- textures ----------
def grade(a, sat=1., gain=1., gamma=1., tint=None, contrast=0.):
    """Pull cutouts from different sources into one world: saturation, brightness, tint, contrast."""
    c = a[..., :3]; l = (c @ np.array([.2126, .7152, .0722], "f4"))[..., None]; c = l + (c - l) * sat; c = np.clip(c, 0, None) ** gamma * gain
    if contrast: c = np.clip(.5 + (c - .5) * (1 + contrast), 0, None)
    if tint: c = c * np.array(tint, "f4")
    a = a.copy(); a[..., :3] = np.clip(c, 0, 1); return a
def image(name, file=None, scale=1., pad=80, wrap=False, **look):
    """Register a picture from the project's assets folder. pad: clear border in px, so focus blur and soft shadows can spread. look: options of grade()."""
    _SPEC[name] = (file or name, None, scale, pad, wrap, look)
def paint(name, rgba, scale=1., pad=0, wrap=False): _SPEC[name] = (None, np.asarray(rgba, "f4"), scale, pad, wrap, {})         # register a picture made in code
def tex(name):
    if name in _TX: return _TX[name]
    if name not in _SPEC: raise SystemExit(f"tex('{name}') was never registered with image() or paint()")
    f, a, scale, pad, wrap, look = _SPEC[name]
    if a is None:
        p = os.path.join(ROOT, "assets", f); p = next((q for q in (p, *(p + e for e in (".webp", ".png", ".jpg"))) if os.path.isfile(q)), None)
        if not p: raise SystemExit(f"Missing picture: assets/{f}")
        a = load(p)
    a = grade(a, **look) if look else a; _TX[name] = add_tex(a, int(pad * max(TS, .5)), wrap, scale * TS); return _TX[name]
def noise(h, w, blur, seed=1): g = cv2.GaussianBlur(np.random.default_rng(seed).standard_normal((h, w)).astype("f4"), (0, 0), blur); return g / g.std()
def rgb(h): h = h.lstrip("#"); return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)], "f4")
def paper(color, w=1400, h=1400, seed=1, amount=.018): n = noise(h, w, 1, seed) * .6 + noise(h, w, 24, seed + 1) * .9; return np.dstack([np.clip(rgb(color) + n[..., None] * amount, 0, 1), np.ones((h, w), "f4")])
def disc(color, n=512, soft=0.): y, x = np.mgrid[-1:1:n * 1j, -1:1:n * 1j]; r = np.hypot(x, y); a = np.clip((1 - r) * n / 2, 0, 1) if not soft else np.clip(1 - r, 0, 1) ** (1 + soft * 2); return np.dstack([np.broadcast_to(rgb(color), (n, n, 3)), a]).astype("f4")
def strand(color, n=64, L=256, twist=5): y, x = np.mgrid[0:L, 0:n].astype("f4"); u = (x + .5) / n * 2 - 1; s = .62 + .38 * np.sqrt(np.clip(1 - u ** 2, 0, 1)) + .10 * np.sin((y / L * twist + u * .5) * 2 * np.pi); return np.dstack([np.clip(rgb(color) * s[..., None], 0, 1), np.clip((1 - np.abs(u)) * n / 3, 0, 1)]).astype("f4")          # thread or cord for ribbon(), use wrap=True

# ---------- type ----------
def font(name, size):
    k = (name, size)
    if k not in _FN:
        p = next((q for q in (os.path.join(ROOT, "fonts", name + ".ttf"), os.path.join(_FALLBACK, name + ".ttf")) if os.path.exists(q)), None)
        if not p: raise SystemExit(f"Missing font: {name}.ttf (get it with scripts/fonts.py)")
        _FN[k] = Font(p, max(16, int(size * TS)))
    return _FN[k]
def text(txt, role, em, track=None, align="c"):
    """A line of type, em = letter size in world units. TYPE[role] sets the font."""
    k = (txt, role, em, track, align)
    if k not in _WD: n, tr = TYPE[role]; _WD[k] = Word(font(n, min(900, max(80, int(em * 105)))), txt, em, tr if track is None else track, align)
    return _WD[k]
def textw(txt, role, width, track=None, align="c", height=99):
    """A line of type sized to a width in world units (and to a letter size no bigger than height). The safest way to keep words inside the frame."""
    k = (txt, role, -width, track, align, height)
    if k not in _WD: n, tr = TYPE[role]; f = font(n, 200); _, w = f.shape(txt, tr if track is None else track); _WD[k] = text(txt, role, round(min(height, width / (w / f.size)), 3), track, align)
    return _WD[k]
def rise(t, t0, em, st=.028, dur=.62, out=None):
    """Letters rise into the line one after another. Pass as fn= to Stage.word. out: time when they leave."""
    def f(i, n):
        u = HERO((t - t0 - i * st) / dur); q = clamp((t - t0 - i * st) / (dur * .55)); o = q * q * (3 - 2 * q); d = dict(dy=-(1 - u) * em * .62, rz=(1 - u) * -7, op=o, blur=min(26, (1 - u) * em * 9))
        if out is not None: v = SOFT((t - out - i * st * .5) / .4); d["op"] *= 1 - v; d["dy"] += v * em * .35; d["blur"] += min(24, v * em * 9)
        return d
    return f
def focusin(t, t0, em, st=.05, dur=.75, out=None):
    """Letters come from blur into focus. Suits the emotional voice."""
    def f(i, n):
        u = SOFT((t - t0 - i * st) / dur); d = dict(op=u, blur=min(28, (1 - u) * em * 16), sc=1.16 - .16 * u, dy=(1 - u) * em * .06)
        if out is not None: v = SOFT((t - out) / .4); d["op"] *= 1 - v; d["blur"] += min(24, v * em * 10)
        return d
    return f

# ---------- paths ----------
def curve(P, n=160):
    """Smooth path through points, for ribbon()."""
    P = np.asarray(P, "f8"); P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); m = len(P) - 3; u = np.linspace(0, m - 1e-9, n); i = u.astype(int); f = (u - i)[:, None]; a, b, c, d = P[i], P[i + 1], P[i + 2], P[i + 3]
    return .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)
def sag(p, q, s, n=60): u = np.linspace(0, 1, n)[:, None]; P = np.asarray(p, "f8") * (1 - u) + np.asarray(q, "f8") * u; P[:, 1] -= (4 * u * (1 - u))[:, 0] * s; return P          # a hanging line
