"""Map a music track so the film can be cut and mixed to it: python music.py TRACK [--out music.json]
Prints tempo, key, loudness, how the energy moves and the biggest arrivals. --out also saves the beat times."""
import argparse, json, sys
import librosa, numpy as np, pyloudnorm as pl, soundfile as sf
p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("track"); p.add_argument("--out"); o = p.parse_args()
X, sr = sf.read(o.track, always_2d=True); d = len(X) / sr; x = librosa.resample(X.mean(1), orig_sr=sr, target_sr=22050); hop = 512; on = librosa.onset.onset_strength(y=x, sr=22050, hop_length=hop)
tempo, beats = librosa.beat.beat_track(onset_envelope=on, sr=22050, hop_length=hop); beats = librosa.frames_to_time(beats, sr=22050, hop_length=hop); tempo = float(np.atleast_1d(tempo)[0])
C = librosa.feature.chroma_cqt(y=x, sr=22050).mean(1); maj, mnr = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]), np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17]); K = [(np.corrcoef(np.roll(q, i), C)[0, 1], librosa.midi_to_note(60 + i, octave=False) + m) for i in range(12) for q, m in ((maj, " major"), (mnr, " minor"))]
r = librosa.feature.rms(y=x, hop_length=hop)[0]; t = librosa.times_like(r, sr=22050, hop_length=hop); step = 2.0 if d < 240 else 5.0; E = [(a, float(20 * np.log10(np.sqrt((r[(t >= a) & (t < a + step)] ** 2).mean()) + 1e-6))) for a in np.arange(0, d - step / 2, step)]; top = max(e for _, e in E)
jump = sorted(((b[1] - a[1], b[0]) for a, b in zip(E, E[1:])), reverse=True)[:5]
print(f"{d:.1f} s, {sr} Hz, {X.shape[1]} channel(s), {pl.Meter(sr).integrated_loudness(X):.1f} LUFS | about {tempo:.0f} beats a minute (could be half or double) | probably {max(K)[1]}")
print("Energy, 0 = loudest:"); [print(f"  {a:6.0f} s  {e - top:6.1f} dB  " + "#" * max(0, int(40 + (e - top) * 1.6))) for a, e in E]
print("Biggest arrivals:", ", ".join(f"{a:.0f} s (+{j:.0f} dB)" for j, a in sorted(jump, key=lambda q: q[1]) if j > 1.5) or "none, it stays level"); print("Listen for: whether it is really instrumental. This tool cannot tell singing from a lead instrument.")
if o.out: json.dump(dict(duration=d, tempo=tempo, key=max(K)[1], beats=[round(float(b), 3) for b in beats], energy=[[float(a), round(e - top, 1)] for a, e in E]), open(o.out, "w")); print("Saved to", o.out)
