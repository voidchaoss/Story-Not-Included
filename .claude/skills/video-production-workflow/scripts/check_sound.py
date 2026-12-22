"""Measure a mix made by soundmix.py: python check_sound.py PROJECT [--cues]
Is the voice clear over everything else, word by word? Do hits land on their frame? Does any effect repeat, hide, click or jump at a cut?
Needs words.json (from voice.py check). --cues lists every sound and how far it stands out. Measuring is not listening: say so to the user."""
import collections, json, os, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt
R = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] not in ("-h", "--help") else sys.exit(__doc__); T = R + "/.mix/"; SR = 48000; M = sf.read(R + "/mix.wav")[0]; N = len(M)
S = {f[5:-4]: sf.read(T + f)[0] for f in sorted(os.listdir(T)) if f.startswith("stem_")}; V = S["voice"]; O = sum(x for k, x in S.items() if k != "voice"); rms = lambda x: 10 * np.log10((x ** 2).mean() + 1e-12) if len(x) else -120.
Q = np.load(T + "solo.npy", allow_pickle=True); HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE]
import render
film, _ = render.film(R, 324); b = butter(3, [500, 4000], "bp", fs=SR, output="sos"); Vb, Ob = sosfiltfilt(b, V, axis=0), sosfiltfilt(b, O, axis=0); W = [w for l in json.load(open(R + "/words.json"))["lines"] for w in l["words"]]
c = sorted((rms(Vb[int(a * SR):int(e * SR)]) - rms(Ob[int(a * SR):int(e * SR)]), w, a) for a, e, w in W if e > a); talk = np.zeros(N, bool); [talk.__setitem__(slice(int(a * SR), int(e * SR)), True) for a, e, _ in W]
print(f"VOICE over the rest, 500-4000 Hz: typical {np.median([x[0] for x in c]):.0f} dB (aim for 8 or more). Weakest: " + ", ".join(f"{w} {d:.0f} dB at {a:.1f} s" for d, w, a in c[:8]))
for name, on in (("while speaking", talk), ("in the gaps", ~talk)): print(f"LEVELS {name}: " + ", ".join(f"{k} {rms(x[on]):.0f} dB" for k, x in S.items()))
H = []
for n, at, bus, t0, x, hit, g in Q:
    if hit: y = np.abs(x.mean(1)); h = 96; e = np.sqrt(np.add.reduceat(y ** 2, np.arange(0, len(y), h)) / h); H.append(((t0 + int(np.argmax(e > .35 * e.max())) * h / SR - at) * 1000, n, at))
if H: print(f"TIMING of {len(H)} hits: typical {np.median([h[0] for h in H]):.0f} ms from the frame. Look at: " + (", ".join(f"{n} at {a:.2f} s ({d:+.0f} ms)" for d, n, a in sorted(H, key=lambda q: -abs(q[0]))[:6] if abs(d) > 60) or "nothing"))
u = collections.Counter(q[0] for q in Q); print(f"VARIETY: {len(Q)} cues from {len(u)} clips. Used more than once: " + (", ".join(f"{n} x{k}" for n, k in u.items() if k > 1) or "none") + ". Each repeat should mean something in the story.")
for t in getattr(film, "CUTS", []): i = int(t * SR); p = int(.4 * SR); a, e = rms(O[i - p:i]), rms(O[i:i + p]); print(f"CUT {t:6.2f} s: {a:.0f} -> {e:.0f} dB without the voice" + ("   big step, is it meant?" if abs(a - e) > 9 else ""))
J = lambda x: int((np.abs(np.diff(x, axis=0)) > .5).sum()); L = M.mean(1); q = [i / 10 for i in range(0, int(N / SR * 10) - 3) if rms(M[int(i * SR / 10):int((i + 4) * SR / 10)]) < -45]
print(f"CLICKS: {J(M)} sharp jumps in the mix, {J(V)} of them already in the voice | mono (phone speaker) loss {rms(M) - rms(np.stack([L, L], 1)):.1f} dB | near silence at: " + (", ".join(f"{x:.1f}" for x in q[:12]) or "nowhere"))
if "--cues" in sys.argv:
    F = [160 * 2 ** (k / 3) for k in range(20)]
    def bands(x): f = np.fft.rfftfreq(len(x), 1 / SR); p = (np.abs(np.fft.rfft(x * np.hanning(len(x))[:, None], axis=0)) ** 2).sum(1); return np.array([p[(f >= z / 1.122) & (f < z * 1.122)].sum() for z in F]) + 1e-12
    for n, at, bus, t0, x, hit, g in sorted(Q, key=lambda r: r[1]):
        i = int(round(t0 * SR)); y = x * g; lo, hi = max(0, -i), min(len(y), N - i); w = 4096 if hit else 24000
        if hi - lo < 2048: print(f"{at:7.2f} {n:18s} outside the film"); continue
        e = np.convolve((y ** 2).sum(1), np.ones(2400) / 2400, "same"); j = lo + int(e[lo:hi].argmax()); a = int(np.clip(j - w // 2, lo, max(lo, hi - w))); k = y[a:min(a + w, hi)]; d = 10 * np.log10(bands(k) / bands(M[i + a:i + a + len(k)] - k)); print(f"{at:7.2f} {n:18s} {bus:7s} stands out {np.sort(d)[-2:].mean():6.1f} dB, level {rms(k):4.0f} dB" + ("   hidden: raise it, move it or drop it" if np.sort(d)[-2:].mean() < (-2 if hit else -6) else ""))
