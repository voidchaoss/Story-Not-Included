"""Score, sound effects and final mix for Woven by Hand. Everything is synthesised or played from the free FluidR3 soundfont."""
import os, subprocess, sys
import mido, numpy as np, soundfile as sf
from scipy.signal import butter, fftconvolve, resample_poly, sosfilt, sosfiltfilt
SR = 48000; DUR = 34.3; N = int(DUR * SR); rng = np.random.default_rng(4); OUT, VO, TMP = sys.argv[1], sys.argv[2], sys.argv[3]; SF2 = os.environ.get("SF2", "/usr/share/sounds/sf2/FluidR3_GM.sf2")
CUT = [0, 3.92, 9.62, 12.02, 14.98, 19.52, 22.40, 29.12, 34.3]; EIG = [13, 19, 8, 10, 15, 10, 22, 17]
def flt(x, lo=None, hi=None, o=2):
    if lo: x = sosfilt(butter(o, lo, "hp", fs=SR, output="sos"), x, axis=0)
    if hi: x = sosfilt(butter(o, hi, "lp", fs=SR, output="sos"), x, axis=0)
    return x
def put(b, t, x, g=1., pan=0.):
    i = int(t * SR); x = x if x.ndim == 2 else np.stack([x * np.cos((pan + 1) * np.pi / 4), x * np.sin((pan + 1) * np.pi / 4)], 1) * 1.2; a, e = max(i, 0), min(i + len(x), N)
    if e > a: b[a:e] += x[a - i:e - i] * g
def env(n, a, r): e = np.ones(n); k = min(n, max(1, int(a * SR))); e[:k] = .5 - .5 * np.cos(np.pi * np.arange(k) / k); m = min(n, max(1, int(r * SR))); e[-m:] *= .5 + .5 * np.cos(np.pi * np.arange(m) / m); return e
def reverb(x, T=1.8, pre=.018, lo=180, hi=6500, seed=1):
    r = np.random.default_rng(seed); n = int(T * SR); h = r.standard_normal((n, 2)) * np.exp(-6.9 * np.arange(n) / n)[:, None]; h = flt(h, lo, hi); h /= np.sqrt((h ** 2).sum(0)); h = np.vstack([np.zeros((int(pre * SR), 2)), h]); return np.stack([fftconvolve(x[:, c], h[:, c])[:len(x)] for c in (0, 1)], 1)
