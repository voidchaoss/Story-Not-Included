"""The built-in composer: writes an original instrumental score for the film. Free, runs on this machine, no account.

  python compose.py make    P/music.txt --out P/music --takes 3                          whole pieces to choose from
  python compose.py section P/music.txt --track P/music/2.wav --from 10 --to 18 --how "strings only, tense, low" --out P/music/2b.wav
                                                                                         writes only these seconds anew, the rest stays
  python compose.py judge   P/music.txt FILE FILE ...                                    compare any tracks with the plan, also ones the user sends

music.txt is the plan. Times are the film's own, energy goes from 1 (almost nothing) to 5 (full):

  style: Intimate documentary score. Felt upright piano, pizzicato cello, soft muted vibraphone, warm string pad. Dry, close, warm, sparse
  bpm: 96
  key: D minor
  metre: 4
  seconds: 38                         (when the last chord should have faded: 2 to 4 s after the last word)

  [0:00 | 2] solo felt piano, sparse, curious
  [0:13.5 | 4] cello pulse joins, tension rises
  [0:26 | 2] warm strings, tender
  [0:33 | 1] last soft piano chord, clean ending

The composer follows the style, tempo and key well and the shape only loosely. It cannot write a near silence or a stop on a word: make those in mix.py.
About 2 minutes for each minute of music and take, plus loading. Needs 14 GB of memory while it works: never run it beside a render or the narrator."""
import argparse, json, os, re, sys, time, warnings
HERE = os.path.dirname(os.path.abspath(__file__)); HOME = os.environ.get("VIDEO_HOME", os.path.expanduser("~/.cache/video-studio")); PY = HOME + "/ai/bin/python"; SR = 48000; TAIL = 4.     # its pieces are over about 4 s before the file ends
if len(sys.argv) > 1 and not {"-h", "--help"} & set(sys.argv) and os.path.realpath(sys.prefix) != os.path.realpath(HOME + "/ai"):
    if not os.path.exists(PY): sys.exit("The composer is not installed. Run: bash scripts/setup.sh --music")
    os.execv(PY, [PY, *sys.argv])
warnings.filterwarnings("ignore"); [os.environ.setdefault(k, v) for k, v in dict(TRANSFORMERS_VERBOSITY="error", DIFFUSERS_VERBOSITY="error", HF_HUB_DISABLE_PROGRESS_BARS="1", TQDM_DISABLE="1").items()]; sys.path[:0] = [HOME + "/ai-music", HERE]

def plan(path):
    c = dict(style="", bpm=None, key=None, metre="4", seconds=None, parts=[])
    for l in open(path, encoding="utf-8"):
        l = l.strip(); m = re.match(r"(style|bpm|key|metre|seconds)\s*:\s*(.+)", l, re.I); q = re.match(r"\[\s*(?:(\d+):)?([\d.]+)\s*\|\s*([1-5])\s*\]\s*(.+)", l)
        if m: c[m[1].lower()] = m[2].strip()
        elif q: c["parts"].append((int(q[1] or 0) * 60 + float(q[2]), int(q[3]), q[4].strip()))
    if not c["style"] or not c["seconds"]: sys.exit("music.txt needs at least 'style:' and 'seconds:'")
    c["seconds"] = max(10., float(c["seconds"])); c["bpm"] = int(float(c["bpm"])) if c["bpm"] else None; return c
def style(c, extra=""): return c["style"].rstrip(". ") + ". " + (extra.rstrip(". ") + ". " if extra else "") + "Instrumental, no vocals, no lead melody that competes with a narrator."
def sheet(c):
    n = len(c["parts"]); tag = lambda i: "Intro" if i == 0 else "Outro" if i == n - 1 else {1: "Breakdown", 2: "Interlude", 3: "Verse", 4: "Build", 5: "Climax"}[c["parts"][i][1]]
    return "[Instrumental]\n\n" + "\n\n".join(f"[{tag(i)} - {t[:90]}]" for i, (_, _, t) in enumerate(c["parts"]))
class Composer:
    def __init__(s):
        import torch; from diffusers import AceStepPipeline
        torch.set_num_threads(os.cpu_count()); s.t = torch; s.p = AceStepPipeline.from_pretrained(HOME + "/models/music", torch_dtype=torch.bfloat16); s.p.set_progress_bar_config(disable=True); s.p.vae.enable_tiling() if hasattr(s.p.vae, "enable_tiling") else None
    def __call__(s, c, words, seed, extra="", **k):
        return s.p(prompt=style(c, extra), lyrics=words, audio_duration=c["seconds"] + (0 if k else TAIL), bpm=c["bpm"], keyscale=c["key"], timesignature=c["metre"].split("/")[0], generator=s.t.Generator().manual_seed(seed), **k).audios[0].float().numpy().T

