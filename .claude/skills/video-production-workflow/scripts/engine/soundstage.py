"""Sound stage: place recorded sounds in time and space, and tie them to the same eased moves the picture uses.

Every cue is one recording, cut, tuned, filtered, panned and faded, then sent to a room. Loudness and pan can follow an
`Ease` curve, so a sound swells exactly when its object is fastest and settles when it lands.
"""
import math, os
import numpy as np, soundfile as sf
from scipy.ndimage import maximum_filter1d, uniform_filter1d
from scipy.signal import butter, fftconvolve, resample_poly, sosfilt, sosfiltfilt
SR = 48000
db = lambda x: 10 ** (x / 20)

# ---------- easing: same cubic-bezier curves as stage.py ----------
_s = np.linspace(0, 1, 2049)
class Ease:
    def __init__(s, x1, y1, x2, y2): s.x = 3 * (1 - _s) ** 2 * _s * x1 + 3 * (1 - _s) * _s ** 2 * x2 + _s ** 3; s.y = 3 * (1 - _s) ** 2 * _s * y1 + 3 * (1 - _s) * _s ** 2 * y2 + _s ** 3; g = np.linspace(0, 1, 1025); v = np.gradient(np.interp(g, s.x, s.y), g); s.g, s.v = g, v / v.max(); s.peak = float(g[v.argmax()])
    def __call__(s, u): return np.interp(np.clip(u, 0, 1), s.x, s.y)
    def speed(s, u): return np.interp(u, s.g, s.v, left=0, right=0)
HERO, SOFT, SNAP, GLIDE = Ease(.45, 0, .25, 1), Ease(.42, 0, .35, 1), Ease(.30, 0, .10, 1), Ease(.40, 0, .60, 1)
def move(t0, dur, e=HERO, p=1.2): return lambda t: e.speed((t - t0) / dur) ** p          # loudness that follows the speed of a move
def across(tc, dur, e=HERO, p=1.2): return move(tc - dur * e.peak, dur, e, p)             # same, for a move whose top speed sits on the cut
def glide(t0, dur, a, b, e=HERO): return lambda t: a + (b - a) * e((t - t0) / dur)        # any value that eases from a to b
def keys(*k): return lambda t: np.interp(t, [x[0] for x in k], [x[1] for x in k])
def times(*f): return lambda t: math.prod(np.asarray(g(t)) if callable(g) else g for g in f)

