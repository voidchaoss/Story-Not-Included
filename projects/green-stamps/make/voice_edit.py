"""The narration as used in the film. Input: the user's recording with one word patched ("grown" -> their own "Green" from 0:48).
Only silence is added here: a lead-in, longer breaths at the turns of the story, and a tail. No speech is cut, stretched or moved within a line."""
import json, sys, numpy as np, soundfile as sf
from scipy.signal import resample_poly
P = sys.argv[1] + "/"; LEAD, TAIL = .5, 3.6
ADD = {15: .6, 30: .3, 45: .7, 49: .5, 50: .4, 55: .8, 61: .3, 64: .3, 69: .8, 70: .4, 73: .2, 74: .2, 76: .3}     # script line (from 0): seconds added after it
x, sr = sf.read(P + "originals/narration-green-patched.flac"); L = json.load(open(P + "make/words_original.json"))["lines"]
def quiet(a, b):                                                         # the quietest 20 ms in the pause
    t = np.arange(a, b, .01); return t[np.argmin([np.sqrt((x[int(q * sr):int((q + .02) * sr)] ** 2).mean()) for q in t])] + .01
out = [np.zeros(int(LEAD * sr))]; last = 0
for i, s in sorted(ADD.items()):
    c = int(quiet(L[i]["end"] + .12, L[i + 1]["start"] - .08) * sr); seg = x[last:c].copy(); n = int(.008 * sr); seg[-n:] *= np.linspace(1, 0, n)
    if last: seg[:n] *= np.linspace(0, 1, n)
    out += [seg, np.zeros(int(s * sr))]; last = c
seg = x[last:].copy(); seg[:n] *= np.linspace(0, 1, n); seg[-n:] *= np.linspace(1, 0, n); out += [seg, np.zeros(int(TAIL * sr))]
y = resample_poly(np.concatenate(out), 2, 1); sf.write(P + "voice.wav", y.astype("f4"), 48000, subtype="PCM_24"); print(round(len(y) / 48000, 2), "s")