# ---------- score ----------
notes = {}
def note(ch, p, t, d, v): notes.setdefault(ch, []).append((t, max(.05, d), p, int(np.clip(v, 1, 127))))
def grid(s): return [CUT[s] + (CUT[s + 1] - CUT[s]) * i / EIG[s] for i in range(EIG[s] + 1)]
D2, F2, G2, A2, Bb1, C2 = 38, 41, 43, 45, 34, 36
CH = [[(0, D2, (62, 65, 69))], [(0, Bb1, (62, 65, 70)), (10, F2 - 12, (60, 65, 69))], [(0, G2 - 12, (62, 67, 70))], [(0, D2, (62, 65, 69)), (5, C2, (64, 67, 72))], [(0, Bb1, (62, 65, 70)), (8, F2 - 12, (60, 65, 69))], [(0, G2 - 12, (62, 67, 70)), (5, A2 - 12, (61, 64, 69))], [(0, D2, (62, 65, 69)), (6, D2, (63, 66, 69))], [(0, Bb1, (62, 65, 70, 74)), (6, F2 - 12, (60, 65, 69, 72)), (10, D2, (62, 66, 69, 74))]]
for s in range(8):
    g = grid(s); L = CH[s] + [(EIG[s], None, None)]
    for (i, bass, tri), (j, _, _) in zip(L, L[1:]):
        t0, t1 = g[i], g[j]
        if s == 6 and i == 6: t1 = 26.62                      # everything drops out when the computer chokes
        for p in tri: note(48, p, t0, t1 - t0 + .25, 52 + 5 * s if s < 7 else 74); note(89, p - 12, t0, t1 - t0 + .3, 60)
        note(43, bass, t0, t1 - t0 + .1, 78); note(43, bass + 12, t0, t1 - t0 + .1, 58)
        for k in range(i, j):
            t = g[k]
            if s == 6 and t > 26.5: continue
            a = tri[(k * 2 + (k // 3)) % len(tri)] + (12 if k % 4 == 3 else 0); acc = 1.25 if (k - i) % 4 == 0 else .85
            if s not in (0, 7): note(45, a, t, .25, 66 * acc)
            if s in (0, 7) or (s == 4): note(0, a + 12, t, .9, (50 if s != 7 else 56) * acc)
            if s in (2, 5, 6): note(45, bass + 12, t + (g[k + 1] - t) / 2, .15, 50)
for p, d in ((38, 0), (50, 0), (57, .04), (62, .06), (66, .08), (74, .11)): note(0, p, 32.28 + d, 2.2, 76)     # major chord on "the thread"
for p in (50, 57, 62, 66, 69): note(48, p, 27.98, 1.5, 84)                                                       # "held"
def stem(ch, prog):
    m = mido.MidiFile(ticks_per_beat=960); tr = mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage("set_tempo", tempo=500000)); c = 9 if prog is None else 0
    if prog is not None: tr.append(mido.Message("program_change", program=prog, channel=c))
    ev = sorted([(t, 1, p, v) for t, d, p, v in notes[ch]] + [(t + d, 0, p, 0) for t, d, p, v in notes[ch]]); last = 0
    for t, on, p, v in ev: k = int(round(t * 1920)); tr.append(mido.Message("note_on" if on else "note_off", note=p, velocity=v, time=max(0, k - last), channel=c)); last = max(last, k)
    f = f"{TMP}/m{ch}"; m.save(f + ".mid"); subprocess.run(["fluidsynth", "-ni", "-q", "-g", "0.6", "-R", "0", "-C", "0", "-r", str(SR), "-F", f + ".wav", SF2, f + ".mid"], check=True, capture_output=True); x, _ = sf.read(f + ".wav"); o = np.zeros((N, 2)); n = min(N, len(x)); o[:n] = x[:n]; return o / (np.abs(o).max() + 1e-9)
mus = .30 * flt(stem(48, 48), 160, 5200) + .20 * flt(stem(89, 89), 90, 3000) + .34 * flt(stem(43, 43), 34, 1400) + .34 * flt(stem(45, 45), 120) + .36 * stem(0, 0)
mus = mus + .34 * reverb(mus, 2.4)
# ---------- effects ----------
fx = np.zeros((N, 2)); wet = np.zeros((N, 2))
def whoosh(tc, dur, g=1., f0=260, f1=2600, dirn=0):
    """Noise whose loudness and brightness follow the speed of the camera move; the peak sits on the cut."""
    n = int(dur * SR); u = np.linspace(0, 1, n); pk = .42; sp = np.where(u < pk, np.sin(np.pi / 2 * np.clip(u / pk, 0, 1)) ** 2.6, np.cos(np.pi / 2 * np.clip((u - pk) / (1 - pk), 0, 1)) ** 2.0); x = rng.standard_normal(n); out = np.zeros(n); B = 1024; w = np.hanning(2 * B)
    X = np.concatenate([x, np.zeros(2 * B)]); fr = np.fft.rfftfreq(2 * B, 1 / SR); out = np.zeros(n + 2 * B)
    for i in range(0, n, B): c = f0 * (f1 / f0) ** sp[min(i, n - 1)]; H = np.exp(-(np.log2(np.maximum(fr, 20) / c) / .85) ** 2) * (400 / np.maximum(fr, 200)) ** .35; out[i:i + 2 * B] += np.fft.irfft(np.fft.rfft(X[i:i + 2 * B] * w) * H)
    y = out[:n] * sp; y /= np.abs(y).max(); p = np.linspace(-.7, .7, n) * dirn; s = np.stack([y * np.cos((p + 1) * np.pi / 4), y * np.sin((p + 1) * np.pi / 4)], 1); put(fx, tc - pk * dur, s, .30 * g); put(wet, tc - pk * dur, s, .16 * g)
def hit(t, g=1., f=(92, 40), d=.9, click=.3): n = int(d * SR); u = np.arange(n) / SR; ph = 2 * np.pi * np.cumsum(f[1] + (f[0] - f[1]) * np.exp(-u * 16)) / SR; x = np.sin(ph) * np.exp(-u * 5.2) * env(n, .003, .2) + click * flt(rng.standard_normal(n), 300, 2600) * np.exp(-u * 42); put(fx, t, x, .55 * g); put(wet, t, x, .14 * g)
def paper(t, g=1., pan=0., d=.22): n = int(d * SR); u = np.linspace(0, 1, n); x = flt(rng.standard_normal(n), 1400, 9000) * (np.sin(np.pi * u ** .45) ** 2) * (1 + .7 * np.repeat(rng.standard_normal(n // 240 + 1), 240)[:n]); put(fx, t, x / np.abs(x).max(), .13 * g, pan); put(wet, t, x / np.abs(x).max(), .05 * g, pan)
def tick(t, g=1., pan=0., f=2600): n = int(.05 * SR); u = np.arange(n) / SR; x = np.sin(2 * np.pi * f * u) * np.exp(-u * 160) + .6 * flt(rng.standard_normal(n), 2500) * np.exp(-u * 260); put(fx, t, x, .12 * g, pan); put(wet, t, x, .06 * g, pan)
def ding(t, f=1320, g=1., d=1.6): n = int(d * SR); u = np.arange(n) / SR; x = sum(a * np.sin(2 * np.pi * f * r * u) * np.exp(-u * k) for r, a, k in ((1, 1, 3.5), (2.76, .42, 6), (5.4, .2, 11))) * env(n, .002, .3); put(fx, t, x, .10 * g); put(wet, t, x, .13 * g)
def slide(t, f0, f1, d, g=1.): n = int(d * SR); u = np.linspace(0, 1, n); e = u * u * (3 - 2 * u); ph = 2 * np.pi * np.cumsum(f0 * (f1 / f0) ** e) / SR; x = (np.sin(ph) + .3 * np.sin(2 * ph)) * env(n, .04, .12); put(fx, t, x, .10 * g); put(wet, t, x, .10 * g)
for tc, d, g, f1, dr in ((.0, 1.4, .8, 1700, -1), (2.45, 1.3, .8, 2200, 0), (3.92, 1.7, 1.25, 3600, 0), (6.02, 1.2, .8, 2400, 0), (7.75, 1.6, .9, 2000, 0), (9.62, 1.35, 1.2, 3400, 0), (12.02, 1.25, 1.15, 3200, 1), (13.66, .95, .7, 2300, 1), (14.98, 1.3, 1.15, 3000, 1), (17.10, 1.3, .65, 1900, 1), (19.52, 1.2, 1.15, 3400, 0), (22.40, 1.35, 1.15, 2800, 0), (24.32, .9, .9, 2600, -1), (25.85, .9, .6, 2000, 0), (28.12, .9, .8, 2200, 1), (29.06, 1.0, .5, 1900, 0)): whoosh(tc, d, g, f1=f1, dirn=dr)
hit(1.50, .8); hit(2.55, .75); hit(3.95, .7); [hit(3.98 + .085 * i, .34, (150, 70), .35, .7) for i in range(4)]; hit(6.72, .8); hit(8.95, .8); hit(10.72, .8); hit(12.80, .95); hit(14.04, .95); hit(18.32, .8); hit(24.74, 1.25, (110, 34), 1.4); hit(26.62, 1.1, (120, 28), 1.6, .1); hit(28.02, .9, (80, 36), 1.6); hit(32.28, .75, (74, 36), 1.8, .12)
for t, p in ((6.6, .3), (8.4, .4), (12.25, -.2), (13.55, .3), (15.78, 0), (4.15, .5)): paper(t, 1., p)
for i in range(14): tick(10.0 + i * .062, .55, rng.uniform(-.5, .5), 1900)
for i in range(3): tick(20.05 + i * .2, .8, .2, 1500); paper(20.05 + i * .2, .5, .2, .2)
for t in (21.68, 22.12): hit(t, .55, (210, 95), .28, 1.6); tick(t + .16, .9, 0, 900)
paper(21.95, 1.1, 0, .4)
for i in range(6): t = 30.72 + .42 + i * .23; tick(t + .1, .8, -.3 if i % 2 else .3, 2200); paper(t, .5, .2, .18)
ding(32.30, 1175, .9); ding(12.86, 1568, .5); ding(14.10, 784, .5)
n = int(2.3 * SR); u = np.arange(n) / SR; sq = np.where((u * 2.5) % 1 < .5, 750., 2000.); al = np.sin(2 * np.pi * np.cumsum(sq) / SR); al = flt(al, 400, 3200) * env(n, .03, .08) * (.55 + .45 * np.exp(-u * 1.2)); put(fx, 24.33, al, .055); put(wet, 24.33, al, .06)                       # two-tone alarm, kept low under the voice
n = int(4.0 * SR); u = np.linspace(0, 1, n); rum = flt(rng.standard_normal((n, 2)), 28, 150, 3); rum *= (np.sin(np.pi / 2 * np.clip(u * 3, 0, 1)) ** 2)[:, None] * env(n, .2, .25)[:, None]; put(fx, 22.62, rum / np.abs(rum).max(), .22)
slide(26.50, 620, 60, .5, 1.1); slide(27.30, 110, 440, .62, 1.0); [tick(27.36 + .1 * i, 1., -.2 + .1 * i, 1700 + 160 * i) for i in range(6)]
room = flt(rng.standard_normal((N, 2)), 60, 900) ; room *= .0035 / room.std(); fx += room + .9 * reverb(wet, 1.9, seed=3)
# ---------- voice and mix ----------
v, sr = sf.read(VO); v = resample_poly(v, SR // 1000, sr // 1000); v = np.concatenate([v, np.zeros(max(0, N - len(v)))])[:N]; v = flt(v, 85); v = v + .28 * sosfiltfilt(butter(2, [2400, 6200], "bp", fs=SR, output="sos"), v) + .16 * sosfiltfilt(butter(2, [110, 240], "bp", fs=SR, output="sos"), v)
e = np.sqrt(np.maximum(sosfiltfilt(butter(1, 12, "lp", fs=SR, output="sos"), v ** 2), 1e-9)); th = .09; v = v * np.where(e > th, (e / th) ** -.42, 1.); v /= np.abs(v).max(); V = np.stack([v, v], 1); V = V + .055 * reverb(V, .7, .012, 300, 7000, 7)
act = sosfiltfilt(butter(1, 2.2, "lp", fs=SR, output="sos"), (np.sqrt(np.maximum(sosfiltfilt(butter(1, 9, "lp", fs=SR, output="sos"), v ** 2), 0)) > .02).astype(float)).clip(0, 1); t = np.arange(N) / SR
mus *= (1 - .60 * act)[:, None]; fx *= (1 - .50 * act)[:, None]; f_in = np.clip(t / .25, 0, 1); f_out = .5 + .5 * np.cos(np.pi * np.clip((t - 33.0) / 1.25, 0, 1)); MU, FX = .36, .50; mix = (.50 * V + MU * mus + FX * fx) * (f_in * f_out)[:, None]
import pyloudnorm as pl
m = pl.Meter(SR); g = 10 ** ((-14.5 - m.integrated_loudness(mix)) / 20); mix *= g; k = 10 ** (-1.2 / 20); pk = np.abs(mix).max(1); w = int(.004 * SR); from_ = np.maximum.reduce([np.roll(pk, s) for s in range(-w, w + 1, 16)]); gr = np.minimum(1, k / np.maximum(from_, 1e-9)); gr = sosfiltfilt(butter(1, 40, "lp", fs=SR, output="sos"), gr).clip(0, 1); mix = np.clip(mix * np.minimum(gr, 1)[:, None], -k, k)
sf.write(OUT, mix, SR, subtype="PCM_24"); r = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)
sp = act > .6; print("LUFS", round(m.integrated_loudness(mix), 1), "peak dB", round(20 * np.log10(np.abs(mix).max()), 2), "| while speaking: voice", round(r((.5 * g * V)[sp]), 1), "music", round(r((MU * g * mus)[sp]), 1), "fx", round(r((FX * g * fx)[sp]), 1), "dB | max limiting", round(20 * np.log10(gr.min()), 1), "dB")
