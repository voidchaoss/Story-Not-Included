"""Score for Woven by Hand, played by FluidSynth from the free FluidR3 soundfont. Harmony follows the scenes; everything stops when the computer chokes."""
import os, subprocess, sys
import mido, numpy as np, soundfile as sf
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "engine"))
from soundstage import SR, conv, flt, room
DUR = 34.3; N = int(DUR * SR); SF2 = os.environ.get("SF2", "/usr/share/sounds/sf2/FluidR3_GM.sf2")
CUT = [0, 3.92, 9.62, 12.02, 14.98, 19.52, 22.40, 29.12, 34.3]; EIG = [13, 19, 8, 10, 15, 10, 22, 17]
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
def stem(ch, prog, TMP):
    m = mido.MidiFile(ticks_per_beat=960); tr = mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage("set_tempo", tempo=500000)); c = 9 if prog is None else 0
    if prog is not None: tr.append(mido.Message("program_change", program=prog, channel=c))
    ev = sorted([(t, 1, p, v) for t, d, p, v in notes[ch]] + [(t + d, 0, p, 0) for t, d, p, v in notes[ch]]); last = 0
    for t, on, p, v in ev: k = int(round(t * 1920)); tr.append(mido.Message("note_on" if on else "note_off", note=p, velocity=v, time=max(0, k - last), channel=c)); last = max(last, k)
    f = f"{TMP}/m{ch}"; m.save(f + ".mid"); subprocess.run(["fluidsynth", "-ni", "-q", "-g", "0.6", "-R", "0", "-C", "0", "-r", str(SR), "-F", f + ".wav", SF2, f + ".mid"], check=True, capture_output=True); x, _ = sf.read(f + ".wav"); o = np.zeros((N, 2)); n = min(N, len(x)); o[:n] = x[:n]; return o / (np.abs(o).max() + 1e-9)
def score(tmp):
    st = lambda ch, prog, *f: flt(stem(ch, prog, tmp), *f)
    m = .30 * st(48, 48, 160, 5200) + .20 * st(89, 89, 90, 3000) + .34 * st(43, 43, 34, 1400) + .34 * st(45, 45, 120) + .36 * st(0, 0)
    return m + .34 * conv(m, room(2.4, 180, 6500, .018, seed=1, tail=1))
