"""Everything about the narration.

  python voice.py plan  SCRIPT.txt --seconds 60 [--pauses 6] [--wpm 150]     is the script the right length? (no audio needed)
  python voice.py check VOICE.wav SCRIPT.txt [--out words.json]             compare a recording with the script, time every word, check the audio
  python voice.py srt   words.json --out captions.srt                       caption file in the script's own spelling

SCRIPT.txt holds only the spoken words, one line per phrase. `check` also works on a finished mix, to prove the voice can be understood."""
import argparse, difflib, json, os, re, sys
import numpy as np
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(); TENS = "x x twenty thirty forty fifty sixty seventy eighty ninety".split()
def say(n):
    if n < 20: return [ONES[n]]
    if n < 100: return [TENS[n // 10]] + ([ONES[n % 10]] if n % 10 else [])
    if n < 1000: return [ONES[n // 100], "hundred"] + (say(n % 100) if n % 100 else [])
    for v, w in ((10 ** 9, "billion"), (10 ** 6, "million"), (1000, "thousand")):
        if n >= v: return say(n // v) + [w] + (say(n % v) if n % v else [])
def plain(w):
    """Words as they sound: lower case, no punctuation, numbers spelled out (years in pairs)."""
    w = w.lower().replace("’", "'").replace("%", " percent").replace("&", " and "); o = []
    for x in re.findall(r"\d[\d,]*|[^\W\d_]+(?:'[^\W\d_]+)*", w):
        if x[0].isdigit(): n = int(x.replace(",", "")); o += say(n // 100) + (["hundred"] if n % 100 == 0 else (["oh"] if n % 100 < 10 else []) + say(n % 100)) if 1100 <= n <= 2099 and "," not in x and not 2000 <= n < 2010 else say(n) if n < 10 ** 12 else [x]
        else: o.append(x)
    return [x for x in o if x != "and"]
def script(path): return [re.sub(r"\s+", " ", l).strip() for l in open(path, encoding="utf-8") if l.strip()]

def plan(o):
    L = script(o.script); n = sum(len(plain(l)) for l in L); pauses = o.pauses if o.pauses is not None else o.seconds * .1; t = n / o.wpm * 60 + pauses; lo, hi = [round((o.seconds - pauses) * w / 60) for w in (o.wpm * .93, o.wpm * 1.07)]
    print(f"{n} spoken words in {len(L)} lines. At {o.wpm} words a minute with {pauses:.0f} s of pauses: {t:.0f} s, target {o.seconds:.0f} s.\nAim for {lo} to {hi} words. " + ("Length is right." if lo <= n <= hi else f"{'Cut' if n > hi else 'Add'} about {abs(n - (lo + hi) // 2)} words."))
    long_ = [l for l in L if len(plain(l)) > 22]; long_ and print("Hard to say in one breath:", *[f"\n  - {l}" for l in long_]); marks = [l for l in L if re.search(r"[\[\]<>*_#]", l)]; marks and print("Marks a voice tool may read aloud:", *[f"\n  - {l}" for l in marks])
def check(o):
    import soundfile as sf, pyloudnorm as pl
    from faster_whisper import WhisperModel
    from scipy.signal import resample_poly
    import math
    x, sr = sf.read(o.audio, always_2d=True); d = len(x) / sr; L = x.mean(1); pk = np.abs(x).max(); h = sr // 50; e = 20 * np.log10(np.sqrt(np.add.reduceat(L ** 2, np.arange(0, len(L), h)) / h) + 1e-7); flat = int(((np.abs(x[1:]) > .985 * pk) & (np.abs(np.diff(x, axis=0)) < 1e-6)).sum()) if pk > .9 else 0
    print(f"{d:.2f} s, {sr} Hz, {x.shape[1]} channel(s), {pl.Meter(sr).integrated_loudness(x):.1f} LUFS, peak {20 * np.log10(pk + 1e-9):.1f} dB, quietest parts {np.percentile(e, 5):.0f} dB")
    if sr < 32000: print(f"NOTE: {sr} Hz sounds dull. Ask for 44.1 or 48 kHz if the voice tool offers it.")
    if flat > 20: print(f"PROBLEM: clipped in {flat} places. Ask for a quieter export.")
    if np.percentile(e, 5) > -48: print("NOTE: the pauses are not quiet. There may be noise, music or room sound under the voice.")
    g = math.gcd(sr, 16000); m = WhisperModel(o.model or ("small.en" if o.lang == "en" else "small"), device="cpu", compute_type="int8", cpu_threads=max(2, (os.cpu_count() or 4) // 2)); seg, _ = m.transcribe(resample_poly(L, 16000 // g, sr // g).astype("f4"), language=o.lang, beam_size=3, word_timestamps=True)
    H = [(p, w.start, w.end) for s in seg for w in s.words for p in plain(w.word)]; S = script(o.script); R = [(p, i, j) for i, l in enumerate(S) for j, w in enumerate(l.split()) for p in plain(w)]; sm = difflib.SequenceMatcher(None, [r[0] for r in R], [h_[0] for h_ in H], autojunk=False); at = {}; diff = []
    for op, a, b, c, e_ in sm.get_opcodes():
        if op == "equal":
            for k in range(b - a): r = R[a + k]; q = at.setdefault(r[1:], [H[c + k][1], H[c + k][2]]); q[1] = max(q[1], H[c + k][2])
        else: diff.append((H[min(c, len(H) - 1)][1] if H else 0, " ".join(r[0] for r in R[a:b]) or "(nothing)", " ".join(h_[0] for h_ in H[c:e_]) or "(nothing)")); [at.setdefault(R[a + k][1:], [H[c + min(k, e_ - c - 1)][1], H[c + min(k, e_ - c - 1)][2]]) for k in range(b - a) if e_ > c]
    out = []
    for i, l in enumerate(S):
        W = [[*at.get((i, j), (None, None)), w] for j, w in enumerate(l.split())]; known = [w for w in W if w[0] is not None]
        for k, w in enumerate(W):                                                          # words that were not recognised borrow their time from the neighbours
            if w[0] is None: p = next((v[1] for v in reversed(W[:k]) if v[1] is not None), known[0][0] if known else out[-1]["end"] if out else 0); q = next((v[0] for v in W[k + 1:] if v[0] is not None), p + .25); w[0], w[1] = p, max(p, q)
        out.append(dict(text=l, start=round(W[0][0], 3), end=round(W[-1][1], 3), words=[[round(float(a), 3), round(float(b), 3), w] for a, b, w in W]))
    n = len(R); talk = sum(l["end"] - l["start"] for l in out); print(f"{n} words, {n / d * 60:.0f} words a minute overall, {n / max(talk, 1) * 60:.0f} while speaking")
    print("Pauses over 0.6 s:", ", ".join(f"{a['end']:.1f} ({b['start'] - a['end']:.1f} s)" for a, b in zip(out, out[1:]) if b["start"] - a["end"] > .6) or "none")
    print(f"Match with the script: {sm.ratio() * 100:.1f}%"); [print(f"  {t:6.2f} s  script: {a}   heard: {b}") for t, a, b in diff]; diff and print("Judge each one: a real change in the recording, or only a name or sound the recogniser misheard? Replay is the user's job; ask about any that would change a fact.")
    if o.out: json.dump(dict(duration=round(d, 3), lines=out), open(o.out, "w"), indent=1, ensure_ascii=False); print("Word times saved to", o.out)
def srt(o):
    W = [w for l in json.load(open(o.audio))["lines"] for w in [*l["words"], None]]; C, cur = [], []; f = lambda t: f"{int(t // 3600):02d}:{int(t // 60 % 60):02d}:{int(t % 60):02d},{int(round(t % 1 * 1000)) % 1000:03d}"
    for w in W:
        if w: cur.append(w)
        if cur and (w is None or len(" ".join(x[2] for x in cur)) > 34 or w[2][-1] in ".!?;:"): C.append((cur[0][0], cur[-1][1], " ".join(x[2] for x in cur))); cur = []
    open(o.out or "captions.srt", "w", encoding="utf-8").write("".join(f"{i}\n{f(a)} --> {f(max(a + .5, min(b + .25, C[i][0] if i < len(C) else b + .5)))}\n{t}\n\n" for i, (a, b, t) in enumerate(C, 1))); print(len(C), "captions in", o.out or "captions.srt")
if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); q = p.add_subparsers(dest="do", required=True)
    a = q.add_parser("plan"); a.add_argument("script"); a.add_argument("--seconds", type=float, required=True); a.add_argument("--pauses", type=float); a.add_argument("--wpm", type=float, default=150)
    a = q.add_parser("check"); a.add_argument("audio"); a.add_argument("script"); a.add_argument("--out"); a.add_argument("--lang", default="en"); a.add_argument("--model")
    a = q.add_parser("srt"); a.add_argument("audio", metavar="words.json"); a.add_argument("--out"); o = p.parse_args(); dict(plan=plan, check=check, srt=srt)[o.do](o)
