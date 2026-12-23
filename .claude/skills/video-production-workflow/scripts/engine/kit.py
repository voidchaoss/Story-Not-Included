"""Building blocks every film uses: assets, fonts, framing, type entrances and paths. `from kit import *` also brings in stage.py."""
import math, os
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
from stage import *

ROOT, W, H, TS = ".", 1080, 1920, 1.0
_TX, _SPEC, _FN, _WD, _MARK, _LABELS = {}, {}, {}, {}, set(), {}

# ---------- the typography, fixed ----------
# Measured from the user's reference video (references/typography.md) and the same in every film: four fonts, their spacing, three colours,
# their entrances. The user decided this, so nothing here is a setting. Only they can change it.
FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "fonts")
class _Fixed(dict):
    def _no(s, *a, **k): raise SystemExit("The typography is fixed by the reference video (references/typography.md). A film cannot change its fonts, spacing or colours.")
    __setitem__ = __delitem__ = update = pop = clear = setdefault = __ior__ = _no
TYPE = _Fixed(hero=("Anton-Regular", 0), voice=("VoiceSerif-600i", -.022), info=("InterTight-800", -.018), mono=("RobotoMono-500", 0))     # role -> (font file, letter spacing). VoiceSerif is Playfair Display Italic at weight 600
INKS = _Fixed(cream="#f6ecd9", ink="#10131a", red="#dc2f1c")                                                                              # on dark, on light, the one key word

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
def paint(name, rgba, scale=1., pad=0, wrap=False, mark=False):
    """Register something drawn in code. mark=True: only light, shadow, a line or plain paper behind the pictures. Anything a viewer would call a thing or a place
    is a picture and must be a real photograph (references/images.md). audit.py lists what was drawn here."""
    _SPEC[name] = (None, np.asarray(rgba, "f4"), scale, pad, wrap, {}); _MARK.add(name) if mark else _MARK.discard(name)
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
    if name not in [n for n, _ in TYPE.values()]: TYPE._no()
    k = (name, size)
    if k not in _FN: _FN[k] = Font(os.path.join(FONTS, name + ".ttf"), max(16, int(size * TS)))
    return _FN[k]
def _set(txt, role):
    """The reference sets hero and info in capitals. A letter the fonts do not have stops the film: another font may not step in."""
    if role not in TYPE: raise SystemExit(f"'{role}' is not a type role. Use hero, voice, info or mono.")
    txt = txt.upper() if role in ("hero", "info") else txt; f = font(TYPE[role][0], 200).hb; miss = sorted({c for c in txt if c != " " and not f.get_nominal_glyph(ord(c))})
    if miss: raise SystemExit(f"{TYPE[role][0]} has no letter {' '.join(miss)} (in '{txt}'). Do not switch fonts. Reword the line, or ask the user how this script should be set.")
    return txt
def text(txt, role, em, align="c"):
    """A line of type, em = letter size in world units."""
    txt = _set(txt, role); k = (txt, role, em, align)
    if k not in _WD: n, tr = TYPE[role]; w = _WD[k] = Word(font(n, min(900, max(80, int(em * 105)))), txt, em, tr, align); w.txt, w.role = txt, role
    return _WD[k]
def textw(txt, role, width, align="c", height=99):
    """A line of type sized to a width in world units (and to a letter size no bigger than height). The safest way to keep words inside the frame."""
    txt = _set(txt, role); k = (txt, role, -width, align, height)
    if k not in _WD: n, tr = TYPE[role]; f = font(n, 200); _, w = f.shape(txt, tr); _WD[k] = text(txt, role, round(min(height, width / (w / f.size)), 3), align)
    return _WD[k]
def line(S, t, txt, role, width, x, y, z, t0, on="dark", key=False, out=None, height=99, **k):
    """A line of type in the full treatment of the reference: colour, shadow and entrance come with the role. Use this for every line.
    on: "dark" or "light" background. key=True: the one accented word, in red. t0: when it starts to enter, out: when it leaves."""
    w = textw(txt, role, width, height=height); c = hexc(INKS["red" if key else "cream" if on == "dark" else "ink"]); c = tuple(v * g for v, g in zip(c, (1.2, 1.3, 1.3))) if key and on == "dark" else c
    fn = focusin(t, t0, w.em, .035, .55, out) if role == "voice" else rise(t, t0, w.em, *((.018, .6) if role == "info" else (.03, .6)), out)
    sh = {"dark": dict(hero=(.1, -.16, 20, .65), info=(.05, -.06, 14, .6), voice=(.06, -.09, 14, .9), mono=None), "light": dict(voice=(.05, -.08, 8, .3))}[on].get(role)
    S.word(w, x, y, z, fn=fn, tint=c, shadow=sh, **k); return w
def label(name, txt, stock="paper", role="info", seed=1):
    """Register a torn paper label as in the reference, then place it with S.quad(tex(name), ..., shadow=(.25, -.35, 14, .42, -.6)).
    stock: "paper" (ink on cream), "red" or "ink" (cream on colour). role: "info" for names and places, "hero" for figures."""
    txt = _set(txt, role); col, ink = dict(paper=("#f1e7d3", INKS["ink"]), red=("#d92f1c", INKS["cream"]), ink=(INKS["ink"], INKS["cream"]))[stock]; size, px, py, tr = (120, 70, 44, 4) if role == "info" else (200, 62, 28, 0)
    f = ImageFont.truetype(os.path.join(FONTS, TYPE[role][0] + ".ttf"), size); tw = sum(f.getlength(c) + tr for c in txt); w, h = int(tw) + 2 * px, int(size * 1.12) + 2 * py; im = Image.new("L", (w + 40, h + 40)); d = ImageDraw.Draw(im); x = px + 20
    for c in txt: d.text((x, py + 20), c, 255, f); x += f.getlength(c) + tr
    T = np.asarray(im, "f4") / 255; H_, W_ = T.shape; r = np.random.default_rng(seed)
    def torn(n, amp): z = np.cumsum(r.standard_normal(n + 200)); z = cv2.GaussianBlur((z - np.linspace(z[0], z[-1], n + 200)).astype("f4")[None], (0, 0), 2)[0][100:100 + n]; return z / np.abs(z).max() * amp
    yy, xx = np.mgrid[0:H_, 0:W_].astype("f4"); e = np.minimum(np.minimum(yy - 20 - torn(W_, 3)[None], h + 20 - yy + torn(W_, 3)[None]), np.minimum(xx - 22 - torn(H_, 13)[:, None], w + 18 - xx + torn(H_, 13)[:, None]))
    rim = np.clip(1 - np.abs(e - 4) / 5, 0, 1)[..., None] * .35; T *= np.clip(1.06 - .12 * np.abs(noise(H_, W_, 5, seed + 2)), 0, 1); p = rgb(col) * (1 + .03 * noise(H_, W_, 16, seed)[..., None]); c = p * (1 - T[..., None]) + rgb(ink) * T[..., None]
    paint(name, np.dstack([np.clip(c + (np.array([.97, .95, .9]) - c) * rim, 0, 1), np.clip(e + .5, 0, 1)]), .8, 40, mark=True); _LABELS[name] = (txt, role)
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
