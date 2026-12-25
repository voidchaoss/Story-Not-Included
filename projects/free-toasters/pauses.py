"""Lengthens the pauses at the turns of the story. Not one spoken word is cut, stretched or changed.
voice_original.wav (the user's recording) -> voice.wav, words_original.json -> words.json (same words, moved by the added silence)."""
import json, numpy as np, soundfile as sf
LEAD, TAIL = .5, 5.0
ADD = {6: .9, 18: .8, 21: .5, 27: .8, 32: .3, 34: .9, 37: .4, 43: 1.5, 49: .6, 51: 1.0, 55: 1.1, 60: .6, 65: .3, 67: .9, 74: .3, 77: 1.2, 82: .5, 83: .3, 85: .25}      # seconds added after line n
x, sr = sf.read("voice_original.wav"); h = sr // 100; e = 20 * np.log10(np.sqrt(np.add.reduceat(x ** 2, np.arange(0, len(x), h)) / h) + 1e-7); q = np.r_[e < -45, False]; runs, s = [], None
for i, v in enumerate(q):
    if v and s is None: s = i
    if not v and s is not None:
        if i - s >= 18: runs.append((s / 100, i / 100))
        s = None
D = json.load(open("words_original.json")); L = D["lines"]; cut = {}
for i, (a, b) in enumerate(zip(L, L[1:])):                      # the recogniser's line ends are rough: snap them to the measured silences
    lo, hi = a["words"][-1][0], b["words"][min(1, len(b["words"]) - 1)][1]; R = [r for r in runs if r[1] > lo + .1 and r[0] < hi and abs((r[0] + r[1]) / 2 - (a["end"] + b["start"]) / 2) < 1.8]
    if not R: continue
    r = min(R, key=lambda r: abs((r[0] + r[1]) / 2 - (a["end"] + b["start"]) / 2)); a["end"] = r[0]; a["words"][-1][1] = r[0]; b["start"] = r[1]; b["words"][0][0] = r[1]; b["words"][0][1] = max(b["words"][0][1], r[1] + .12); cut[i] = (r[0] + r[1]) / 2
    for w in a["words"]: w[0], w[1] = min(w[0], r[0] - .05), min(w[1], r[0])
    for w in b["words"][1:]: w[0], w[1] = max(w[0], b["words"][0][1]), max(w[1], b["words"][0][1] + .05)
assert all(i in cut for i in ADD), [i for i in ADD if i not in cut]
P = sorted((cut[i], s) for i, s in ADD.items()); out, last = [np.zeros(int(LEAD * sr))], 0
for c, s in P: k = int(c * sr); out += [x[last:k], np.zeros(int(s * sr))]; last = k
out += [x[last:], np.zeros(int(TAIL * sr))]; y = np.concatenate(out); sf.write("voice.wav", y, sr, subtype="PCM_16")
new = lambda t: round(t + LEAD + sum(s for c, s in P if c <= t), 3)
for l in L: l["start"], l["end"] = new(l["start"]), new(l["end"]); l["words"] = [[new(a), new(b), w] for a, b, w in l["words"]]
D["duration"] = round(len(y) / sr, 3); json.dump(D, open("words.json", "w"), indent=1, ensure_ascii=False); print(f"{len(x) / sr:.2f} s -> {len(y) / sr:.2f} s")
if __name__ == "__main__": [print(f"{i:2d} {l['start']:7.2f} {l['end']:7.2f}  {l['text']}") for i, l in enumerate(L)]
