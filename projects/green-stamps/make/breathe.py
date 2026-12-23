"""Opens the pauses of the delivered voiceover at the chapter turns and before the key lines. No word is touched.
Reads voice.wav + words_raw.json (times in the file as delivered), writes voice_film.wav + words.json (times in the film)."""
import json, os, shutil, numpy as np, soundfile as sf
LEAD, TAIL = .7, 7.0                                                             # quiet before the first word, room for the last picture
ADD = {3: .6, 10: 1.3, 23: 1.2, 29: .2, 44: 1.3, 47: .35, 67: 1.5, 72: .3, 82: 1.2, 86: .6, 93: .5, 98: 1.5, 111: .8, 116: .5, 117: 1.3, 126: 1.4, 127: .2, 131: 1.1}      # after line n: seconds
if not os.path.exists("words_raw.json"): shutil.copy("words.json", "words_raw.json")
W = json.load(open("words_raw.json")); L = W["lines"]; x, sr = sf.read("voice.wav"); e = np.sqrt(np.convolve(x**2, np.ones(int(.03*sr))/int(.03*sr), "same")); out = [np.zeros(int(LEAD*sr))]; last = 0; shift = LEAD; pos = 0
q = []
for i, l in enumerate(L):
    s0 = shift
    for k in l["words"]: k[0] += s0; k[1] += s0
    a, b = l["start"], l["end"]; l["start"] += s0; l["end"] += s0
    if i in ADD:
        n = L[i+1]["start"]; lo, hi = int((b - .05)*sr), int((n + .05)*sr); c = lo + int(np.argmin(e[lo:hi])); q.append((i, round(c/sr, 2), round(20*np.log10(e[c] + 1e-9)))); f = int(.006*sr); g = x[last:c].copy(); g[-f:] *= np.linspace(1, 0, f); x[c:c+f] *= np.linspace(0, 1, f); out += [g, np.zeros(int(ADD[i]*sr))]; last = c; shift += ADD[i]
out += [x[last:], np.zeros(int(TAIL*sr))]; y = np.concatenate(out); sf.write("voice_film.wav", y, sr, subtype="PCM_16"); W["duration"] = round(len(y)/sr, 3); json.dump(W, open("words.json", "w"), indent=0, ensure_ascii=False)
print("cut points (line, second, level dB):", q); print("film length", W["duration"], "last word ends", L[-1]["end"])