def read(path):
    """Any audio file as 48 kHz float, shape (samples, channels)."""
    x, sr = sf.read(path, dtype="f8", always_2d=True); g = math.gcd(sr, SR); return x if sr == SR else resample_poly(x, SR // g, sr // g)
def stereo(x): return x[:, :2] if x.shape[1] > 1 else np.repeat(x, 2, 1)

# ---------- filters ----------
def flt(x, lo=None, hi=None, o=2):
    if lo: x = sosfilt(butter(o, lo, "hp", fs=SR, output="sos"), x, axis=0)
    if hi and hi < SR * .48: x = sosfilt(butter(o, hi, "lp", fs=SR, output="sos"), x, axis=0)
    return x
def band(x, lo, hi, o=2): return sosfiltfilt(butter(o, [lo, hi], "bp", fs=SR, output="sos"), x, axis=0)
def smooth(x, hz): return sosfiltfilt(butter(1, hz, "lp", fs=SR, output="sos"), x, axis=0)
def sweep_lp(x, cut):
    """Low-pass whose cutoff (Hz, one value per sample) moves: blends a ladder of fixed filters."""
    L = np.array([120., 260, 560, 1200, 2600, 5600, 12000, 23000]); k = np.interp(np.log(np.clip(cut, L[0], L[-1])), np.log(L), np.arange(len(L))); out = np.zeros_like(x)
    for i, f in enumerate(L):
        w = np.clip(1 - np.abs(k - i), 0, 1)
        if w.max() > 0: out += (flt(x, hi=f) if f < 20000 else x) * w[:, None]
    return out
def loud(x, win=.05):
    """Loudest short-term level in dB, weighted towards what a phone speaker can play."""
    y = flt(x if x.ndim == 1 else x.mean(1), 140); n = max(1, int(win * SR)); c = np.cumsum(np.concatenate([[0], y ** 2])); return 10 * np.log10(max(1e-12, ((c[n:] - c[:-n]) / n).max() if len(y) > n else (y ** 2).mean()))
def warm(x, d=2.): return np.tanh(x * d) / np.tanh(d)                                     # adds harmonics, so low hits survive small speakers

def limit(x, ceiling, look=.002):
    """Look-ahead limiter. The gain is already down when a peak arrives, so nothing is ever clipped."""
    w = max(3, int(look * SR)); g = np.minimum(1, ceiling / np.maximum(maximum_filter1d(np.abs(x).max(1), 2 * w + 1), 1e-9)); return x * uniform_filter1d(g, w, mode="nearest")[:, None]

# ---------- rooms ----------
def room(T, lo, hi, pre=.0, early=(), res=(), seed=1, tail=1.):
    """Synthetic room: early reflections, a decaying tail that darkens, and optional metal resonances."""
    r = np.random.default_rng(seed); n = int((T * 1.25 + pre + .03) * SR); u = np.arange(n) / SR; h = np.zeros((n, 2)); d = np.maximum(u - pre, 0)
    a = r.standard_normal((n, 2)); h += tail * (.6 * flt(a, lo, hi) * np.exp(-6.9 * d / T)[:, None] + .6 * flt(a, lo, hi * .35) * np.exp(-4.6 * d / T)[:, None]) * (u >= pre)[:, None]
    for t, g in early:
        for c in (0, 1): i = int((t * (1 + (.13 if c else 0))) * SR); h[i, c] += g * 14
    for f, q, g in res: h += (g * np.sin(2 * np.pi * f * u) * np.exp(-u * q))[:, None]
    return norm_ir(h)
def norm_ir(h): h = h - h.mean(0); return h / np.sqrt((h ** 2).sum() / h.shape[1])
def recorded_room(path, T=None, hi=None):
    x, sr = sf.read(path, always_2d=True); x = resample_poly(x, SR, sr) if sr != SR else x; x = x if x.shape[1] == 2 else np.repeat(x, 2, 1); i = np.abs(x).max(1).argmax(); x = x[max(0, i - 40):]; x = x[:int(T * SR)] if T else x; x = x * (.5 + .5 * np.cos(np.pi * np.linspace(0, 1, len(x)) ** 3))[:, None]; return norm_ir(flt(x, None, hi))
def conv(x, h): return np.stack([fftconvolve(x[:, c], h[:, c])[:len(x)] for c in (0, 1)], 1)

# ---------- stage ----------
class SoundStage:
    def __init__(s, dur, clips, rooms): s.dur, s.n, s.dir, s.rooms = dur, int(dur * SR), clips, rooms; s.bus, s.send, s.log, s._c = {}, {}, [], {}; s.solo = None     # set solo to a list to keep every cue on its own, for checking
    def clip(s, name):
        if name not in s._c:
            f = next((p for e in ("", ".flac", ".wav", ".mp3", ".ogg") for p in (os.path.join(s.dir, name + e),) if os.path.isfile(p)), None)
            if not f: raise SystemExit(f"No sound called '{name}' in {s.dir}")
            s._c[name] = read(f)
        return s._c[name]
    def play(s, name, at, g, *, sync=None, off=0., dur=None, semi=0., rate=None, rev=False, loop=False, hp=None, lp=None, cut=None, pan=0., width=1., fi=.002, fo=.03, gain=None, room=None, wet=.25, bus="fx", drive=None, level=None):
        """at: second where the clip's `sync` point lands (its onset by default). g: level in dB, relative to a common loudness.
        pan, gain, cut (low-pass Hz) and rate (playback speed) may be functions of picture time."""
        x = s.clip(name)[int(off * SR):] if isinstance(name, str) else name; lvl = loud(x) if level is None else level; x = x[::-1] if rev else x
        r0 = 2 ** (semi / 12)
        if loop: n = int(dur * r0 * SR) + SR; f = min(len(x) // 3, int(.4 * SR)); w = np.sin(np.linspace(0, np.pi / 2, f))[:, None]; y = x.copy()
        while loop and len(y) < n: y = np.vstack([y[:-f], y[-f:] * w[::-1] + x[:f] * w, x[f:]])
        if loop: x = y
        if r0 != 1 or rate is not None:
            if r0 > 1.05: x = flt(x, hi=min(22000, SR * .46 / r0), o=4)
            m = int((dur or len(x) / SR / r0) * SR) if rate is None else int((dur or 60) * SR); rr = np.full(m, r0) if rate is None else r0 * np.asarray(rate(at + np.arange(m) / SR)); p = np.concatenate([[0], np.cumsum(rr)[:-1]]); p = p[p < len(x) - 2]; i = p.astype(int); f = (p - i)[:, None]; a, b, c, d = x[np.maximum(i - 1, 0)], x[i], x[i + 1], x[np.minimum(i + 2, len(x) - 1)]
            x = b + .5 * f * (c - a + f * (2 * a - 5 * b + 4 * c - d + f * (3 * (b - c) + d - a)))       # Catmull-Rom interpolation
        if dur: x = x[:int(dur * SR)]
        hit = sync is None and not loop and fi < .05; sync = (onset(x) if hit else 0.) if sync is None else sync
        x = flt(x, hp, lp); x = warm(x / (np.abs(x).max() + 1e-9), drive) if drive else x
        if drive: lvl = loud(x)
        n = len(x); t0 = at - sync; t = t0 + np.arange(n) / SR; x = x.copy()
        k = min(n, max(1, int(fi * SR))); x[:k] *= (.5 - .5 * np.cos(np.pi * np.arange(k) / k))[:, None]; k = min(n, max(1, int(fo * SR))); x[-k:] *= (.5 + .5 * np.cos(np.pi * np.arange(k) / k))[:, None]
        if cut is not None: x = sweep_lp(x, np.asarray(cut(t)) * np.ones(n))
        G = db(g - lvl - 20); x = limit(x, db(lvl + 13), .0012)                                  # rounds off needle-sharp clicks, keeps their body
        if gain is not None: x *= np.asarray(gain(t) * np.ones(n))[:, None]
        P = np.clip(np.asarray(pan(t) if callable(pan) else pan) * np.ones(n), -1, 1); L, R = np.cos((P + 1) * np.pi / 4) * 2 ** .5, np.sin((P + 1) * np.pi / 4) * 2 ** .5
        if x.shape[1] == 1:                                                                # mono source: level plus a tiny arrival-time difference between the ears
            d = P * .00028 * SR; j = np.arange(n); m = x[:, 0]; x = np.stack([np.interp(j - np.maximum(d, 0), j, m) * L, np.interp(j + np.minimum(d, 0), j, m) * R], 1)
        else: mid, sd = x.mean(1), (x[:, 0] - x[:, 1]) / 2 * width; x = np.stack([(mid + sd) * L, (mid - sd) * R], 1)
        x *= G; s._add(s.bus, bus, t0, x); s.solo is None or s.solo.append((name if isinstance(name, str) else '(made)', at, bus, t0, x.astype('f4'), hit)); room and s._add(s.send, (bus, room), t0, x * wet); s.log.append((round(t0, 3), round(at, 3), round(t0 + n / SR, 3), name if isinstance(name, str) else "(made)", g)); return s
    def _add(s, d, k, t0, x):
        b = d.setdefault(k, np.zeros((s.n, 2))); i = int(round(t0 * SR)); a, e = max(i, 0), min(i + len(x), s.n)
        if e > a: b[a:e] += x[a - i:e - i]
    def render(s, bus): o = s.bus.get(bus, np.zeros((s.n, 2))).copy(); return o + sum((conv(x, s.rooms[r]) for (b, r), x in s.send.items() if b == bus), np.zeros((s.n, 2)))
def onset(x):
    """Where the main hit of a clip begins: walk back from its loudest 2 ms to the foot of the attack."""
    m = np.abs(flt(x if x.ndim == 1 else x.mean(1), 100)); h = int(.002 * SR); e = np.sqrt(np.add.reduceat(m ** 2, np.arange(0, len(m), h)) / h); p = int(e.argmax()); k = p
    while k > 0 and p - k < 25 and e[k - 1] > .22 * e[p]: k -= 1
    return k * h / SR
def swell(x, semi=0.): e = smooth(np.abs(x).mean(1), 5); return float(e.argmax() / SR / 2 ** (semi / 12))                      # where a pull or slide is loudest

# ---------- mix desk ----------
def fit(x, n): x = stereo(x); return np.vstack([x, np.zeros((max(0, n - len(x)), 2))])[:n]
def voice_chain(x, n, air=.2, body=.1, room_amount=.04, squeeze=.35):
    """Clean and place a finished voiceover. Gentle by default, because the supplied file is already the performance we want."""
    v = flt(fit(x, n).mean(1), 75); v = v + air * band(v, 2400, 6200) + body * band(v, 110, 240)
    e = np.sqrt(np.maximum(smooth(v ** 2, 12), 1e-9)); top = np.percentile(e[e > e.max() * .05], 60); v = v * np.where(e > top, (e / top) ** -squeeze, 1.); v /= np.abs(v).max() + 1e-9
    V = np.stack([v, v], 1); return V + room_amount * conv(V, room(.7, 300, 7000, .012, seed=7)) if room_amount else V
def speaking(V): v = V.mean(1); return smooth((np.sqrt(np.maximum(smooth(v ** 2, 9), 0)) > .02).astype(float), 2.2).clip(0, 1)      # 0..1 curve: is someone talking?
def make_way(x, act, mid=.55, rest=.3):
    """Step back while someone speaks, mostly in the range where speech lives, so the air and the weight stay."""
    m = band(x, 450, 4200, 1); return (x - m) * (1 - rest * act)[:, None] + m * (1 - mid * act)[:, None]
def tape_stop(x, a, b):
    """Everything slows and sinks in pitch between a and b, as if the power failed."""
    y = x.copy(); i, j = int(a * SR), min(int(b * SR), len(x) - 2); u = np.linspace(0, 1, j - i); p = i + np.cumsum(np.maximum(.08, 1 - u ** 1.4)); k = p.astype(int); f = (p - k)[:, None]; y[i:j] = (x[k] * (1 - f) + x[k + 1] * f) * (np.cos(u ** 2 * np.pi / 2) ** 1.5)[:, None]; return y
def silence(x, a, b): g = np.ones(len(x)); g[int(a * SR):int(b * SR)] = 0; return x * smooth(g, 60).clip(0, 1)[:, None]
def level(x, target): return x * db(target - loud(x, .4))                                 # bring a whole track to a common loudness before mixing
def master(stems, out, folder=None, lufs=-14.5, peak=-1.5, fade_in=.06, fade_out=1.2, solo=None):
    """Sum the stems, set the final loudness, catch the peaks, write the file and (with folder) the stems used by check_sound.py."""
    import pyloudnorm as pl
    n = len(next(iter(stems.values()))); t = np.arange(n) / SR; fade = np.clip(t / fade_in, 0, 1) * (.5 + .5 * np.cos(np.pi * np.clip((t - (n / SR - fade_out)) / (fade_out * .95), 0, 1)))
    mix = sum(stems.values()) * fade[:, None]; m = pl.Meter(SR); g = db(lufs - m.integrated_loudness(mix)); before = 20 * np.log10(np.abs(mix * g).max()); mix = limit(mix * g, db(peak), .004)
    sf.write(out, mix, SR, subtype="PCM_24"); print(f"{out}: {n / SR:.2f} s | {m.integrated_loudness(mix):.1f} LUFS | peak {20 * np.log10(np.abs(mix).max()):.1f} dB (before the limiter {before:.1f})")
    if folder:
        os.makedirs(folder, exist_ok=True)
        for k, x in stems.items(): sf.write(f"{folder}/stem_{k}.wav", x * g * fade[:, None], SR, subtype="PCM_24")
        np.save(f"{folder}/solo.npy", np.array([(*c, g) for c in solo or []], dtype=object), allow_pickle=True)
    return mix