def judge(files, c):
    """Numbers instead of ears: does it match the brief, is anybody singing, does the energy move as planned, does it end?"""
    import numpy as np, pyloudnorm as pl, soundfile as sf; from scipy.signal import resample_poly; from math import gcd
    from faster_whisper import WhisperModel; from faster_whisper.vad import get_speech_timestamps
    asr = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=os.cpu_count()); fit = match(files, style(c)); print(f"\n{'track':22} {'length':>7} {'sounds until':>12} {'loudness':>9} {'fits brief':>10} {'energy plan':>11} {'room for voice':>14}  ending       voices")
    for f, m in zip(files, fit):
        x, sr = sf.read(f, always_2d=True); y = x.mean(1); g = gcd(sr, 16000); z = resample_poly(y, 16000 // g, sr // g).astype("f4"); d = len(y) / sr; db = lambda a: 20 * np.log10(np.sqrt((a ** 2).mean()) + 1e-6)
        P = [(a, b[0] if b else d, e) for (a, e, _), b in zip(c["parts"], c["parts"][1:] + [None]) if a < d - 1]; L = [db(y[int(a * sr):int(min(b, d) * sr)]) for a, b, _ in P]; E = [e for *_, e in P]; r = float(np.corrcoef(L, E)[0, 1]) if len(set(E)) > 1 and len(P) > 2 else None
        S = np.abs(np.fft.rfft(y)) ** 2; q = np.fft.rfftfreq(len(y), 1 / sr); mid = 10 * np.log10(S[(q > 300) & (q < 3500)].sum() / S.sum()); e = np.sqrt((y[:len(y) // 4800 * 4800].reshape(-1, 4800) ** 2).mean(1)); over = float((np.where(e > e.max() * .01)[0][-1] + 1) * 4800 / sr); end = db(y[-int(sr * 1):]) - max(db(y[i:i + sr]) for i in range(0, len(y) - sr, sr))
        T = " ".join(s.text for s in asr.transcribe(z, vad_filter=True)[0] if s.no_speech_prob < .5 and s.avg_logprob > -1).strip(); v = sum(t["end"] - t["start"] for t in get_speech_timestamps(z)) / 16000
        print(f"{os.path.basename(f):22} {d:6.1f}s {over:11.1f}s {pl.Meter(sr).integrated_loudness(x):8.1f} {m if m is not None else '-':>10} {f'{r:+.2f}' if r is not None else '-':>11} {mid:11.1f} dB  {'closes' if end < -22 else 'OPEN, fade it':12} {f'WORDS: {T[:50]}' if len(T.split()) > 2 else f'voice-like for {v:.0f} s, check' if v > 2 else 'none found'}")
    print("Fits brief: higher is closer, compare only tracks of one plan. Energy plan: +1 follows it, below 0 works against it. Values from 0 to +0.5 are normal and no reason for more takes. Room for voice: lower leaves more. Use music.py on the chosen one.")
def match(files, text):
    if not os.path.exists((os.environ.get("CLAP_DIR") or HOME + "/models/clap") + "/tokenizer.json"): return [None] * len(files)
    import librosa, numpy as np; from likeness import Likeness
    L = Likeness(); T = L.text(text[:400]); R = []
    for f in files: x = librosa.load(f, sr=SR, mono=True)[0]; w = 10 * SR; e = np.mean([L.audio(x[i:i + w]) for i in range(0, max(1, len(x) - w // 2), w)], 0); R.append(round(float(e @ T / np.linalg.norm(e)), 2))
    return R

def make(o):
    import soundfile as sf
    c = plan(o.plan); os.makedirs(o.out, exist_ok=True); t = time.time(); C = Composer(); F = []
    print("Brief:", style(c), "\n" + sheet(c), flush=True)
    for k in range(o.takes): f = f"{o.out}/{len([x for x in os.listdir(o.out) if re.match(r'[0-9]+[.]wav', x)]) + 1}.wav"; sf.write(f, C(c, sheet(c), o.seed + len(F) + int(re.findall(r"\d+", os.path.basename(f))[0])), SR, subtype="PCM_24"); F.append(f); print(f"  {f}  {time.time() - t:.0f} s", flush=True)
    del C; judge(F, c)
def section(o):
    import numpy as np, soundfile as sf
    c = plan(o.plan); x, sr = sf.read(o.track, dtype="float32", always_2d=True); c["seconds"] = len(x) / sr; C = Composer(); assert sr == SR and x.shape[1] == 2, "The track must be 48 kHz stereo"
    y = C(c, f"[Instrumental]\n\n[{o.how}]", o.seed, o.how, task_type="repaint", src_audio=C.t.tensor(x.T), repainting_start=o.from_, repainting_end=o.to)[:len(x)]; del C
    t = np.arange(len(y)) / SR; w = np.clip(np.minimum((t - o.from_ + .08) / .08, (o.to + .08 - t) / .08), 0, 1)[:, None]; sf.write(o.out, x[:len(y)] * (1 - w) + y * w, SR, subtype="PCM_24"); print("Written:", o.out, "(outside these seconds it is the old track, sample for sample)"); judge([o.track, o.out], c)
if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); q = p.add_subparsers(dest="do", required=True)
    a = q.add_parser("make"); a.add_argument("plan"); a.add_argument("--out", required=True); a.add_argument("--takes", type=int, default=3); a.add_argument("--seed", type=int, default=20)
    a = q.add_parser("section"); a.add_argument("plan"); a.add_argument("--track", required=True); a.add_argument("--from", dest="from_", type=float, required=True); a.add_argument("--to", type=float, required=True); a.add_argument("--how", required=True); a.add_argument("--out", required=True); a.add_argument("--seed", type=int, default=5)
    a = q.add_parser("judge"); a.add_argument("plan"); a.add_argument("files", nargs="+")
    o = p.parse_args(); judge(o.files, plan(o.plan)) if o.do == "judge" else dict(make=make, section=section)[o.do](o)
